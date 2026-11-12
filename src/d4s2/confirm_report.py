r"""CONFIRM pool report (CR-06 integrity guard): verdict against the pre-declared criterion.

Needs, in this order:
    python -m d4s2.confirm_pool                                   # generate the CONFIRM binders (CR-07 log)
    python -m d4s2.mappable_pool --pool confirm                   # display check and exactness over the whole pool
    python -m d4s2.pack_run --pool confirm --selection cr06       # packs for the CR-06 kept cells
    python -m d4s2.pack_run --pool confirm --selection original   # contrast: Part B's rule on the same binders
    python -m d4s2.confirm_report                                 # writes build/spike/CONFIRM_POOL_CR06.{md,json}
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

from d4s2.confirm_pool import failure_rates
from d4s2.fileutil import write_text
from d4s2.funnel import compute, render_section
from d4s2.mappable_pool import render


def generation_log(repo_root: Path) -> list[dict[str, str]]:
    with (repo_root / "build" / "spike" / "GENERATION_LOG.csv").open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def build(repo_root: Path) -> tuple[dict[str, Any], str]:
    spike = repo_root / "build" / "spike"
    pool = json.loads((spike / "MAPPABLE_POOL_CONFIRM.json").read_text(encoding="utf-8"))
    cr06, original = compute(repo_root, "confirm_cr06"), compute(repo_root, "confirm_original")
    log = generation_log(repo_root)
    confirm_rows = [r for r in log if r["pool"] == "CONFIRM"]
    rates = failure_rates(log)
    criterion = pool["criterion"]
    data = {"criterion": criterion, "mappable_pool": pool, "funnel_cr06": cr06, "funnel_original": original,
            "failure_rates": {k: {"failed": v[0], "attempted": v[1]} for k, v in rates.items()},
            "confirm_failures": [r for r in confirm_rows if r["outcome"] == "failed"]}
    verdict = "CONFIRMED" if criterion["confirmed"] else "NOT CONFIRMED"
    lines = [
        "# P-GEN-1: CR-06 confirmation on untouched binders (CONFIRM pool, counts only)", "",
        "The CONFIRM pool is DEV-range binders that had not been generated or inspected when CR-06 was adopted: seeds 7,100,020 upward, "
        "ten per industry, with CR-07 replacements. It is confirmation only and is not added to the 20 DEV binders. "
        "CR-06 is a SECONDARY sensitivity analysis: the original Part B selection is primary and alone determines the Phase C label, "
        "so this verdict says only whether the scope rule behaved on untouched binders.", "",
        "## Pre-declared criterion and verdict", "",
        "Written in `DEVIATIONS.md` before the binders were generated: CR-06 is confirmed only if, among ALL in-scope structurally eligible cells "
        "of the CONFIRM pool, there are 0 value mismatches and 0 display failures.", "",
        f"- In-scope value mismatches (`OPERAND_VALUE_MISMATCH`, `OPERAND_COUNT_MISMATCH`): **{criterion['in_scope_value_mismatches']}**",
        f"- In-scope exactness failures (formula, cell map or delivered cell differs from the world value): **{criterion['in_scope_exactness_failed']}**",
        f"- In-scope display failures (any `BUILDER_UNMAPPED` reason): **{criterion['in_scope_display_failures']}**",
        f"- Exactness failures over all eligible cells, in or out of scope: {criterion['all_exactness_failed']}",
        f"- **Verdict: {verdict}**", "",
        "## Generation outcomes in the CONFIRM pool (CR-07)", ""]
    if data["confirm_failures"]:
        for row in data["confirm_failures"]:
            lines.append(f"- {row['industry']} seed {row['seed']} FAILED, not retried, replaced by the next unused seed {row['replaced_by_seed']}: {row['reason']}")
    else:
        lines.append("- No generation failed.")
    lines += ["", "Failure rate over all distinct (industry, seed) generations attempted so far (DEV, tests, examples, CONFIRM):", "",
              "| Industry | Failed | Attempted | Rate |", "|---|---:|---:|---:|"]
    for industry, (failed, attempted) in rates.items():
        lines.append(f"| {industry} | {failed} | {attempted} | {100 * failed / attempted:.1f}% |")
    lines += ["", render(pool, "Display check and exactness over the whole CONFIRM pool").replace("# ", "## ", 1), ""]
    lines += render_section(cr06, "CR-06 kept cells on the CONFIRM pool (unchanged C1 builder)",
                            "First six eligible cells inside the audited fiscal year per family per binder.", "CR-06 kept")
    lines += render_section(original, "Contrast: Part B's original rule applied to the CONFIRM binders",
                            "First six eligible cells by invoice number or SKU, with no scope rule.", "Original kept")
    return data, "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    root = parser.parse_args().repo_root.resolve()
    data, text = build(root)
    spike = root / "build" / "spike"
    write_text(spike / "CONFIRM_POOL_CR06.json", json.dumps(data, indent=2, sort_keys=True) + "\n")
    write_text(spike / "CONFIRM_POOL_CR06.md", text)
    print(text)


if __name__ == "__main__":
    main()
