"""Four extra DEV-range binders (seeds 7,100,100 and 7,100,101/102, both industries).

They are used only to produce the example payloads in ``build/spike/solver_brief_examples/``,
so the author of the separate solver never sees a payload from the 20 evaluation binders.
They are generated exactly like the 20 DEV binders (same wrapper, same run-id pattern) and are
not part of ``WORLD_MANIFEST_DEV.csv``.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

from d4s2.gen_keep import run_synthetic_binder_keep
from d4s2.part_a import INDUSTRIES, MANIFEST_FIELDS, _manifest_row, _write_manifest

# Staffing seed 7,100,101 is not used: the STOCK generator raises "PBC validation failed"
# (DOC-AR-CONFIRMATION-1) for it, so 7,100,102 stands in (see DEVIATIONS.md, O-08).
EXAMPLE_SEEDS = {
    "manufacturing": (7_100_100, 7_100_101),
    "staffing_services": (7_100_100, 7_100_102),
}


def run_examples(repo_root: Path) -> None:
    manifest_path = repo_root / "build" / "spike" / "WORLD_MANIFEST_EXAMPLES.csv"
    rows = []
    for industry in INDUSTRIES:
        for seed in EXAMPLE_SEEDS[industry]:
            binder = repo_root / "spike_out" / "dev" / f"{industry}_{seed}"
            if binder.exists():
                raise FileExistsError(f"example binder already exists: {binder}")
            started = time.perf_counter()
            run_synthetic_binder_keep(
                SyntheticBinderConfig(industry, seed, binder, run_id=f"pgen1-{industry}-{seed}"),
                repo_root / "private",
            )
            rows.append(_manifest_row(repo_root, industry, seed, time.perf_counter() - started))
            print(f"generated example {industry} {seed}", flush=True)
    assert tuple(rows[0]) == MANIFEST_FIELDS
    _write_manifest(manifest_path, rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    run_examples(parser.parse_args().repo_root.resolve())


if __name__ == "__main__":
    main()
