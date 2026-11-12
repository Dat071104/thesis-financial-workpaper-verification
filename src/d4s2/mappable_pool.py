r"""How many of ALL structurally eligible cells could be given a displayed-operand pack?

Information for the coordinator only.  Part B's kept set (first six eligible per family per binder)
is NOT changed here and nothing in this module feeds the kept set.  The templates and eligibility
are Part B's own (``exact_answers._revenue_candidates`` / ``_inventory_candidates`` with the
per-binder cap lifted); the display check is ``d4s2.packs.make_plan``.  Output is counts only:
``build/spike/MAPPABLE_POOL_DEV.json`` and ``.md``.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from d4s2 import exact_answers
from d4s2.exact_answers import FAMILIES
from d4s2.fileutil import write_text
from d4s2.packs import BinderContext, Unmapped, make_plan
from d4s2.part_a import INDUSTRIES, sha256_file
from d4s2.shortcuts import BinderIndex


def full_pool_candidates(repo_root: Path, industry: str, seed: int) -> list[dict[str, Any]]:
    """Every structurally eligible Part B candidate of one binder (the per-binder cap lifted)."""
    private = repo_root / "private" / f"{industry}_{seed}" / "sampled_world"
    world = json.loads((private / "sampled_world.json").read_text(encoding="utf-8"))
    files = json.loads((private / "pbc_file_map.json").read_text(encoding="utf-8"))["files"]
    previous = exact_answers.PER_BINDER_FAMILY_CAP
    exact_answers.PER_BINDER_FAMILY_CAP = 10**9
    try:
        revenue, _ = exact_answers._revenue_candidates(world, files, industry, seed)
        inventory, _ = exact_answers._inventory_candidates(world, files, industry, seed)
    finally:
        exact_answers.PER_BINDER_FAMILY_CAP = previous
    return revenue + inventory


def analyse(repo_root: Path) -> dict[str, Any]:
    manifest = repo_root / "build" / "spike" / "WORLD_MANIFEST_DEV.csv"
    rows = list(csv.DictReader(manifest.open("r", encoding="utf-8", newline="")))
    cells: dict[str, dict[str, Any]] = {}
    per_binder: dict[str, list[int]] = defaultdict(list)
    first_six: Counter[str] = Counter()
    for row in rows:
        industry, seed = row["industry"], int(row["seed"])
        private = repo_root / "private" / f"{industry}_{seed}" / "sampled_world"
        assert sha256_file(private / "sampled_world.json") == row["world_sha256"]
        ctx = BinderContext(repo_root, industry, seed)
        year = re.search(r"(\d{4})", ctx.tables["INV" if "INV" in ctx.tables else "ROLL"].period)
        fiscal_year = year.group(1) if year else ""
        binder_counts: Counter[str] = Counter()
        index = BinderIndex(ctx.binder)
        for candidate in full_pool_candidates(repo_root, industry, seed):
            key = f"{industry}|{candidate['family']}"
            c = cells.setdefault(key, {
                "eligible": 0, "mappable": 0, "mappable_not_degenerate": 0, "unmapped": 0,
                "reasons": Counter(), "unmapped_outside_fiscal_year": 0, "unmapped_inside_fiscal_year": 0,
                "shortcut_other": 0, "shortcut_other_document": 0, "shortcut_including_operand_records": 0})
            c["eligible"] += 1
            try:
                plan, _ = make_plan(ctx, candidate)
            except Unmapped as problem:
                c["unmapped"] += 1
                c["reasons"][problem.reason] += 1
                if candidate["family"] != "AGGREGATE" or industry != "manufacturing":
                    table = ctx.tables["INV"]
                    invoice_date = table.by_number[int(re.sub(r"\D", "", candidate["target_cell"]))].cells["Invoice date"].value
                    c["unmapped_outside_fiscal_year" if str(getattr(invoice_date, "year", "")) != fiscal_year
                      else "unmapped_inside_fiscal_year"] += 1
                continue
            c["mappable"] += 1
            if plan.tag is None:
                c["mappable_not_degenerate"] += 1
                binder_counts[key] += 1
                target_table = ctx.tables[plan.target_table]
                found = index.hits(
                    plan.key, candidate["gold_value"],
                    (target_table.document, target_table.sheet, plan.target_row.number),
                    {(ctx.tables[name].document, ctx.tables[name].sheet, row.number) for name, row in plan.true_rows})
                c["shortcut_other"] += bool(found["other"])
                sources = {(ctx.tables[name].document, ctx.tables[name].sheet) for name, _ in plan.true_rows}
                sources.add((target_table.document, target_table.sheet))
                c["shortcut_other_document"] += any(hit not in sources for hit in found["other"])
                c["shortcut_including_operand_records"] += bool(found["including_operand_records"])
        for key in {f"{industry}|{family}" for family in FAMILIES}:
            per_binder[key].append(binder_counts[key])
            first_six[key] += min(6, binder_counts[key])
        print(f"analysed {industry} {seed}", flush=True)
    out = {}
    for key, c in cells.items():
        counts = per_binder[key]
        out[key] = {
            **{k: v for k, v in c.items() if k != "reasons"}, "reasons": dict(c["reasons"]),
            "mappable_not_degenerate_per_binder": {
                "mean": round(statistics.mean(counts), 2), "min": min(counts), "max": max(counts)},
            "binders_with_fewer_than_6": sum(1 for n in counts if n < 6),
            "cells_if_first_six_mappable_per_binder": first_six[key],
        }
    return out


def render(result: dict[str, Any]) -> str:
    lines = ["# P-GEN-1 C1: how many eligible cells can be given a displayed-operand pack (DEV, counts only)", "",
             "Information for the coordinator. Part B's kept set is unchanged. All structurally eligible cells (per-binder cap lifted) are "
             "run through the same display check as the packs. \"Mappable\" means the declared operands are displayed under the numeric rule "
             "(CR-03); the degenerate ARITHMETIC tag follows CR-04.", "",
             "| Industry | Family | Eligible | Mappable | Mappable, not degenerate | Unmapped | NO_OPERAND_RECORD | OPERAND_VALUE_MISMATCH | OPERAND_COUNT_MISMATCH | "
             "Mappable-not-degenerate per binder (mean / min / max) | Binders with < 6 | Cells if the first six MAPPABLE per binder were kept |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|"]
    for key, c in result.items():
        industry, family = key.split("|")
        r, p = c["reasons"], c["mappable_not_degenerate_per_binder"]
        lines.append(f"| {industry} | {family} | {c['eligible']} | {c['mappable']} | {c['mappable_not_degenerate']} | {c['unmapped']} | "
                     f"{r.get('NO_OPERAND_RECORD', 0)} | {r.get('OPERAND_VALUE_MISMATCH', 0)} | {r.get('OPERAND_COUNT_MISMATCH', 0)} | "
                     f"{p['mean']} / {p['min']} / {p['max']} | {c['binders_with_fewer_than_6']} | {c['cells_if_first_six_mappable_per_binder']} |")
    lines += ["", "Shortcut rate (CR-02 definition, see `PACK_FUNNEL_DEV.md`) over the mappable, not degenerate cells of the whole eligible pool:", "",
              "| Industry | Family | Mappable, not degenerate | Shortcut: other record | rate | of which in a different document or sheet | rate | Shortcut: incl. operand records | rate |", "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for key, c in result.items():
        industry, family = key.split("|")
        n = c["mappable_not_degenerate"] or 1
        lines.append(f"| {industry} | {family} | {c['mappable_not_degenerate']} | {c['shortcut_other']} | {100 * c['shortcut_other'] / n:.1f}% | "
                     f"{c['shortcut_other_document']} | {100 * c['shortcut_other_document'] / n:.1f}% | "
                     f"{c['shortcut_including_operand_records']} | {100 * c['shortcut_including_operand_records'] / n:.1f}% |")
    lines += ["", "Unmapped revenue cells by the fiscal year of their invoice date (the register of the year ended December 31, 2025 also lists "
              "invoices dated in the prior and the next year):", "",
              "| Industry | Family | Unmapped, invoice date outside the fiscal year | Unmapped, invoice date inside the fiscal year |", "|---|---|---:|---:|"]
    for key, c in result.items():
        industry, family = key.split("|")
        if c["unmapped"] and (industry, family) != ("manufacturing", "AGGREGATE"):
            lines.append(f"| {industry} | {family} | {c['unmapped_outside_fiscal_year']} | {c['unmapped_inside_fiscal_year']} |")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    root = parser.parse_args().repo_root.resolve()
    result = analyse(root)
    write_text(root / "build" / "spike" / "MAPPABLE_POOL_DEV.json", json.dumps(result, indent=2, sort_keys=True) + "\n")
    write_text(root / "build" / "spike" / "MAPPABLE_POOL_DEV.md", render(result))
    print(render(result))


if __name__ == "__main__":
    main()
