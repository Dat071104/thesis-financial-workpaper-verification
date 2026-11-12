r"""CONFIRM pool: DEV-range binders never inspected before CR-06 was adopted (seeds 7,100,020 upward).

Ten binders per industry are generated with the same wrapper as the DEV pool.  CR-07: a stock
validation failure is recorded and not retried; the replacement is the next unused seed in the
range, logged with the reason.  Binders go to ``spike_out/dev`` beside the other DEV-range
binders (pools are told apart by their manifests), the manifest to
``build/spike/WORLD_MANIFEST_CONFIRM.csv`` and the log to ``build/spike/GENERATION_LOG.csv``.

    set PYTHONUTF8=1 && set PYTHONPATH=src
    _upstream\fab\.venv\Scripts\python.exe -m d4s2.confirm_pool
"""

from __future__ import annotations

import argparse
import csv
import io
import shutil
import time
from pathlib import Path

from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

from d4s2.fileutil import write_text
from d4s2.gen_keep import run_synthetic_binder_keep
from d4s2.part_a import INDUSTRIES, _manifest_row, _write_manifest

CONFIRM_START = 7_100_020
CONFIRM_PER_INDUSTRY = 10
LOG_FIELDS = ("pool", "industry", "seed", "outcome", "reason", "replaced_by_seed", "source")

#: generations run before the CONFIRM pool (PROVEN from the Phase 0 and C1 logs and test runs).
#: Repeated runs of one (industry, seed) pair, such as stock versus wrapper in a test, count once.
HISTORY: list[dict[str, str]] = (
    [dict(pool="DEV", industry=i, seed=str(s), outcome="ok", reason="", replaced_by_seed="",
          source="WORLD_MANIFEST_DEV.csv") for i in INDUSTRIES for s in range(7_100_010, 7_100_020)]
    + [dict(pool="TEST", industry=i, seed=str(s), outcome="ok", reason="", replaced_by_seed="",
            source="tests/spike (Part A equivalence and determinism tests)")
       for i in INDUSTRIES for s in range(7_100_000, 7_100_004)]
    + [dict(pool="EXAMPLE", industry="manufacturing", seed=str(s), outcome="ok", reason="", replaced_by_seed="",
            source="WORLD_MANIFEST_EXAMPLES.csv") for s in (7_100_100, 7_100_101)]
    + [dict(pool="EXAMPLE", industry="staffing_services", seed="7100100", outcome="ok", reason="", replaced_by_seed="",
            source="WORLD_MANIFEST_EXAMPLES.csv"),
       dict(pool="EXAMPLE", industry="staffing_services", seed="7100101", outcome="failed",
            reason="ValueError: PBC validation failed: DOC-AR-CONFIRMATION-1 / ar_confirmed_balance_1 (stock "
                   "run_synthetic_binder raises the same error; STOCK_FAILURE_STAFFING_7100101.txt)",
            replaced_by_seed="7100102", source="spike_out/example_binders.log"),
       dict(pool="EXAMPLE", industry="staffing_services", seed="7100102", outcome="ok", reason="",
            replaced_by_seed="", source="WORLD_MANIFEST_EXAMPLES.csv")]
)


def generate_confirm(repo_root: Path) -> list[dict[str, str]]:
    private_root = repo_root / "private"
    log: list[dict[str, str]] = []
    manifest_rows = []
    for industry in INDUSTRIES:
        seed, done, failures = CONFIRM_START, 0, 0
        while done < CONFIRM_PER_INDUSTRY:
            binder = repo_root / "spike_out" / "dev" / f"{industry}_{seed}"
            if binder.exists() or (private_root / f"{industry}_{seed}").exists():
                raise FileExistsError(f"CONFIRM seed already used: {industry} {seed}")
            started = time.perf_counter()
            try:
                run_synthetic_binder_keep(
                    SyntheticBinderConfig(industry, seed, binder, run_id=f"pgen1-{industry}-{seed}"), private_root)
            except Exception as error:  # a generator outcome: recorded, never retried or patched (CR-07)
                shutil.rmtree(binder, ignore_errors=True)
                assert not (private_root / f"{industry}_{seed}").exists()
                failures += 1  # the replacement is the next unused seed beyond the planned block of ten
                log.append(dict(pool="CONFIRM", industry=industry, seed=str(seed), outcome="failed",
                                reason=f"{type(error).__name__}: {str(error)[:300]}",
                                replaced_by_seed=str(CONFIRM_START + CONFIRM_PER_INDUSTRY + failures - 1),
                                source="d4s2.confirm_pool"))
                print(f"FAILED {industry} {seed}: {type(error).__name__}", flush=True)
            else:
                manifest_rows.append(_manifest_row(repo_root, industry, seed, time.perf_counter() - started))
                log.append(dict(pool="CONFIRM", industry=industry, seed=str(seed), outcome="ok", reason="",
                                replaced_by_seed="", source="WORLD_MANIFEST_CONFIRM.csv"))
                done += 1
                print(f"generated {industry} {seed}", flush=True)
            seed += 1
    _write_manifest(repo_root / "build" / "spike" / "WORLD_MANIFEST_CONFIRM.csv", manifest_rows)
    write_log(repo_root, log)
    return log


def write_log(repo_root: Path, confirm_rows: list[dict[str, str]]) -> None:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=LOG_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(HISTORY + confirm_rows)
    write_text(repo_root / "build" / "spike" / "GENERATION_LOG.csv", buffer.getvalue())


def failure_rates(rows: list[dict[str, str]]) -> dict[str, tuple[int, int]]:
    """Per industry: (failed, attempted) over distinct (industry, seed) generations."""
    seen: dict[tuple[str, str], str] = {}
    for row in rows:
        seen[(row["industry"], row["seed"])] = row["outcome"]
    return {
        industry: (sum(1 for (i, _), o in seen.items() if i == industry and o == "failed"),
                   sum(1 for (i, _) in seen if i == industry))
        for industry in INDUSTRIES
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    log = generate_confirm(parser.parse_args().repo_root.resolve())
    print(failure_rates(HISTORY + log))


if __name__ == "__main__":
    main()
