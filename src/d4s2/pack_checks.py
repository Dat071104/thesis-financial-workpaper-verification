"""Checks a built pack against its private gold record and the delivered workbook (CR-01, CR-02).

Used as a build-time guard in ``d4s2.pack_run`` and by ``tests/spike/test_packs.py`` (which also
proves the checks catch a deliberately leaked cell).
"""

from __future__ import annotations

import json
import re
from decimal import Decimal
from pathlib import Path
from typing import Any

from d4s2.delivered import Table, render_value
from d4s2.packs import K

#: strings that would reveal where the private answer store is or how it names things
FORBIDDEN_NAMES = (
    "private", "spike_out", "sampled_world", "pbc_file_map", "pbc_validation", "PACK_GOLD", "PACK_UNMAPPED",
    "PART_B_TARGETS", "gold_value", "gold_record_id", "gold_table", "gold_field", "operands", "expression",
)
#: world tables whose identifiers and snake_case column names are answer-store vocabulary
WORLD_TABLES = (
    "customer_invoice", "customer_invoice_line", "staffing_time_entry", "inventory_item",
    "inventory_lot_balance", "inventory_rollforward", "fulfillment_event",
)


def contains_number(text: str, value: str) -> bool:
    """True if ``value`` (a decimal string) appears as a standalone number in ``text``."""
    number = Decimal(value)
    forms = {format(number, "f"), format(number.normalize(), "f")}
    if number == number.to_integral_value():
        forms.add(str(int(number)))
    for form in forms:
        pattern = rf"(?<![\w/-])(?<!\d[.,]){re.escape(form)}(?![\w/-])(?![.,]\d)"
        if re.search(pattern, text):
            return True
    return False


def verify_pack(tables: dict[str, Table], payload: dict[str, Any], gold: dict[str, Any]) -> list[str]:
    """Return a list of violations (empty = the pack respects the masking rules)."""
    problems: list[str] = []
    records = payload["records"]
    if set(payload) != {"pack_id", "task_text", "records"}:
        problems.append(f"unexpected payload keys: {sorted(payload)}")
    if [r["record_id"] for r in records] != [f"r{i}" for i in range(1, K + 1)]:
        problems.append("payload does not hold exactly K records r1..rK")
        return problems
    gold_by_id = {r["record_id"]: r for r in gold["records"]}
    target = (gold["target"]["document"], gold["target"]["sheet"], gold["target"]["row"])
    on_target_row = []
    for record in records:
        meta = gold_by_id[record["record_id"]]
        table, row = tables[meta["table"]], tables[meta["table"]].by_number[meta["row"]]
        labels = [f["label"] for f in record["fields"]]
        if labels != meta["shown_labels"]:
            problems.append(f"{record['record_id']}: shown labels differ from the profile")
        for item in record["fields"]:
            label = item["label"]
            if label in meta["masked_labels"]:
                problems.append(f"{record['record_id']}: masked column {label!r} is shown")
            if item["kind"] == "number" and label not in meta["operand_labels"]:
                problems.append(f"{record['record_id']}: numeric cell {label!r} is not a declared operand")
            if (item["kind"], item["value"]) != render_value(row.cells[label].value):
                problems.append(f"{record['record_id']}: {label!r} is not the delivered value")
        if (meta["document"], meta["sheet"], meta["row"]) == target:
            on_target_row.append(record["record_id"])
            if gold["gold_value"] and any(
                f["kind"] == "number" and Decimal(f["value"]) == Decimal(gold["gold_value"]) for f in record["fields"]
            ):
                problems.append(f"{record['record_id']}: target row shows the gold value")
        if meta["role"] == "distractor" and meta["key"] == gold["key"]:
            problems.append(f"{record['record_id']}: distractor shares the target key")
        if meta["role"] == "true" and meta["key"] != gold["key"]:
            problems.append(f"{record['record_id']}: true record has another key")
    if gold["family"] == "ARITHMETIC":
        if len(on_target_row) != 1:
            problems.append("ARITHMETIC pack must hold the target row exactly once")
    elif on_target_row:
        problems.append("COPY/AGGREGATE pack holds a record from the target row")
    if contains_number(payload["task_text"], gold["gold_value"]):
        problems.append("task text contains the gold value")
    return problems


#: world identifier columns that the gold store holds (customer or assignment ids are displayed in the
#: delivered workbooks, so they are not answer-store identifiers)
ANSWER_STORE_ID_COLUMNS = (
    "customer_invoice_id", "customer_invoice_line_id", "staffing_time_entry_id",
    "inventory_lot_balance_id", "inventory_item_id",
)


def vocabulary(world_path: Path) -> tuple[set[str], set[str]]:
    """Answer-store identifier values and snake_case column names of the world tables."""
    world = json.loads(world_path.read_text(encoding="utf-8"))
    identifiers: set[str] = set()
    names: set[str] = set()
    for table in WORLD_TABLES:
        for record in world.get(table) or []:
            for name, value in record.items():
                if "_" in name:
                    names.add(name)
                if name in ANSWER_STORE_ID_COLUMNS and isinstance(value, str) and len(value) >= 4:
                    identifiers.add(value)
    return identifiers, names


def leakage_problems(payload_text: str, identifiers: set[str], names: set[str]) -> list[str]:
    problems = [f"answer-store name in pack: {name}" for name in FORBIDDEN_NAMES if name in payload_text]
    problems += [f"world column name in pack: {name}" for name in sorted(names) if name in payload_text]
    problems += [f"world identifier in pack: {ident}" for ident in sorted(identifiers) if ident in payload_text]
    return problems
