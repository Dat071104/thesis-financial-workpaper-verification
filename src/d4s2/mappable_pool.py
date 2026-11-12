r"""How many of ALL structurally eligible cells could be given a displayed-operand pack, split by CR-06 scope.

Information plus the CR-06 integrity guard.  The kept set of Part B is NOT changed by this module.
Templates and eligibility are Part B's own (``exact_answers._revenue_candidates`` and
``_inventory_candidates`` with the per-binder cap lifted); the display check is
``d4s2.packs.make_plan``; the exactness check is ``d4s2.pool_exactness.pool_for_binder``; the scope
is ``d4s2.selection.in_scope`` (CR-06).  Output is counts only.

    python -m d4s2.mappable_pool                 # DEV pool  -> build/spike/MAPPABLE_POOL_DEV.{json,md}
    python -m d4s2.mappable_pool --pool confirm  # CONFIRM   -> build/spike/MAPPABLE_POOL_CONFIRM.json
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from d4s2 import exact_answers
from d4s2.exact_answers import FAMILIES, PER_BINDER_FAMILY_CAP
from d4s2.fileutil import write_text
from d4s2.packs import BinderContext, Unmapped, make_plan
from d4s2.part_a import INDUSTRIES, sha256_file
from d4s2.pool_exactness import pool_for_binder
from d4s2.shortcuts import BinderIndex

MANIFESTS = {"dev": "WORLD_MANIFEST_DEV.csv", "confirm": "WORLD_MANIFEST_CONFIRM.csv"}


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


def _blank() -> dict[str, Any]:
    return {
        "eligible": 0, "in_scope": 0, "out_of_scope": 0,
        "in_scope_mappable": 0, "in_scope_mappable_not_degenerate": 0, "in_scope_unmapped": 0,
        "in_scope_reasons": Counter(), "in_scope_exactness_failed": 0,
        "out_of_scope_mappable": 0, "out_of_scope_unmapped": 0, "out_of_scope_reasons": Counter(),
        "exactness_failed_all": 0, "cells_under_cr06": 0,
        "shortcut_scanned_in_scope": 0, "shortcut_other_in_scope": 0, "shortcut_other_document_in_scope": 0,
        "shortcut_scanned_all": 0, "shortcut_other_all": 0, "shortcut_other_document_all": 0,
    }


def analyse(repo_root: Path, pool: str = "dev") -> dict[str, Any]:
    from d4s2.selection import in_scope  # imported here: selection imports this module

    manifest = repo_root / "build" / "spike" / MANIFESTS[pool]
    rows = list(csv.DictReader(manifest.open("r", encoding="utf-8", newline="")))
    cells: dict[str, dict[str, Any]] = {f"{i}|{f}": _blank() for i in INDUSTRIES for f in FAMILIES}
    per_binder: dict[str, list[int]] = defaultdict(list)
    for row in rows:
        industry, seed = row["industry"], int(row["seed"])
        private = repo_root / "private" / f"{industry}_{seed}" / "sampled_world"
        assert sha256_file(private / "sampled_world.json") == row["world_sha256"]
        ctx = BinderContext(repo_root, industry, seed)
        index = BinderIndex(ctx.binder)
        exactness = {
            (cell["family"], cell["cell"]): not (cell["formula_eq_gold"] and cell["cellmap_eq_gold"] and cell["displayed_eq_gold"])
            for cell in pool_for_binder(repo_root, industry, seed, row["world_sha256"], row["pbc_file_map_sha256"])["cells"]
        }
        binder_counts: Counter[str] = Counter()
        binder_scope: Counter[str] = Counter()
        for candidate in full_pool_candidates(repo_root, industry, seed):
            key = f"{industry}|{candidate['family']}"
            c = cells[key]
            c["eligible"] += 1
            failed = exactness[(candidate["family"], candidate["target_cell"])]
            c["exactness_failed_all"] += failed
            scoped = in_scope(ctx, candidate)
            c["in_scope" if scoped else "out_of_scope"] += 1
            binder_scope[key] += scoped
            if scoped:
                c["in_scope_exactness_failed"] += failed
            try:
                plan, _ = make_plan(ctx, candidate)
            except Unmapped as problem:
                if scoped:
                    c["in_scope_unmapped"] += 1
                    c["in_scope_reasons"][problem.reason] += 1
                else:
                    c["out_of_scope_unmapped"] += 1
                    c["out_of_scope_reasons"][problem.reason] += 1
                continue
            c["in_scope_mappable" if scoped else "out_of_scope_mappable"] += 1
            if plan.tag is not None:
                continue
            if scoped:
                c["in_scope_mappable_not_degenerate"] += 1
                binder_counts[key] += 1
            target_table = ctx.tables[plan.target_table]
            found = index.hits(
                plan.key, candidate["gold_value"],
                (target_table.document, target_table.sheet, plan.target_row.number),
                {(ctx.tables[name].document, ctx.tables[name].sheet, true_row.number) for name, true_row in plan.true_rows})
            sources = {(ctx.tables[name].document, ctx.tables[name].sheet) for name, _ in plan.true_rows}
            sources.add((target_table.document, target_table.sheet))
            other_document = any(hit not in sources for hit in found["other"])
            c["shortcut_scanned_all"] += 1
            c["shortcut_other_all"] += bool(found["other"])
            c["shortcut_other_document_all"] += other_document
            if scoped:
                c["shortcut_scanned_in_scope"] += 1
                c["shortcut_other_in_scope"] += bool(found["other"])
                c["shortcut_other_document_in_scope"] += other_document
        for key in cells:
            if key.startswith(industry + "|"):
                per_binder[key].append(binder_counts[key])
                cells[key]["cells_under_cr06"] += min(PER_BINDER_FAMILY_CAP, binder_scope[key])
        print(f"analysed {industry} {seed}", flush=True)
    out: dict[str, Any] = {"pool": pool, "binders": len(rows), "cells": {}}
    for key, c in cells.items():
        counts = per_binder[key] or [0]
        out["cells"][key] = {
            **{k: v for k, v in c.items() if not isinstance(v, Counter)},
            "in_scope_reasons": dict(c["in_scope_reasons"]), "out_of_scope_reasons": dict(c["out_of_scope_reasons"]),
            "in_scope_mappable_not_degenerate_per_binder": {
                "mean": round(statistics.mean(counts), 2), "min": min(counts), "max": max(counts)},
            "binders_with_fewer_than_6_in_scope_mappable": sum(1 for n in counts if n < PER_BINDER_FAMILY_CAP),
        }
    cs = list(out["cells"].values())
    out["criterion"] = {
        "in_scope_value_mismatches": sum(c["in_scope_reasons"].get("OPERAND_VALUE_MISMATCH", 0)
                                         + c["in_scope_reasons"].get("OPERAND_COUNT_MISMATCH", 0) for c in cs),
        "in_scope_exactness_failed": sum(c["in_scope_exactness_failed"] for c in cs),
        "in_scope_display_failures": sum(c["in_scope_unmapped"] for c in cs),
        "all_exactness_failed": sum(c["exactness_failed_all"] for c in cs),
    }
    out["criterion"]["confirmed"] = (out["criterion"]["in_scope_value_mismatches"] == 0
                                     and out["criterion"]["in_scope_exactness_failed"] == 0
                                     and out["criterion"]["in_scope_display_failures"] == 0)
    return out


def render(result: dict[str, Any], title: str) -> str:
    cells = result["cells"]
    lines = [f"# {title}", "",
             "Counts only. Part B's kept set is unchanged by this analysis. All structurally eligible cells (per-binder cap lifted) are run through "
             "the display check used for the packs (CR-03) and split by the CR-06 fiscal-year scope. \"Mappable\" means the declared operands are "
             "displayed under the numeric rule; the degenerate ARITHMETIC tag follows CR-04. Exactness compares formula, generator cell map and "
             "delivered cell with the world value (exact `Decimal` equality).", "",
             f"Binders: {result['binders']}.", "",
             "| Industry | Family | Eligible | In scope (CR-06) | Out of scope | In scope: mappable | In scope: mappable, not degenerate | In scope: unmapped | "
             "In scope: NO_OPERAND_RECORD | In scope: VALUE or COUNT mismatch | In scope: exactness failures | Cells kept under CR-06 | "
             "In-scope mappable-not-degenerate per binder (mean / min / max) | Binders with < 6 |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|"]
    for key, c in cells.items():
        industry, family = key.split("|")
        r, p = c["in_scope_reasons"], c["in_scope_mappable_not_degenerate_per_binder"]
        mism = r.get("OPERAND_VALUE_MISMATCH", 0) + r.get("OPERAND_COUNT_MISMATCH", 0)
        lines.append(f"| {industry} | {family} | {c['eligible']} | {c['in_scope']} | {c['out_of_scope']} | {c['in_scope_mappable']} | "
                     f"{c['in_scope_mappable_not_degenerate']} | {c['in_scope_unmapped']} | {r.get('NO_OPERAND_RECORD', 0)} | {mism} | "
                     f"{c['in_scope_exactness_failed']} | {c['cells_under_cr06']} | {p['mean']} / {p['min']} / {p['max']} | "
                     f"{c['binders_with_fewer_than_6_in_scope_mappable']} |")
    lines += ["", "Out-of-scope cells (invoice date outside the audited fiscal year), for contrast:", "",
              "| Industry | Family | Out of scope | Out of scope: mappable | Out of scope: unmapped | of which NO_OPERAND_RECORD |",
              "|---|---|---:|---:|---:|---:|"]
    for key, c in cells.items():
        industry, family = key.split("|")
        if c["out_of_scope"]:
            lines.append(f"| {industry} | {family} | {c['out_of_scope']} | {c['out_of_scope_mappable']} | {c['out_of_scope_unmapped']} | "
                         f"{c['out_of_scope_reasons'].get('NO_OPERAND_RECORD', 0)} |")
    lines += ["", "Shortcut rate (CR-02 definition, see `PACK_FUNNEL_DEV.md`) over the mappable, not degenerate cells of the whole eligible pool:", "",
              "| Industry | Family | Scope | Cells scanned | Shortcut: other record | rate | of which in a different document or sheet | rate |",
              "|---|---|---|---:|---:|---:|---:|---:|"]
    for key, c in cells.items():
        industry, family = key.split("|")
        for scope, tag in (("in scope", "in_scope"), ("all", "all")):
            n = c[f"shortcut_scanned_{tag}"]
            if n:
                lines.append(f"| {industry} | {family} | {scope} | {n} | {c[f'shortcut_other_{tag}']} | "
                             f"{100 * c[f'shortcut_other_{tag}'] / n:.1f}% | {c[f'shortcut_other_document_{tag}']} | "
                             f"{100 * c[f'shortcut_other_document_{tag}'] / n:.1f}% |")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--pool", choices=("dev", "confirm"), default="dev")
    args = parser.parse_args()
    root = args.repo_root.resolve()
    result = analyse(root, args.pool)
    spike = root / "build" / "spike"
    name = args.pool.upper()
    write_text(spike / f"MAPPABLE_POOL_{name}.json", json.dumps(result, indent=2, sort_keys=True) + "\n")
    if args.pool == "dev":
        write_text(spike / "MAPPABLE_POOL_DEV.md",
                   render(result, "P-GEN-1: how many eligible cells can be given a displayed-operand pack (DEV, by CR-06 scope)"))
    print(render(result, f"MAPPABLE POOL {name}"))
    print(json.dumps(result["criterion"]))


if __name__ == "__main__":
    main()
