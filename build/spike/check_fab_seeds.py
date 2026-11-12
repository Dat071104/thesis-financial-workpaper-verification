r"""Seed-range check over generated binders.

Walks the given roots for ``generation_manifest.json`` files and reads ONLY the ``seed``
value from each (nothing else from the file is kept or printed).  Every seed must lie in a
range allowed for this spike (DEV; held-out only with ``--allow-held-out``) and must be
outside the three forbidden ranges (Study 2 TEST, Study 3 TRAIN/VAL, Study 3 TEST).

    set PYTHONPATH=src
    _upstream\\fab\\.venv\\Scripts\\python.exe build\\spike\\check_fab_seeds.py [roots ...]
    exit code 0 = clean, 1 = violation, 2 = nothing found

Default roots: ``spike_out/dev`` (generated binders) and ``private`` under the repository root; pytest scratch
directories are not scanned by default because the tests write fake manifests there on purpose.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

from d4s2.seeds import FORBIDDEN_RANGES, SeedGuardError, classify_seed, range_collisions

MANIFEST_NAME = "generation_manifest.json"
SKIP_DIRS = {".venv", "__pycache__", ".git"}


def find_manifest_seeds(roots: list[Path]) -> list[tuple[str, int]]:
    """Return ``(path, seed)`` for every generation manifest below the roots."""
    found: list[tuple[str, int]] = []
    for root in roots:
        if not root.exists():
            continue
        for current, dirs, files in os.walk(root):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            if MANIFEST_NAME in files:
                path = Path(current) / MANIFEST_NAME
                seed = json.loads(path.read_text(encoding="utf-8"))["seed"]
                found.append((str(path), int(seed)))
    return sorted(found)


def check(roots: list[Path], allow_held_out: bool = False) -> dict:
    allowed = {"dev"} | ({"held_out"} if allow_held_out else set())
    counts: Counter[str] = Counter()
    violations = []
    for path, seed in find_manifest_seeds(roots):
        try:
            name = classify_seed(seed)
        except SeedGuardError:
            name = "invalid"
        counts[str(name)] += 1
        if name not in allowed:
            violations.append({"path": path, "seed": seed, "range": name,
                               "forbidden": name in FORBIDDEN_RANGES})
    return {
        "manifests_found": sum(counts.values()),
        "counts_by_range": dict(sorted(counts.items())),
        "allowed": sorted(allowed),
        "violations": violations,
        "registered_range_retry_collisions": len(range_collisions()),
    }


def main(argv: list[str] | None = None) -> int:
    repo_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("roots", nargs="*", type=Path)
    parser.add_argument("--allow-held-out", action="store_true")
    parser.add_argument("--out", type=Path, default=None, help="also write the result as JSON")
    args = parser.parse_args(argv)
    roots = [r.resolve() for r in args.roots] or [repo_root / "spike_out" / "dev", repo_root / "private"]
    result = check(roots, args.allow_held_out)
    text = json.dumps(result, indent=2, sort_keys=True)
    print(text)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8", newline="\n")
    if result["violations"] or result["registered_range_retry_collisions"]:
        return 1
    return 0 if result["manifests_found"] else 2


if __name__ == "__main__":
    sys.exit(main())
