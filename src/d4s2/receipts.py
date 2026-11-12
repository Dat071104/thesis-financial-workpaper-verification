r"""W0 receipts: pinned upstream, environment, and a byte snapshot of ``src/d4``.

Run with the FAB interpreter so the package list is the one that generates the worlds::

    set PYTHONUTF8=1 && set PYTHONPATH=src
    _upstream\\fab\\.venv\\Scripts\\python.exe -m d4s2.receipts write      # first time only
    _upstream\\fab\\.venv\\Scripts\\python.exe -m d4s2.receipts verify     # any time later

``write`` refuses to overwrite an existing snapshot.  ``verify`` recomputes the ``src/d4``
snapshot and compares it with the committed one (initial state of the spike).
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata as metadata
import json
import os
import platform
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

from d4s2.seeds import FAB_MAX_ATTEMPTS, RANGES, RETRY_STRIDE

PINNED_UPSTREAM_COMMIT = "fc8a5cc76f71c399a93b91ac7d0290ee188a356c"
SNAPSHOT_NAME = "SRC_D4_SHA256.txt"
RECEIPTS_NAME = "W0_RECEIPTS.json"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_path(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def snapshot_tree(root: Path, base: Path | None = None) -> list[tuple[str, str]]:
    """Sorted ``(posix path relative to base, sha256 of raw bytes)`` for every file under root."""
    base = base or root
    rows = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        rows.append((path.relative_to(base).as_posix(), sha256_path(path)))
    return rows


def aggregate_sha256(rows: list[tuple[str, str]]) -> str:
    text = "".join(f"{digest}  {name}\n" for name, digest in rows)
    return sha256_bytes(text.encode("utf-8"))


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True
    )
    return done.stdout.strip()


def src_d4_snapshot_text(repo_root: Path) -> str:
    rows = snapshot_tree(repo_root / "src" / "d4", repo_root)
    return "".join(f"{digest}  {name}\n" for name, digest in rows)


def verify_src_d4(repo_root: Path) -> list[str]:
    """Return a list of differences between ``src/d4`` and the committed snapshot (empty = identical)."""
    committed = (repo_root / "build" / "spike" / SNAPSHOT_NAME).read_text(encoding="utf-8")
    if src_d4_snapshot_text(repo_root) == committed:
        return []
    old = dict(line.split("  ", 1)[::-1] for line in committed.splitlines())
    new = dict(line.split("  ", 1)[::-1] for line in src_d4_snapshot_text(repo_root).splitlines())
    problems = [f"added: {name}" for name in sorted(new.keys() - old.keys())]
    problems += [f"removed: {name}" for name in sorted(old.keys() - new.keys())]
    problems += [f"changed: {name}" for name in sorted(n for n in new.keys() & old.keys() if new[n] != old[n])]
    return problems


def build_receipts(repo_root: Path) -> dict:
    upstream = repo_root / "_upstream" / "fab"
    fab_pkg = upstream / "src" / "financial_audit_bench"
    snapshot_rows = snapshot_tree(repo_root / "src" / "d4", repo_root)
    packages = sorted(
        (dist.metadata["Name"], dist.version) for dist in metadata.distributions()
    )
    uv_version = subprocess.run(["uv", "--version"], capture_output=True, text=True).stdout.strip()
    key_versions = {
        name: version for name, version in packages
        if name.lower() in {"openpyxl", "pytest", "pyyaml", "financial-audit-bench", "harbor"}
    }
    return {
        "recorded_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        "purpose": "W0 receipts for the P-GEN-1 spike (Phase 0)",
        "spike_repo": {
            "head_commit": _git(repo_root, "rev-parse", "HEAD"),
            "branch": _git(repo_root, "rev-parse", "--abbrev-ref", "HEAD"),
            "src_d4_dirty_vs_head": bool(_git(repo_root, "status", "--porcelain", "--", "src/d4")),
            "src_d4_git_tree_id": _git(repo_root, "rev-parse", "HEAD:src/d4"),
        },
        "upstream_fab": {
            "path": "_upstream/fab",
            "remote": _git(upstream, "remote", "get-url", "origin"),
            "commit": _git(upstream, "rev-parse", "HEAD"),
            "commit_matches_pin": _git(upstream, "rev-parse", "HEAD") == PINNED_UPSTREAM_COMMIT,
            "git_status_porcelain_empty": _git(upstream, "status", "--porcelain") == "",
            "uv_lock_sha256": sha256_path(upstream / "uv.lock"),
            "pyproject_sha256": sha256_path(upstream / "pyproject.toml"),
            "fab_package_tree_sha256": aggregate_sha256(snapshot_tree(fab_pkg, upstream)),
            "fsm_py_sha256": sha256_path(fab_pkg / "synthetic_binders" / "fsm.py"),
            "construct_py_sha256": sha256_path(
                fab_pkg / "synthetic_binders" / "priors" / "graph" / "construct.py"
            ),
        },
        "environment": {
            "python_version": sys.version,
            "python_executable": sys.executable,
            "platform": platform.platform(),
            "uv_version": uv_version,
            "pythonutf8": os.environ.get("PYTHONUTF8"),
            "key_package_versions": key_versions,
            "package_count": len(packages),
            "packages_sha256": sha256_bytes(
                "".join(f"{name}=={version}\n" for name, version in packages).encode("utf-8")
            ),
            "packages": [f"{name}=={version}" for name, version in packages],
        },
        "seed_policy": {
            "ranges": {name: list(bounds) for name, bounds in RANGES.items()},
            "fab_retry_rule": "draw_seed = seed if attempt == 1 else seed + 100000 * attempt",
            "fab_max_attempts": FAB_MAX_ATTEMPTS,
            "retry_stride": RETRY_STRIDE,
        },
        "src_d4_snapshot": {
            "file": f"build/spike/{SNAPSHOT_NAME}",
            "file_count": len(snapshot_rows),
            "aggregate_sha256": aggregate_sha256(snapshot_rows),
            "note": "sha256 of raw working-tree bytes; the checkout has core.autocrlf=false",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("write", "verify"))
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    root = args.repo_root.resolve()
    out = root / "build" / "spike"
    if args.action == "write":
        snapshot = out / SNAPSHOT_NAME
        if snapshot.exists():
            raise FileExistsError(f"{snapshot} exists; refusing to replace the initial snapshot")
        out.mkdir(parents=True, exist_ok=True)
        snapshot.write_text(src_d4_snapshot_text(root), encoding="utf-8", newline="\n")
        receipts = build_receipts(root)
        (out / RECEIPTS_NAME).write_text(
            json.dumps(receipts, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n"
        )
        print(f"wrote {snapshot.name} and {RECEIPTS_NAME}")
    else:
        problems = verify_src_d4(root)
        if problems:
            raise SystemExit("src/d4 differs from the initial snapshot:\n" + "\n".join(problems))
        print("src/d4 is byte-identical to the initial snapshot")


if __name__ == "__main__":
    main()
