"""Builder addition to Part B: exactness over the FULL structurally eligible pool.

Part B (``exact_answers``) keeps the first six eligible cells per family per binder and proves
those exact.  That says little about the cells it did not look at.  This module runs the same
three templates over *every* structurally eligible cell and counts, per industry and family,
how often the independent formula, the generator's ``cell_map`` value and the value displayed in
the delivered workbook each equal the retained world value (exact ``Decimal`` equality, no
tolerance).  Selection is NOT changed: eligibility mirrors ``exact_answers`` and is cross-checked
against its eligible counts and its first-six selection.

It also reports the eligibility funnel, per-binder statistics, operands per cell, which kept cells
sit on the same worksheet row, and an informational check of whether the ARITHMETIC operands can
be seen on the displayed row.  Nothing here changes which cells are kept.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import statistics
from collections import Counter, defaultdict
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

from openpyxl import load_workbook

from d4s2.exact_answers import (
    FAMILIES,
    INVENTORY_ROLL_FILE,
    PER_BINDER_FAMILY_CAP,
    REVENUE_FILE,
    amount,
    mapped_rows,
    number,
    unique_file,
)
from d4s2.part_a import DEV_SEEDS, INDUSTRIES, sha256_file

BEGIN = "<!-- BEGIN BUILDER ADDITION (Phase 0): full-pool exactness, funnel, per-binder statistics -->"
END = "<!-- END BUILDER ADDITION -->"
MISMATCH_EXAMPLE_LIMIT = 25


def _sheet_cells(path: Path, sheet: str) -> tuple[dict[str, Any], dict[str, str]]:
    """Return ``coordinate -> cached value`` and ``coordinate -> data_type`` for one worksheet."""
    values: dict[str, Any] = {}
    types: dict[str, str] = {}
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        worksheet = book[sheet or book.sheetnames[0]]
        for row in worksheet.iter_rows():
            for cell in row:
                if cell.value is not None:
                    values[cell.coordinate] = cell.value
    finally:
        book.close()
    book = load_workbook(path, read_only=True, data_only=False)
    try:
        worksheet = book[sheet or book.sheetnames[0]]
        for row in worksheet.iter_rows():
            for cell in row:
                if cell.value is not None:
                    types[cell.coordinate] = cell.data_type
    finally:
        book.close()
    return values, types


def _displayed_number(value: Any) -> Decimal | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        return Decimal(str(value))
    except Exception:  # noqa: BLE001 - any non-numeric display counts as "not equal"
        return None


CENT = Decimal("0.01")


def _row_recoverable(family: str, industry: str, q: Decimal | None, p: Decimal | None,
                     t: Decimal | None, gold: Decimal) -> bool:
    """Can the masked target be recovered from the OTHER displayed cells of the same row?

    Informational. Uses only Quantity, Price and Total with the relation Total = Quantity x Price
    (rounded to cents): ARITHMETIC target Total = Quantity x Price; COPY target Price (staffing) =
    Total / Quantity; COPY target Quantity (manufacturing) and AGGREGATE target Quantity (staffing)
    = Total / Price.  Recovered values are rounded half-up to cents and compared exactly with the
    world value.
    """
    try:
        if family == "ARITHMETIC":
            return q is not None and p is not None and (q * p).quantize(CENT, ROUND_HALF_UP) == gold
        if family == "COPY" and industry == "staffing_services":
            return t is not None and q not in (None, 0) and (t / q).quantize(CENT, ROUND_HALF_UP) == gold
        if family in ("COPY", "AGGREGATE") and industry in ("manufacturing", "staffing_services"):
            return t is not None and p not in (None, 0) and (t / p).quantize(CENT, ROUND_HALF_UP) == gold
    except ArithmeticError:
        return False
    return False


def _record(family: str, key: str, mapped: dict[str, Any], target: dict[str, Any],
            operands: int, formula: Decimal, gold: Decimal, cells: dict[str, Any],
            types: dict[str, str], file_tag: str) -> dict[str, Any]:
    coordinate = target["cell"]
    shown = _displayed_number(cells.get(coordinate))
    return {
        "family": family, "key": key, "file": file_tag, "row": mapped.get("_row"), "cell": coordinate,
        "operands": operands,
        "formula_eq_gold": formula == gold,
        "cellmap_eq_gold": number(target["value"]) == gold,
        "displayed_eq_gold": shown is not None and shown == gold,
        "displayed_is_formula": types.get(coordinate) == "f",
        "displayed_missing": coordinate not in cells,
        "formula": str(formula), "gold": str(gold),
        "cellmap": str(target["value"]), "displayed": None if shown is None else str(shown),
    }


def _row_number(mapped: dict[str, Any]) -> int:
    from openpyxl.utils.cell import coordinate_from_string

    first = next(value for field, value in mapped.items() if field != "_sheet")
    return coordinate_from_string(first["cell"])[1]


def pool_for_binder(repo_root: Path, industry: str, seed: int, world_hash: str, map_hash: str) -> dict[str, Any]:
    private = repo_root / "private" / f"{industry}_{seed}"
    binder = repo_root / "spike_out" / "dev" / f"{industry}_{seed}"
    world_path = private / "sampled_world" / "sampled_world.json"
    map_path = private / "sampled_world" / "pbc_file_map.json"
    if sha256_file(world_path) != world_hash or sha256_file(map_path) != map_hash:
        raise AssertionError(f"source hashes changed: {industry} {seed}")
    world = json.loads(world_path.read_text(encoding="utf-8"))
    files = json.loads(map_path.read_text(encoding="utf-8"))["files"]
    cells_out: list[dict[str, Any]] = []
    funnel: Counter[str] = Counter()
    diagnostics: Counter[str] = Counter()

    # ---------------- revenue file (COPY, ARITHMETIC, staffing AGGREGATE) -------------------
    entry = unique_file(files, REVENUE_FILE)
    rev_path = (binder / entry["path"].replace("\\", "/")).resolve()
    invoices = {str(r["invoice_number"]): r for r in world["customer_invoice"]}
    lines: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for line in world["customer_invoice_line"]:
        lines[str(line["customer_invoice_id"])].append(line)
    time_entries: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for time_entry in world.get("staffing_time_entry") or []:
        time_entries[str(time_entry["customer_invoice_line_id"])].append(time_entry)

    rows = mapped_rows(entry)
    assert len({r["_sheet"] for r in rows}) == 1, "revenue file maps more than one sheet"
    funnel["revenue_mapped_rows"] = len(rows)
    options = []
    for mapped in rows:
        marker = mapped.get("Invoice")
        if not marker:
            continue
        funnel["revenue_rows_with_invoice_marker"] += 1
        invoice = invoices[str(marker["value"])]
        source_lines = lines[str(invoice["customer_invoice_id"])]
        if len(source_lines) != 1:
            funnel["revenue_rows_multi_line_invoice_excluded"] += 1
            continue
        funnel["revenue_rows_single_line_invoice"] += 1
        mapped["_row"] = _row_number(mapped)
        options.append((str(invoice["invoice_number"]), mapped, source_lines[0]))
    options.sort(key=lambda item: item[0])
    cells, types = _sheet_cells(rev_path, options[0][1]["_sheet"] if options else "")

    copy_field = "Quantity" if industry == "manufacturing" else "Price"
    copy_source = "quantity" if industry == "manufacturing" else "unit_price"
    fields = ("gross_amount", "discount_amount", "freight_amount", "rebate_amount", "tax_amount")
    for key, mapped, line in options:
        shown = {f: _displayed_number(cells.get(mapped[f]["cell"])) for f in
                 ("Quantity", "Price", "Total") if f in mapped}
        q, p, t = shown.get("Quantity"), shown.get("Price"), shown.get("Total")
        if copy_field in mapped:
            record = _record(
                "COPY", key, mapped, mapped[copy_field], 1,
                number(line[copy_source]), number(line[copy_source]), cells, types, "revenue")
            record["row_recoverable"] = _row_recoverable("COPY", industry, q, p, t, number(line[copy_source]))
            cells_out.append(record)
        if "Total" in mapped:
            values = [amount(line, f) for f in fields]
            formula = values[0] - values[1] + values[2] - values[3] + values[4]
            record = _record("ARITHMETIC", key, mapped, mapped["Total"], 5,
                             formula, number(line["net_amount"]), cells, types, "revenue")
            record["row_recoverable"] = _row_recoverable("ARITHMETIC", industry, q, p, t, number(line["net_amount"]))
            cells_out.append(record)
            diagnostics["arithmetic_rows"] += 1
            diagnostics["rebate_nonzero_rows"] += int(amount(line, "rebate_amount") != 0)
            diagnostics["discount_nonzero_rows"] += int(amount(line, "discount_amount") != 0)
            diagnostics["freight_nonzero_rows"] += int(amount(line, "freight_amount") != 0)
            diagnostics["tax_nonzero_rows"] += int(amount(line, "tax_amount") != 0)
            diagnostics["world_gross_ne_qty_x_unit_price_rows"] += int(
                amount(line, "gross_amount") != number(line["quantity"]) * number(line["unit_price"]))
        if industry == "staffing_services" and "Quantity" in mapped:
            count = len(time_entries[str(line["customer_invoice_line_id"])])
            funnel[f"staffing_single_line_rows_with_quantity_time_entries_{'0' if count == 0 else '1' if count == 1 else '2to6' if count <= 6 else 'gt6'}"] += 1
            if 2 <= count <= 6:
                sources = sorted(time_entries[str(line["customer_invoice_line_id"])],
                                 key=lambda r: str(r["staffing_time_entry_id"]))
                formula = sum((number(r["billable_hours"]) for r in sources), Decimal(0))
                record = _record(
                    "AGGREGATE", key, mapped, mapped["Quantity"], len(sources),
                    formula, number(line["quantity"]), cells, types, "revenue")
                record["row_recoverable"] = _row_recoverable("AGGREGATE", industry, q, p, t, number(line["quantity"]))
                cells_out.append(record)
    funnel["revenue_cells_copy_eligible"] = sum(c["family"] == "COPY" for c in cells_out)
    diagnostics["revenue_displayed_fields:" + "|".join(sorted(
        {f for m in rows for f in m if f not in ("_sheet", "_row")}))] += 1

    # ---------------- manufacturing inventory (AGGREGATE) ---------------------------------
    if industry == "manufacturing":
        inv_entry = unique_file(files, INVENTORY_ROLL_FILE)
        inv_path = (binder / inv_entry["path"].replace("\\", "/")).resolve()
        items = {str(i["sku"]): i for i in world["inventory_item"]}
        rolls = {str(r["inventory_item_id"]): r for r in world["inventory_rollforward"]}
        lots: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for lot in world["inventory_lot_balance"]:
            lots[str(lot["inventory_item_id"])].append(lot)
        inv_rows = mapped_rows(inv_entry)
        assert len({r["_sheet"] for r in inv_rows}) == 1, "inventory file maps more than one sheet"
        funnel["inventory_mapped_rows"] = len(inv_rows)
        inv_options = []
        for mapped in inv_rows:
            marker = mapped.get("SKU")
            if not marker or "Gross inventory" not in mapped:
                continue
            funnel["inventory_rows_with_sku_and_gross_inventory"] += 1
            item = items[str(marker["value"])]
            item_id = str(item["inventory_item_id"])
            count = len(lots[item_id])
            funnel[f"inventory_rows_lots_{'0' if count == 0 else '1' if count == 1 else '2to6' if count <= 6 else 'gt6'}"] += 1
            if 2 <= count <= 6:
                mapped["_row"] = _row_number(mapped)
                inv_options.append((str(item["sku"]), mapped, rolls[item_id], lots[item_id]))
        inv_options.sort(key=lambda item: item[0])
        inv_cells, inv_types = _sheet_cells(inv_path, inv_options[0][1]["_sheet"] if inv_options else "")
        for key, mapped, roll, sources in inv_options:
            sources = sorted(sources, key=lambda r: str(r["inventory_lot_balance_id"]))
            formula = sum((number(r["extended_cost"]) for r in sources), Decimal(0))
            record = _record(
                "AGGREGATE", key, mapped, mapped["Gross inventory"], len(sources),
                formula, number(roll["ending_gross_cost"]), inv_cells, inv_types, "inventory")
            record["row_recoverable"] = None  # inventory file: no Quantity x Price relation
            cells_out.append(record)

    # first-six selection flag, per family, in sorted-key order (mirrors exact_answers)
    seen: Counter[str] = Counter()
    for record in cells_out:  # cells_out is in sorted-key order within each family
        seen[record["family"]] += 1
        record["selected"] = seen[record["family"]] <= PER_BINDER_FAMILY_CAP
    return {"cells": cells_out, "funnel": funnel, "diagnostics": diagnostics}


def _dist(values: list[float]) -> dict[str, float]:
    return {"mean": round(statistics.mean(values), 3), "min": min(values), "max": max(values)} if values else {}


def run_pool(repo_root: Path, targets_path: Path | None = None) -> dict[str, Any]:
    manifest = repo_root / "build" / "spike" / "WORLD_MANIFEST_DEV.csv"
    with manifest.open("r", encoding="utf-8", newline="") as stream:
        manifest_rows = list(csv.DictReader(stream))
    assert len(manifest_rows) == 20
    per_binder: dict[tuple[str, str], dict[int, dict[str, Any]]] = defaultdict(dict)
    funnel_total: dict[str, Counter[str]] = {i: Counter() for i in INDUSTRIES}
    diagnostics: dict[str, Counter[str]] = {i: Counter() for i in INDUSTRIES}
    examples: list[dict[str, Any]] = []
    selected_keys: set[tuple[str, int, str, str]] = set()
    for row in manifest_rows:
        industry, seed = row["industry"], int(row["seed"])
        result = pool_for_binder(repo_root, industry, seed, row["world_sha256"], row["pbc_file_map_sha256"])
        per_binder[(industry, "cells")][seed] = result["cells"]
        funnel_total[industry].update(result["funnel"])
        diagnostics[industry].update(result["diagnostics"])
        for cell in result["cells"]:
            if cell["selected"]:
                selected_keys.add((industry, seed, cell["family"], cell["cell"]))
            if not (cell["formula_eq_gold"] and cell["cellmap_eq_gold"] and cell["displayed_eq_gold"]):
                if len(examples) < MISMATCH_EXAMPLE_LIMIT * 3:
                    examples.append({"industry": industry, "seed": seed, **cell})
        print(f"pooled {industry} {seed}: {len(result['cells'])} eligible cells", flush=True)

    # cross-check against Part B's own selection, if its target file is available
    selection_check = "not run (no Part B targets file)"
    if targets_path and targets_path.is_file():
        part_b = {
            (c["industry"], c["seed"], c["family"], c["target_cell"])
            for c in (json.loads(line) for line in targets_path.read_text(encoding="utf-8").splitlines())
        }
        selection_check = "identical" if part_b == selected_keys else (
            f"DIFFERENT: part_b_only={len(part_b - selected_keys)} pool_only={len(selected_keys - part_b)}")

    stats: dict[str, Any] = {}
    for industry in INDUSTRIES:
        for family in FAMILIES:
            by_binder = {seed: [c for c in cells if c["family"] == family]
                         for seed, cells in per_binder[(industry, "cells")].items()}
            pool = [c for cells in by_binder.values() for c in cells]
            if not pool:
                continue
            kept = [c for c in pool if c["selected"]]
            stats[f"{industry}|{family}"] = {
                "eligible": len(pool),
                "formula_ne_world": sum(not c["formula_eq_gold"] for c in pool),
                "cellmap_ne_world": sum(not c["cellmap_eq_gold"] for c in pool),
                "displayed_ne_world": sum(not c["displayed_eq_gold"] for c in pool),
                "displayed_formula_cells": sum(c["displayed_is_formula"] for c in pool),
                "displayed_missing": sum(c["displayed_missing"] for c in pool),
                "any_check_failed": sum(not (c["formula_eq_gold"] and c["cellmap_eq_gold"] and c["displayed_eq_gold"]) for c in pool),
                "row_recoverable_eligible": sum(c["row_recoverable"] is True for c in pool),
                "row_recoverable_kept": sum(c["row_recoverable"] is True for c in kept),
                "kept": len(kept),
                "kept_any_check_failed": sum(not (c["formula_eq_gold"] and c["cellmap_eq_gold"] and c["displayed_eq_gold"]) for c in kept),
                "eligible_per_binder": _dist([len(v) for v in by_binder.values()]),
                "kept_per_binder": _dist([sum(c["selected"] for c in v) for v in by_binder.values()]),
                "binders_with_zero_eligible": sum(1 for v in by_binder.values() if not v),
                "binders_with_fewer_than_6_eligible": sum(1 for v in by_binder.values() if len(v) < PER_BINDER_FAMILY_CAP),
                "operands_per_kept_cell": _dist([c["operands"] for c in kept]),
                "operands_per_eligible_cell": _dist([c["operands"] for c in pool]),
            }
    # kept cells that share a worksheet row (per binder, file, family pair)
    overlap: dict[str, Any] = {}
    for industry in INDUSTRIES:
        shared_pairs: Counter[str] = Counter()
        kept_cells_total = 0
        kept_rows_total: set = set()
        for seed, cells in per_binder[(industry, "cells")].items():
            by_row: dict[tuple, set[str]] = defaultdict(set)
            for c in cells:
                if c["selected"]:
                    kept_cells_total += 1
                    by_row[(c["file"], c["row"])].add(c["family"])
            for (tag, row), families in by_row.items():
                kept_rows_total.add((seed, tag, row))
                if len(families) > 1:
                    shared_pairs["+".join(sorted(families))] += 1
        overlap[industry] = {
            "kept_cells": kept_cells_total,
            "distinct_kept_rows": len(kept_rows_total),
            "rows_carrying_more_than_one_kept_family": dict(shared_pairs),
        }
    return {
        "stats": stats,
        "funnel": {i: dict(sorted(c.items())) for i, c in funnel_total.items()},
        "diagnostics": {i: dict(sorted(c.items())) for i, c in diagnostics.items()},
        "row_overlap": overlap,
        "selection_cross_check_vs_part_b": selection_check,
        "mismatch_examples": examples,
    }


def render_block(result: dict[str, Any], coverage_text: str) -> str:
    stats = result["stats"]
    # Part B's eligible counts, parsed from its table, must equal the pool sizes
    consistent = True
    for line in coverage_text.splitlines():
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) == 5 and parts[0] in INDUSTRIES and parts[1] in FAMILIES:
            consistent &= int(parts[2]) == stats[f"{parts[0]}|{parts[1]}"]["eligible"]
    lines = [BEGIN, "", "## Builder addition (Phase 0): full eligible pool, not only the kept cells", "",
             "Everything below was added by the builder after Parts A and B were committed. "
             "The selection rule above is unchanged (first 6 per family per binder). "
             "The three templates were run over **all** structurally eligible cells on the 20 DEV binders. "
             "For each cell, three values are compared with the retained-world value by exact `Decimal` "
             "equality (no tolerance): the independent formula, the generator's `cell_map` value, and the "
             "value read from the delivered workbook cell.", "",
             f"Eligible counts here equal the table above: **{consistent}**. "
             f"First-six selection equals Part B's target file: **{result['selection_cross_check_vs_part_b']}**.", "",
             "| Industry | Family | Eligible | Formula != world | cell_map != world | Displayed != world | Displayed cells that are formulas | Kept | Kept that fail any check |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for key, s in stats.items():
        industry, family = key.split("|")
        lines.append(f"| {industry} | {family} | {s['eligible']} | {s['formula_ne_world']} | {s['cellmap_ne_world']} | "
                     f"{s['displayed_ne_world']} | {s['displayed_formula_cells']} | {s['kept']} | {s['kept_any_check_failed']} |")
    lines += ["", "COPY is a **tautology at world level**: its formula reads the same world field it is compared with, so "
              "`Formula != world` is 0 by construction. Its only independent checks are the `cell_map` and displayed-cell columns. "
              "The real independence of COPY must come from Part C: the operand must be a *displayed* record other than the masked target.", "",
              "### Per-binder statistics (10 DEV binders per industry)", "",
              "| Industry | Family | Eligible per binder (mean / min / max) | Kept per binder (mean / min / max) | Binders with < 6 eligible | Binders with 0 eligible | Operands per kept cell (mean / min / max) |",
              "|---|---|---|---|---:|---:|---|"]
    for key, s in stats.items():
        industry, family = key.split("|")
        e, k, o = s["eligible_per_binder"], s["kept_per_binder"], s["operands_per_kept_cell"]
        lines.append(f"| {industry} | {family} | {e['mean']} / {e['min']} / {e['max']} | {k['mean']} / {k['min']} / {k['max']} | "
                     f"{s['binders_with_fewer_than_6_eligible']} | {s['binders_with_zero_eligible']} | {o['mean']} / {o['min']} / {o['max']} |")
    lines += ["", "### Eligibility funnel (sum over the 10 DEV binders of each industry)", ""]
    for industry in INDUSTRIES:
        lines += [f"**{industry}**", ""]
        lines += [f"- `{k}`: {v}" for k, v in result["funnel"][industry].items()]
        lines.append("")
    lines += ["### Same worksheet row used by several kept families", ""]
    for industry in INDUSTRIES:
        o = result["row_overlap"][industry]
        lines.append(f"- {industry}: {o['kept_cells']} kept cells sit on {o['distinct_kept_rows']} distinct worksheet rows "
                     f"(rows carrying more than one kept family: {o['rows_carrying_more_than_one_kept_family'] or 'none'}). "
                     "Because selection is first-6 by invoice number for every family, COPY and ARITHMETIC targets share the same invoice rows; "
                     "a pack must mask only its own target cell and may still display the sibling cells of that row.")
    lines += ["", "### Same-row leakage and ARITHMETIC operand displayability (informational, not a selection rule)", "",
              "The displayed invoice rows carry these mapped fields (union over the 10 binders):", ""]
    for industry in INDUSTRIES:
        fields = sorted({k.split(":", 1)[1] for k in result["diagnostics"][industry] if k.startswith("revenue_displayed_fields:")})
        lines.append(f"- {industry}: {'; '.join(f.replace('|', ', ') for f in fields)}")
    lines += ["", "The ARITHMETIC template uses world fields (gross, discount, freight, rebate, tax). ", ""]
    for industry in INDUSTRIES:
        d = result["diagnostics"][industry]
        lines.append(f"- {industry}: {d.get('arithmetic_rows', 0)} eligible ARITHMETIC rows; rows with non-zero discount / freight / rebate / tax: "
                     f"{d.get('discount_nonzero_rows', 0)} / {d.get('freight_nonzero_rows', 0)} / {d.get('rebate_nonzero_rows', 0)} / {d.get('tax_nonzero_rows', 0)}; "
                     f"world gross != world quantity x world unit price: {d.get('world_gross_ne_qty_x_unit_price_rows', 0)}.")
    lines += ["", "Row-recoverable = the masked target can be recovered, rounded half-up to cents and compared exactly with the world value, "
              "from the OTHER displayed cells of the same row using Total = Quantity x Price (ARITHMETIC: Total from Quantity and Price; "
              "COPY Price: Total / Quantity; COPY Quantity and AGGREGATE Quantity: Total / Price). "
              "If this is high, masking only the target cell does not make the target depend on a separate source record.", "",
              "| Industry | Family | Eligible | Row-recoverable (eligible) | Kept | Row-recoverable (kept) |", "|---|---|---:|---:|---:|---:|"]
    for key, s in stats.items():
        industry, family = key.split("|")
        if industry == "manufacturing" and family == "AGGREGATE":
            lines.append(f"| {industry} | {family} | {s['eligible']} | n/a (inventory file) | {s['kept']} | n/a |")
        else:
            lines.append(f"| {industry} | {family} | {s['eligible']} | {s['row_recoverable_eligible']} | {s['kept']} | {s['row_recoverable_kept']} |")
    lines += ["", "Mismatch examples (if any) are written to `private/POOL_MISMATCH_EXAMPLES_DEV.jsonl`, not to this file. "
              "Raw numbers: `build/spike/POOL_EXACTNESS_DEV.json`. Reproduce: `python -m d4s2.pool_exactness`.", "", END, ""]
    return "\n".join(lines)


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(text, encoding="utf-8", newline="\n")
    os.replace(temporary, path)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--targets", type=Path, default=None,
                        help="Part B PART_B_TARGETS_DEV.jsonl for the selection cross-check (default: private/)")
    parser.add_argument("--no-append", action="store_true", help="do not touch COVERAGE.md")
    args = parser.parse_args()
    root = args.repo_root.resolve()
    targets = args.targets or root / "private" / "PART_B_TARGETS_DEV.jsonl"
    result = run_pool(root, targets)
    spike = root / "build" / "spike"
    raw = {k: v for k, v in result.items() if k != "mismatch_examples"}
    raw["mismatch_example_count_recorded"] = len(result["mismatch_examples"])
    _write(spike / "POOL_EXACTNESS_DEV.json", json.dumps(raw, indent=2, sort_keys=True) + "\n")
    _write(root / "private" / "POOL_MISMATCH_EXAMPLES_DEV.jsonl",
           "".join(json.dumps(e, sort_keys=True) + "\n" for e in result["mismatch_examples"]))
    if not args.no_append:
        coverage_path = spike / "COVERAGE.md"
        text = coverage_path.read_text(encoding="utf-8")
        base = text.split(BEGIN)[0].rstrip("\n") + "\n\n"
        _write(coverage_path, base + render_block(result, base))
    failed = sum(s["any_check_failed"] for s in result["stats"].values())
    print(f"pool cells with any failed check: {failed}")


if __name__ == "__main__":
    main()
