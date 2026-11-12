"""Per-binder world receipts that sit beside (not inside) Part A's manifest.

``WORLD_MANIFEST_DEV.csv`` (Part A) stays verifiable as written.  This module adds, per DEV
binder, what that manifest lacks: ``attempts_used`` (FAB re-roll count), the validation status
FAB wrote, and a path-separator-normalised hash of ``pbc_file_map.json`` (FAB writes
``pbc_package\\\\revenue\\\\...`` with the OS separator, so the raw hash is only comparable
between Windows machines).

``attempts_used`` is not stored by FAB; it is obtained by replaying only the world-construction
function with the retained engagement profile and checking that the replayed
``sampled_world.json`` is byte-identical to the retained one.  No other FAB stage is rerun.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import tempfile
from pathlib import Path
from typing import Any

from d4s2.part_a import DEV_SEEDS, INDUSTRIES, sha256_file
from d4s2.seeds import classify_seed, retry_seed

RECEIPT_FIELDS = (
    "seed",
    "industry",
    "attempts_used",
    "draw_seed",
    "draw_seed_range",
    "world_replay_identical",
    "world_checks_status",
    "cash_feasible",
    "generation_validation_status",
    "pbc_validation_status",
    "pbc_validation_failures",
    "pbc_files_validated",
    "pbc_cells_tied_to_lineage",
    "pbc_file_map_normalised_sha256",
    "delivered_artifact_count",
)


def _normalise(value: Any) -> Any:
    if isinstance(value, str):
        return value.replace("\\", "/")
    if isinstance(value, list):
        return [_normalise(item) for item in value]
    if isinstance(value, dict):
        return {key: _normalise(item) for key, item in value.items()}
    return value


def normalised_file_map_sha256(path: Path) -> str:
    """sha256 of ``pbc_file_map.json`` after turning every backslash in any string into ``/``.

    The normalised form is re-serialised canonically (sorted keys, compact separators), so the
    hash does not depend on the indentation or key order FAB happened to write.
    """
    data = _normalise(json.loads(path.read_text(encoding="utf-8")))
    canonical = json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def replay_world(industry: str, seed: int, retained: Path, work_dir: Path) -> dict[str, Any]:
    """Replay ``construct_binder_world`` for one retained world; return attempts and a hash check."""
    from financial_audit_bench.synthetic_binders.priors.graph.construct import (
        construct_binder_world,
    )

    profile = json.loads(
        (retained / "sampled_world" / "engagement_profile.json").read_text(encoding="utf-8")
    )
    summary = construct_binder_world(
        seed=seed, output_dir=work_dir, business_type=industry, engagement_profile=profile
    )
    identical = sha256_file(work_dir / "sampled_world.json") == sha256_file(
        retained / "sampled_world" / "sampled_world.json"
    )
    return {
        "attempts_used": summary["attempts"],
        "world_checks_status": summary["checks"]["status"],
        "cash_feasible": summary["feasibility"]["cash_feasible"],
        "world_replay_identical": identical,
    }


def receipt_row(repo_root: Path, industry: str, seed: int, binder_root: Path | None = None) -> dict[str, Any]:
    binder_root = binder_root or repo_root / "spike_out" / "dev"
    retained = repo_root / "private" / f"{industry}_{seed}"
    binder = binder_root / f"{industry}_{seed}"
    generation = json.loads((binder / "generation_manifest.json").read_text(encoding="utf-8"))
    validation = json.loads(
        (retained / "validation" / "pbc_validation.json").read_text(encoding="utf-8")
    )
    with tempfile.TemporaryDirectory(prefix="pgen1-replay-") as scratch:
        replay = replay_world(industry, seed, retained, Path(scratch))
    draw = retry_seed(seed, replay["attempts_used"])
    return {
        "seed": seed,
        "industry": industry,
        "attempts_used": replay["attempts_used"],
        "draw_seed": draw,
        "draw_seed_range": classify_seed(draw) or "none",
        "world_replay_identical": replay["world_replay_identical"],
        "world_checks_status": replay["world_checks_status"],
        "cash_feasible": replay["cash_feasible"],
        "generation_validation_status": generation["validation_status"],
        "pbc_validation_status": validation["status"],
        "pbc_validation_failures": len(validation["failures"]),
        "pbc_files_validated": validation["files_validated"],
        "pbc_cells_tied_to_lineage": validation["cells_tied_to_lineage"],
        "pbc_file_map_normalised_sha256": normalised_file_map_sha256(
            retained / "sampled_world" / "pbc_file_map.json"
        ),
        "delivered_artifact_count": len(generation["artifacts"]),
    }


def write_dev_receipts(repo_root: Path, out_path: Path) -> list[dict[str, Any]]:
    rows = [
        receipt_row(repo_root, industry, seed)
        for industry in INDUSTRIES
        for seed in DEV_SEEDS
    ]
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=RECEIPT_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    temporary = out_path.with_name(out_path.name + ".tmp")
    temporary.write_text(buffer.getvalue(), encoding="utf-8", newline="")
    os.replace(temporary, out_path)
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    out = args.out or root / "build" / "spike" / "WORLD_RECEIPTS_DEV.csv"
    rows = write_dev_receipts(root, out)
    bad = [r for r in rows if not r["world_replay_identical"]]
    print(f"wrote {len(rows)} rows to {out}; replay mismatches: {len(bad)}")
    if bad:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
