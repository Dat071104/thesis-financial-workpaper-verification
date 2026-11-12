"""Part B: independently derive mapped numeric cells from FAB source records.

Only the private target JSONL contains values, world links, and operands. The
committed coverage report contains counts and structural exclusions only.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import os
from collections import Counter, defaultdict
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

from openpyxl import load_workbook
from openpyxl.utils.cell import coordinate_from_string

from d4s2.part_a import DEV_SEEDS, INDUSTRIES, sha256_file

PER_BINDER_FAMILY_CAP = 6
FAMILIES = ("COPY", "AGGREGATE", "ARITHMETIC")
REVENUE_FILE = "Sales invoices and customer support.xlsx"
INVENTORY_ROLL_FILE = "Inventory-to-GL reconciliation and rollforward.xlsx"
PRIVATE_REMOVED_FILES = {"planning/Financial Audit Planning Inputs.json"}


def number(value: Any) -> Decimal:
    if isinstance(value, bool) or value is None:
        raise ValueError(f"not a numeric value: {value!r}")
    return Decimal(str(value))


def amount(record: dict[str, Any], field: str) -> Decimal:
    value = record.get(field)
    return Decimal(0) if value is None or value == "" else number(value)


def mapped_rows(entry: dict[str, Any]) -> list[dict[str, Any]]:
    """Group a file's cell_map by worksheet row, preserving cell coordinates."""
    grouped: dict[tuple[str, int], dict[str, Any]] = {}
    for mapped in entry.get("cell_map") or []:
        _, row_number = coordinate_from_string(mapped["cell"])
        sheet = str(mapped.get("sheet") or "")
        row = grouped.setdefault((sheet, row_number), {"_sheet": sheet})
        field = str(mapped["field"])
        if field in row:
            raise ValueError(f"duplicate mapped field {field!r} in row {row_number}")
        row[field] = mapped
    return list(grouped.values())


def unique_file(files: list[dict[str, Any]], name: str) -> dict[str, Any]:
    found = [item for item in files if Path(item["path"].replace("\\", "/")).name == name]
    if len(found) != 1:
        raise ValueError(f"expected one file named {name!r}, found {len(found)}")
    return found[0]


def _operand(table: str, record_id: str, field: str, value: Any) -> dict[str, str]:
    return {"table": table, "record_id": str(record_id), "field": field, "value": str(value)}


def _candidate(
    *, family: str, industry: str, seed: int, entry: dict[str, Any],
    target: dict[str, Any], gold_table: str, gold_record_id: str,
    gold_field: str, gold_value: Any, operands: list[dict[str, str]],
    computed: Decimal, expression: str,
) -> dict[str, Any]:
    if family not in FAMILIES or not 1 <= len(operands) <= 6:
        raise ValueError("invalid family or operand count")
    return {
        "family": family,
        "industry": industry,
        "seed": seed,
        "request_id": entry.get("request_id"),
        "target_path": entry["path"].replace("\\", "/"),
        "target_sheet": str(target.get("sheet") or ""),
        "target_cell": target["cell"],
        "target_field": target["field"],
        "mapped_value": str(target["value"]),
        "gold_table": gold_table,
        "gold_record_id": str(gold_record_id),
        "gold_field": gold_field,
        "gold_value": str(gold_value),
        "operands": operands,
        "expression": expression,
        "computed_value": str(computed),
    }


def _validate_target(candidate: dict[str, Any], binder: Path, workbooks: dict[Path, Any]) -> None:
    expected = number(candidate["gold_value"])
    if number(candidate["computed_value"]) != expected:
        raise AssertionError(f"formula != world at {candidate['industry']} {candidate['seed']} {candidate['target_cell']}")
    if number(candidate["mapped_value"]) != expected:
        raise AssertionError(f"cell_map != world at {candidate['industry']} {candidate['seed']} {candidate['target_cell']}")
    path = (binder / candidate["target_path"]).resolve()
    if not path.is_relative_to(binder.resolve()):
        raise ValueError("mapped path escapes binder")
    if path not in workbooks:
        workbooks[path] = load_workbook(path, read_only=True, data_only=True)
    book = workbooks[path]
    sheet_name = candidate["target_sheet"] or book.sheetnames[0]
    if sheet_name not in book.sheetnames:
        raise AssertionError(f"mapped sheet missing: {sheet_name}")
    actual = book[sheet_name][candidate["target_cell"]].value
    if number(actual) != expected:
        raise AssertionError(f"displayed cell != world at {candidate['industry']} {candidate['seed']} {candidate['target_cell']}")
    candidate["target_sheet"] = sheet_name


def _revenue_candidates(
    world: dict[str, Any], files: list[dict[str, Any]], industry: str, seed: int,
) -> tuple[list[dict[str, Any]], Counter[str]]:
    entry = unique_file(files, REVENUE_FILE)
    invoices = {str(row["invoice_number"]): row for row in world["customer_invoice"]}
    if len(invoices) != len(world["customer_invoice"]):
        raise ValueError("invoice numbers are not unique")
    lines: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for line in world["customer_invoice_line"]:
        lines[str(line["customer_invoice_id"])].append(line)
    time_entries: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for time_entry in world.get("staffing_time_entry") or []:
        time_entries[str(time_entry["customer_invoice_line_id"])].append(time_entry)

    options = []
    for mapped in mapped_rows(entry):
        invoice_marker = mapped.get("Invoice")
        if not invoice_marker:
            continue
        invoice = invoices.get(str(invoice_marker["value"]))
        if invoice is None:
            raise ValueError("mapped invoice has no world record")
        source_lines = lines[str(invoice["customer_invoice_id"])]
        if len(source_lines) != 1:
            continue  # structural exclusion, before any numeric comparison
        options.append((str(invoice["invoice_number"]), mapped, source_lines[0]))
    options.sort(key=lambda item: item[0])

    eligible: Counter[str] = Counter()
    selected: list[dict[str, Any]] = []
    copy_field = "Quantity" if industry == "manufacturing" else "Price"
    copy_source = "quantity" if industry == "manufacturing" else "unit_price"
    copy_options = [(key, mapped, line) for key, mapped, line in options if copy_field in mapped]
    eligible["COPY"] += len(copy_options)
    for _, mapped, line in copy_options[:PER_BINDER_FAMILY_CAP]:
        line_id = str(line["customer_invoice_line_id"])
        selected.append(_candidate(
            family="COPY", industry=industry, seed=seed, entry=entry,
            target=mapped[copy_field], gold_table="customer_invoice_line",
            gold_record_id=line_id, gold_field=copy_source,
            gold_value=line[copy_source],
            operands=[_operand("customer_invoice_line", line_id, copy_source, line[copy_source])],
            computed=number(line[copy_source]), expression="COPY(source value)",
        ))

    arithmetic_options = [(key, mapped, line) for key, mapped, line in options if "Total" in mapped]
    eligible["ARITHMETIC"] += len(arithmetic_options)
    for _, mapped, line in arithmetic_options[:PER_BINDER_FAMILY_CAP]:
        line_id = str(line["customer_invoice_line_id"])
        fields = ("gross_amount", "discount_amount", "freight_amount", "rebate_amount", "tax_amount")
        values = [amount(line, field) for field in fields]
        computed = values[0] - values[1] + values[2] - values[3] + values[4]
        selected.append(_candidate(
            family="ARITHMETIC", industry=industry, seed=seed, entry=entry,
            target=mapped["Total"], gold_table="customer_invoice_line",
            gold_record_id=line_id, gold_field="net_amount", gold_value=line["net_amount"],
            operands=[_operand("customer_invoice_line", line_id, field, value)
                      for field, value in zip(fields, values)],
            computed=computed,
            expression="gross_amount - discount_amount + freight_amount - rebate_amount + tax_amount",
        ))

    if industry == "staffing_services":
        aggregate_options = [
            (key, mapped, line, time_entries[str(line["customer_invoice_line_id"])])
            for key, mapped, line in options
            if "Quantity" in mapped
            and 2 <= len(time_entries[str(line["customer_invoice_line_id"])]) <= 6
        ]
        eligible["AGGREGATE"] += len(aggregate_options)
        for _, mapped, line, sources in aggregate_options[:PER_BINDER_FAMILY_CAP]:
            sources = sorted(sources, key=lambda row: str(row["staffing_time_entry_id"]))
            operands = [
                _operand("staffing_time_entry", row["staffing_time_entry_id"], "billable_hours", row["billable_hours"])
                for row in sources
            ]
            selected.append(_candidate(
                family="AGGREGATE", industry=industry, seed=seed, entry=entry,
                target=mapped["Quantity"], gold_table="customer_invoice_line",
                gold_record_id=line["customer_invoice_line_id"], gold_field="quantity",
                gold_value=line["quantity"], operands=operands,
                computed=sum((number(item["value"]) for item in operands), Decimal(0)),
                expression="sum(billable_hours for the invoice line)",
            ))
    return selected, eligible


def _inventory_candidates(
    world: dict[str, Any], files: list[dict[str, Any]], industry: str, seed: int,
) -> tuple[list[dict[str, Any]], Counter[str]]:
    if industry != "manufacturing":
        return [], Counter()
    entry = unique_file(files, INVENTORY_ROLL_FILE)
    items = {str(item["sku"]): item for item in world["inventory_item"]}
    if len(items) != len(world["inventory_item"]):
        raise ValueError("inventory SKUs are not unique")
    rolls = {str(row["inventory_item_id"]): row for row in world["inventory_rollforward"]}
    lots: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for lot in world["inventory_lot_balance"]:
        lots[str(lot["inventory_item_id"])].append(lot)
    options = []
    for mapped in mapped_rows(entry):
        sku_marker = mapped.get("SKU")
        if not sku_marker or "Gross inventory" not in mapped:
            continue
        item = items.get(str(sku_marker["value"]))
        if item is None:
            raise ValueError("mapped SKU has no world record")
        item_id = str(item["inventory_item_id"])
        if item_id not in rolls:
            raise ValueError("mapped SKU has no inventory rollforward")
        sources = lots[item_id]
        if 2 <= len(sources) <= 6:
            options.append((str(item["sku"]), mapped, rolls[item_id], sources))
    options.sort(key=lambda item: item[0])
    selected = []
    for _, mapped, roll, sources in options[:PER_BINDER_FAMILY_CAP]:
        sources = sorted(sources, key=lambda row: str(row["inventory_lot_balance_id"]))
        operands = [
            _operand("inventory_lot_balance", lot["inventory_lot_balance_id"], "extended_cost", lot["extended_cost"])
            for lot in sources
        ]
        selected.append(_candidate(
            family="AGGREGATE", industry=industry, seed=seed, entry=entry,
            target=mapped["Gross inventory"], gold_table="inventory_rollforward",
            gold_record_id=roll["inventory_item_id"], gold_field="ending_gross_cost",
            gold_value=roll["ending_gross_cost"], operands=operands,
            computed=sum((number(item["value"]) for item in operands), Decimal(0)),
            expression="sum(extended_cost for the inventory item's lots)",
        ))
    return selected, Counter({"AGGREGATE": len(options)})


def build_binder(repo_root: Path, industry: str, seed: int, world_hash: str, map_hash: str) -> tuple[list[dict[str, Any]], Counter[str], list[dict[str, Any]]]:
    private = repo_root / "private" / f"{industry}_{seed}"
    binder = repo_root / "spike_out" / "dev" / f"{industry}_{seed}"
    world_path = private / "sampled_world" / "sampled_world.json"
    map_path = private / "sampled_world" / "pbc_file_map.json"
    if sha256_file(world_path) != world_hash or sha256_file(map_path) != map_hash:
        raise AssertionError(f"Part A source hashes changed: {industry} {seed}")
    validation = json.loads((private / "validation" / "pbc_validation.json").read_text())
    if validation.get("status") != "passed" or validation.get("failures"):
        raise AssertionError(f"FAB lineage validation failed: {industry} {seed}")
    world = json.loads(world_path.read_text())
    files = json.loads(map_path.read_text())["files"]
    inventory = [
        {
            "seed": seed, "industry": industry, "path": item["path"].replace("\\", "/"),
            "family": item.get("family") or "", "cell_map_count": len(item.get("cell_map") or []),
            "line_map_count": len(item.get("line_map") or []),
        }
        for item in files
    ]
    for item in inventory:
        if item["path"] in PRIVATE_REMOVED_FILES:
            item["delivery"] = "private_removed"
            continue
        path = (binder / item["path"]).resolve()
        if not path.is_relative_to(binder.resolve()) or not path.is_file():
            raise FileNotFoundError(f"mapped delivered file missing: {item['path']}")
        item["delivery"] = "delivered"
    revenue_candidates, revenue_eligible = _revenue_candidates(world, files, industry, seed)
    inventory_candidates, inventory_eligible = _inventory_candidates(world, files, industry, seed)
    candidates = revenue_candidates + inventory_candidates
    eligible = revenue_eligible + inventory_eligible
    workbooks: dict[Path, Any] = {}
    try:
        for candidate in candidates:
            _validate_target(candidate, binder, workbooks)
    finally:
        for book in workbooks.values():
            book.close()
    keys = [(c["target_path"], c["target_sheet"], c["target_cell"]) for c in candidates]
    if len(keys) != len(set(keys)):
        raise AssertionError(f"same displayed cell assigned to two families: {industry} {seed}")
    return candidates, eligible, inventory


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def run_part_b(repo_root: Path, out_dir: Path | None = None) -> dict[str, Any]:
    """Run Part B; ``out_dir`` (builder addition) redirects the three outputs for a clean re-run."""
    manifest_path = repo_root / "build" / "spike" / "WORLD_MANIFEST_DEV.csv"
    with manifest_path.open("r", encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    expected = {(industry, str(seed)) for industry in INDUSTRIES for seed in DEV_SEEDS}
    if {(row["industry"], row["seed"]) for row in rows} != expected or len(rows) != 20:
        raise ValueError("Part A manifest is not the expected 20 DEV binders")
    all_candidates: list[dict[str, Any]] = []
    eligibility: Counter[tuple[str, str]] = Counter()
    kept: Counter[tuple[str, str]] = Counter()
    inventory_rows = []
    for row in rows:
        industry, seed = row["industry"], int(row["seed"])
        candidates, eligible, files = build_binder(
            repo_root, industry, seed, row["world_sha256"], row["pbc_file_map_sha256"]
        )
        all_candidates.extend(candidates)
        inventory_rows.extend(files)
        for family in FAMILIES:
            eligibility[(industry, family)] += eligible[family]
            kept[(industry, family)] += sum(c["family"] == family for c in candidates)
        print(f"checked {industry} {seed}: {len(candidates)} exact mapped cells", flush=True)
    if any(sum(kept[(industry, family)] for industry in INDUSTRIES) < 30 for family in FAMILIES):
        raise AssertionError("a formula family has fewer than 30 exact cells")
    if len(all_candidates) != len({(c["industry"], c["seed"], c["target_path"], c["target_sheet"], c["target_cell"]) for c in all_candidates}):
        raise AssertionError("duplicate target across binders")

    private_path = (out_dir or repo_root / "private") / "PART_B_TARGETS_DEV.jsonl"
    _write_text(private_path, "".join(json.dumps(c, sort_keys=True) + "\n" for c in all_candidates))
    inventory_path = (out_dir or repo_root / "build" / "spike") / "LINEAGE_INVENTORY_DEV.csv"
    fieldnames = ("seed", "industry", "path", "family", "cell_map_count", "line_map_count", "delivery")
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(inventory_rows)
    _write_text(inventory_path, buffer.getvalue())

    timestamp = datetime.now(UTC).isoformat(timespec="seconds")
    lines = [
        "# P-GEN-1 Part B — exact-answer coverage", "",
        f"**Recorded:** {timestamp}",
        "**Result:** all selected mapped numeric cells matched their retained-world field, independent formula, and displayed workbook cell. This is Part B only; displayed-pack solvability remains Part C.",
        "", "## Fixed selection rule", "",
        f"On each of the 20 DEV binders, take the first {PER_BINDER_FAMILY_CAP} structurally eligible targets per family after sorting by invoice number or SKU. Do not replace a failing selected target with another. One source record is used for COPY, 2–6 for AGGREGATE, and five component fields for ARITHMETIC. Duplicate displayed cells are forbidden.",
        "", "- COPY: manufacturing invoice-line Quantity or staffing invoice-line Price, directly from its one world line.",
        "- AGGREGATE: staffing invoice-line Quantity from 2–6 linked time entries, or manufacturing Gross inventory from 2–6 linked lots.",
        "- ARITHMETIC: invoice-line Total = gross − discount + freight − rebate + tax.",
        "", "Eligibility uses record counts, IDs, and mapped field presence; it does not use formula success or the target value. Numeric comparison is exact `Decimal` equality, with no tolerance.",
        "", "## Counts", "",
        "| Industry | Family | Structurally eligible | Kept and exact | Mismatches |", "|---|---|---:|---:|---:|",
    ]
    for industry in INDUSTRIES:
        for family in FAMILIES:
            lines.append(f"| {industry} | {family} | {eligibility[(industry, family)]} | {kept[(industry, family)]} | 0 |")
    lines.extend(["", "## Lineage inventory", ""])
    lines.append(f"`LINEAGE_INVENTORY_DEV.csv` lists all {len(inventory_rows)} file-map entries, delivery status, mapped-cell counts, and line-map counts. FAB's `pbc_validation.json` passed on all 20 binders.")
    removed_count = sum(item["delivery"] == "private_removed" for item in inventory_rows)
    lines.append(f"{removed_count} map entries refer to the planning-input JSON moved to `private/` by Part A; these are not auditor-visible files or exact-answer targets.")
    unlinked = Counter(item["path"] for item in inventory_rows if item["cell_map_count"] == 0 and item["line_map_count"] == 0)
    lines.append(f"{sum(unlinked.values())} file entries have neither a cell map nor a line map, across {len(unlinked)} distinct paths. They are excluded from exact-answer candidates:")
    lines.extend(f"- `{path}` ({count} file-map entries across 20 binders)" for path, count in sorted(unlinked.items()))
    lines.extend(["", "Private per-cell answer values, world links, and operands are in `private/PART_B_TARGETS_DEV.jsonl`; they must not enter a model-visible pack.", ""])
    _write_text((out_dir or repo_root / "build" / "spike") / "COVERAGE.md", "\n".join(lines))
    return {"candidates": len(all_candidates), "kept": kept, "eligible": eligibility, "unlinked": len(unlinked)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="write targets JSONL, lineage CSV and COVERAGE.md here instead of private/ and build/spike/")
    args = parser.parse_args()
    result = run_part_b(args.repo_root.resolve(), args.out_dir.resolve() if args.out_dir else None)
    print(f"Part B verified {result['candidates']} exact cells across 20 DEV binders")


if __name__ == "__main__":
    main()
