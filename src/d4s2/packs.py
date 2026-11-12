"""W3: evidence packs (K = 8 records) for Part B's kept cells, with the display check and gold store.

Rules are those of ``build/spike/SOLVABILITY_RULES.md`` and the coordinator rulings CR-01..CR-05
(``build/spike/DEVIATIONS.md``).  Summary:

* The pack is built only from delivered workbook rows.  The retained world is used on the private
  side to locate and verify operands, never to fill a pack.
* A record that shares the target's key shows identifier cells and declared operand cells only;
  distractors use the same column set per document and never share the target's key.
* The target row is a pack record only for ARITHMETIC (identifiers and declared operand cells).
* Cells whose operands are not displayed are ``BUILDER_UNMAPPED`` (counted, with a reason code).
* Gold values, world links and provenance live only in ``private/PACK_GOLD_DEV.jsonl``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

from openpyxl.utils.cell import coordinate_from_string

from d4s2.delivered import Row, Table, read_table, render_value, to_decimal
from d4s2.part_a import sha256_file

K = 8
SEED = 20261112  # fixed seed for distractor tie-breaks and record order
PACK_VERSION = "pack-v1"
TOKEN = re.compile(r"[a-z0-9]+")


# ----------------------------------------------------------------------------- specifications
@dataclass(frozen=True)
class TableSpec:
    document: str
    sheet: str | None
    required: tuple[str, ...]
    key_label: str
    key_regex: str


@dataclass(frozen=True)
class Profile:
    """Columns a record of one document shows in a pack: identifier cells and operand cells."""

    ids: tuple[str, ...]
    operands: tuple[str, ...]


INV_KEY = r"INV-\d+"
SKU_KEY = r"[A-Z]{2,5}-\d+"
SPECS: dict[str, dict[str, TableSpec]] = {
    "manufacturing": {
        "INV": TableSpec("pbc_package/revenue/Sales invoices and customer support.xlsx", None,
                         ("Invoice", "Customer", "Total"), "Invoice", INV_KEY),
        "SHIP": TableSpec("pbc_package/revenue/Shipment delivery or acceptance evidence.xlsx", None,
                          ("Invoice link", "Quantity"), "Invoice link", INV_KEY),
        "DETAIL": TableSpec("pbc_package/revenue/Complete annual revenue detail.xlsx", "Annual Revenue Detail",
                            ("Invoice", "Gross", "Rebate"), "Invoice", INV_KEY),
        "LOTS": TableSpec("pbc_package/inventory/Detailed inventory listing or perpetual records.xlsx", None,
                          ("SKU", "Lot / layer key", "Total"), "SKU", SKU_KEY),
        "ROLL": TableSpec("pbc_package/inventory/Inventory-to-GL reconciliation and rollforward.xlsx", None,
                          ("SKU", "Gross inventory"), "SKU", SKU_KEY),
    },
    "staffing_services": {
        "INV": TableSpec("pbc_package/revenue/Sales invoices and customer support.xlsx", None,
                         ("Invoice", "Hours", "Bill rate", "Total"), "Invoice", INV_KEY),
        "TIME": TableSpec("pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx",
                          "Approved Assignment Time", ("Invoice", "Billable Hours", "Bill Rate"), "Invoice", INV_KEY),
        "DETAIL": TableSpec("pbc_package/revenue/Complete annual revenue detail.xlsx", None,
                            ("Staffing invoice number", "Staffing gross and net amount"),
                            "Staffing invoice number", INV_KEY),
    },
}

MFG_INV_IDS = ("Customer", "Invoice", "Invoice date", "Customer PO", "Sales order", "Approved quote",
               "Goods/services", "Terms", "Tax treatment", "Exemption certificate")
STAFF_TIME_IDS = ("Week Ending", "Invoice", "Customer", "Assignment", "Worker")
PROFILES: dict[tuple[str, str], dict[str, Profile]] = {
    ("manufacturing", "COPY"): {
        "SHIP": Profile(("Ship/delivery/acceptance date", "Destination", "Terms", "Customer acknowledgment",
                         "Invoice link", "Support reference"), ("Quantity",)),
    },
    ("manufacturing", "AGGREGATE"): {
        "LOTS": Profile(("SKU", "Lot / layer key", "Category", "Location", "UOM", "Cost method", "Owner",
                         "Condition", "Date"), ("Total",)),
    },
    ("manufacturing", "ARITHMETIC"): {
        "INV": Profile(MFG_INV_IDS, ("Discounts", "Freight", "Taxes")),
        "DETAIL": Profile(("Source Line ID", "Invoice", "Invoice Date", "Customer", "Goods / Services", "UOM"),
                          ("Gross", "Rebate")),
    },
    ("staffing_services", "COPY"): {"TIME": Profile(STAFF_TIME_IDS, ("Bill Rate",))},
    ("staffing_services", "AGGREGATE"): {"TIME": Profile(STAFF_TIME_IDS, ("Billable Hours",))},
    ("staffing_services", "ARITHMETIC"): {
        "INV": Profile(("Customer", "Invoice", "Invoice date", "Goods/services", "Terms"), ()),
        "DETAIL": Profile(("Staffing invoice-line ID", "Staffing invoice number", "Staffing service and posting dates",
                           "Staffing service description", "Executed agreement"),
                          ("Staffing gross and net amount",)),
    },
}
# the label of the masked target cell in the invoice register / rollforward
TARGET_LABEL = {
    ("manufacturing", "COPY"): "Quantity", ("manufacturing", "ARITHMETIC"): "Total",
    ("manufacturing", "AGGREGATE"): "Gross inventory",
    ("staffing_services", "COPY"): "Bill rate", ("staffing_services", "AGGREGATE"): "Hours",
    ("staffing_services", "ARITHMETIC"): "Total",
}
TARGET_TABLE = {("manufacturing", "AGGREGATE"): "ROLL"}  # every other target is in the invoice register
OPERAND_TABLE = {
    ("manufacturing", "COPY"): "SHIP", ("manufacturing", "AGGREGATE"): "LOTS",
    ("staffing_services", "COPY"): "TIME", ("staffing_services", "AGGREGATE"): "TIME",
}
# number of distractors drawn from each table
DISTRACTORS = {
    "ARITHMETIC": {"INV": 3, "DETAIL": 3},
}

TEMPLATES = {
    ("manufacturing", "COPY"): (
        'In the register "{register}" ({period}), the Quantity on invoice {invoice} is not shown. The invoice is '
        "to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, report the "
        "quantity on this invoice, as a number in the unit of measure used in the records."),
    ("manufacturing", "ARITHMETIC"): (
        'In the register "{register}" ({period}), the invoice Total for invoice {invoice} is not shown. The invoice '
        "is to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, compute the "
        "invoice Total in US dollars as gross amount minus discounts plus freight minus rebates plus tax."),
    ("manufacturing", "AGGREGATE"): (
        'In the register "{register}" ({period}), the Gross inventory for SKU {sku} is not shown. Using only the '
        "records provided, compute the gross inventory cost in US dollars for this SKU as the sum of the total "
        "cost of all of its inventory lots."),
    ("staffing_services", "COPY"): (
        'In the register "{register}" ({period}), the Bill rate on invoice {invoice} is not shown. The invoice is '
        "to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, report the "
        "bill rate applied to this invoice, in US dollars per hour."),
    ("staffing_services", "AGGREGATE"): (
        'In the register "{register}" ({period}), the Hours on invoice {invoice} are not shown. The invoice is '
        "to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, compute the "
        "total hours billed on this invoice as the sum of the billable hours of all approved time records for it."),
    ("staffing_services", "ARITHMETIC"): (
        'In the register "{register}" ({period}), the invoice Total for invoice {invoice} is not shown. The invoice '
        "is to {customer}, dated {invoice_date}, for: {description}. Using only the records provided, compute the "
        "invoice Total in US dollars as gross amount minus discounts plus freight minus rebates plus tax."),
}

REASONS = ("NO_OPERAND_RECORD", "OPERAND_VALUE_MISMATCH", "OPERAND_COUNT_MISMATCH", "TARGET_ROW_UNREADABLE")


class Unmapped(Exception):
    def __init__(self, reason: str, detail: str = "") -> None:
        assert reason in REASONS
        super().__init__(f"{reason}: {detail}")
        self.reason, self.detail = reason, detail


# ----------------------------------------------------------------------------- helpers
def stable_hash(*parts: Any) -> int:
    text = "|".join(str(part) for part in (SEED, *parts))
    return int(hashlib.sha256(text.encode("utf-8")).hexdigest(), 16)


def places(value: Decimal) -> int:
    exponent = value.as_tuple().exponent
    return -exponent if isinstance(exponent, int) and exponent < 0 else 0


def displays(displayed: Any, world: str) -> tuple[bool, bool]:
    """Numeric rule: ``(shows_world_value, via_rounded_display)`` for one delivered cell value."""
    shown = to_decimal(displayed)
    expected = Decimal(world)
    if shown is None:
        return False, False
    if shown == expected:
        return True, False
    digits = places(shown)
    if digits < places(expected) and shown == expected.quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP):
        return True, True
    return False, False


def shown_labels(table: Table, profile: Profile) -> list[str]:
    wanted = set(profile.ids) | set(profile.operands)
    return [label for label in table.labels if label in wanted]


def render_record(table: Table, row: Row, profile: Profile, record_id: str) -> dict[str, Any]:
    fields = []
    for label in shown_labels(table, profile):
        kind, text = render_value(row.cells[label].value)
        fields.append({"label": label, "value": text, "kind": kind})
    return {"record_id": record_id, "document": table.stem, "sheet": table.sheet, "fields": fields}


def id_tokens(table: Table, row: Row, profile: Profile) -> set[str]:
    text = " ".join(
        render_value(row.cells[label].value)[1]
        for label in profile.ids if label != table.key_label and label in row.cells
    )
    return set(TOKEN.findall(text.lower()))


def jaccard(left: set[str], right: set[str]) -> float:
    return len(left & right) / len(left | right) if left | right else 0.0


# ----------------------------------------------------------------------------- binder context
class BinderContext:
    """Delivered tables and (private-side) world indexes for one binder."""

    def __init__(self, repo_root: Path, industry: str, seed: int, binder_root: Path | None = None) -> None:
        self.industry, self.seed = industry, seed
        self.binder = (binder_root or repo_root / "spike_out" / "dev") / f"{industry}_{seed}"
        private = repo_root / "private" / f"{industry}_{seed}" / "sampled_world" / "sampled_world.json"
        world = json.loads(private.read_text(encoding="utf-8"))
        self.tables = {
            name: read_table(self.binder, spec.document, spec.sheet, spec.required, spec.key_label, spec.key_regex)
            for name, spec in SPECS[industry].items()
        }
        self.invoices = {str(r["invoice_number"]): r for r in world.get("customer_invoice") or []}
        self.lines: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for line in world.get("customer_invoice_line") or []:
            self.lines[str(line["customer_invoice_id"])].append(line)
        self.items = {str(i["sku"]): i for i in world.get("inventory_item") or []}
        self._token_cache: dict[tuple[str, int], set[str]] = {}

    def tokens(self, name: str, row: Row, profile: Profile) -> set[str]:
        key = (name, row.number)
        if key not in self._token_cache:
            self._token_cache[key] = id_tokens(self.tables[name], row, profile)
        return self._token_cache[key]


# ----------------------------------------------------------------------------- plans per family
@dataclass
class Plan:
    key: str
    target_table: str
    target_row: Row
    true_rows: list[tuple[str, Row]]  # (table name, row) that become pack records
    operand_checks: list[dict[str, Any]]
    tag: str | None
    slots: dict[str, str]


def _operand_values(candidate: dict[str, Any]) -> dict[str, str]:
    return {operand["field"]: operand["value"] for operand in candidate["operands"]}


def _target_row(ctx: BinderContext, candidate: dict[str, Any]) -> tuple[str, Row, str]:
    industry, family = candidate["industry"], candidate["family"]
    table_name = TARGET_TABLE.get((industry, family), "INV")
    table = ctx.tables[table_name]
    row_number = coordinate_from_string(candidate["target_cell"])[1]
    row = table.by_number.get(row_number)
    label = TARGET_LABEL[(industry, family)]
    if row is None or label not in row.cells or row.cells[label].coordinate != candidate["target_cell"]:
        raise Unmapped("TARGET_ROW_UNREADABLE", candidate["target_cell"])
    key = str(row.cells[table.key_label].value)
    shown, _ = displays(row.cells[label].value, candidate["gold_value"])
    if not shown:
        raise Unmapped("TARGET_ROW_UNREADABLE", "target cell does not show the gold value")
    return table_name, row, key


def _identity_checks(ctx: BinderContext, candidate: dict[str, Any], key: str) -> None:
    """Private-side sanity: the displayed key belongs to the world record Part B used."""
    if candidate["family"] == "AGGREGATE" and candidate["industry"] == "manufacturing":
        record = ctx.items.get(key)
        assert record is not None and str(record["inventory_item_id"]) == candidate["gold_record_id"], "SKU mismatch"
    else:
        invoice = ctx.invoices.get(key)
        assert invoice is not None, "displayed invoice not in world"
        if candidate["family"] == "AGGREGATE":
            assert any(str(l["customer_invoice_line_id"]) == candidate["gold_record_id"]
                       for l in ctx.lines[str(invoice["customer_invoice_id"])]), "invoice line mismatch"
        else:
            assert any(str(l["customer_invoice_line_id"]) == candidate["gold_record_id"]
                       for l in ctx.lines[str(invoice["customer_invoice_id"])]), "invoice line mismatch"


def make_plan(ctx: BinderContext, candidate: dict[str, Any]) -> tuple[Plan, Counter[str]]:
    industry, family = candidate["industry"], candidate["family"]
    table_name, target_row, key = _target_row(ctx, candidate)
    _identity_checks(ctx, candidate, key)
    notes: Counter[str] = Counter()
    checks: list[dict[str, Any]] = []
    gold = candidate["gold_value"]
    operands = _operand_values(candidate)
    target_table = ctx.tables[table_name]

    def check(label: str, cell: Any, world: str, where: str) -> None:
        ok, rounded = displays(cell.value, world)
        checks.append({"where": where, "label": label, "cell": cell.coordinate, "ok": ok, "rounded": rounded,
                       "formula": cell.is_formula})
        if rounded:
            notes["displayed_rounded"] += 1
        if not ok:
            raise Unmapped("OPERAND_VALUE_MISMATCH", f"{where}.{label}")

    slots = {"register": target_table.stem, "period": target_table.period}
    if (industry, family) == ("manufacturing", "AGGREGATE"):
        slots["sku"] = key
    else:
        for slot, label in (("invoice", "Invoice"), ("customer", "Customer"), ("invoice_date", "Invoice date"),
                            ("description", "Goods/services")):
            slots[slot] = render_value(target_row.cells[label].value)[1]

    true_rows: list[tuple[str, Row]] = []
    tag: str | None = None
    if (industry, family) == ("manufacturing", "COPY"):
        rows = ctx.tables["SHIP"].by_key.get(key)
        if not rows:
            raise Unmapped("NO_OPERAND_RECORD", "SHIP")
        check("Quantity", rows[0].cells["Quantity"], gold, "SHIP")
        true_rows = [("SHIP", rows[0])]
        notes["same_key_rows"] = len(rows)
    elif family == "COPY":  # staffing
        rows = ctx.tables["TIME"].by_key.get(key)
        if not rows:
            raise Unmapped("NO_OPERAND_RECORD", "TIME")
        check("Bill Rate", rows[0].cells["Bill Rate"], gold, "TIME")
        true_rows = [("TIME", rows[0])]
        notes["same_key_rows"] = len(rows)
    elif (industry, family) == ("manufacturing", "AGGREGATE"):
        rows = ctx.tables["LOTS"].by_key.get(key)
        if not rows:
            raise Unmapped("NO_OPERAND_RECORD", "LOTS")
        world_values = sorted(Decimal(op["value"]) for op in candidate["operands"])
        if len(rows) != len(world_values):
            raise Unmapped("OPERAND_COUNT_MISMATCH", f"{len(rows)} displayed vs {len(world_values)} world")
        shown = sorted(to_decimal(r.cells["Total"].value) or Decimal("NaN") for r in rows)
        if shown != world_values:
            raise Unmapped("OPERAND_VALUE_MISMATCH", "LOTS.Total multiset")
        for row in rows:
            checks.append({"where": "LOTS", "label": "Total", "cell": row.cells["Total"].coordinate, "ok": True,
                           "rounded": False, "formula": row.cells["Total"].is_formula})
        true_rows = [("LOTS", r) for r in rows]
    elif family == "AGGREGATE":  # staffing
        rows = ctx.tables["TIME"].by_key.get(key)
        if not rows:
            raise Unmapped("NO_OPERAND_RECORD", "TIME")
        world_values = sorted(Decimal(op["value"]) for op in candidate["operands"])
        if len(rows) != len(world_values):
            raise Unmapped("OPERAND_COUNT_MISMATCH", f"{len(rows)} displayed vs {len(world_values)} world")
        shown = sorted(to_decimal(r.cells["Billable Hours"].value) or Decimal("NaN") for r in rows)
        if shown != world_values:
            raise Unmapped("OPERAND_VALUE_MISMATCH", "TIME.Billable Hours multiset")
        for row in rows:
            checks.append({"where": "TIME", "label": "Billable Hours", "cell": row.cells["Billable Hours"].coordinate,
                           "ok": True, "rounded": False, "formula": row.cells["Billable Hours"].is_formula})
        true_rows = [("TIME", r) for r in rows]
    elif (industry, family) == ("manufacturing", "ARITHMETIC"):
        for label, field in (("Discounts", "discount_amount"), ("Freight", "freight_amount"), ("Taxes", "tax_amount")):
            check(label, target_row.cells[label], operands[field], "INV")
        rows = ctx.tables["DETAIL"].by_key.get(key)
        if not rows:
            raise Unmapped("NO_OPERAND_RECORD", "DETAIL")
        check("Gross", rows[0].cells["Gross"], operands["gross_amount"], "DETAIL")
        check("Rebate", rows[0].cells["Rebate"], operands["rebate_amount"], "DETAIL")
        true_rows = [("INV", target_row), ("DETAIL", rows[0])]
    else:  # staffing ARITHMETIC
        rows = ctx.tables["DETAIL"].by_key.get(key)
        if not rows:
            raise Unmapped("NO_OPERAND_RECORD", "DETAIL")
        check("Staffing gross and net amount", rows[0].cells["Staffing gross and net amount"],
              operands["gross_amount"], "DETAIL")
        true_rows = [("INV", target_row), ("DETAIL", rows[0])]
    if family == "ARITHMETIC":
        non_gross = [Decimal(operands[f]) for f in ("discount_amount", "freight_amount", "rebate_amount", "tax_amount")]
        if all(value == 0 for value in non_gross):
            tag = "ARITHMETIC_DEGENERATE"
    return Plan(key, table_name, target_row, true_rows, checks, tag, slots), notes


# ----------------------------------------------------------------------------- distractors
def pick_distractors(ctx: BinderContext, candidate: dict[str, Any], plan: Plan, pack_id: str) -> list[tuple[str, Row, float]]:
    industry, family = candidate["industry"], candidate["family"]
    profiles = PROFILES[(industry, family)]
    allocation = DISTRACTORS.get(family)
    if allocation is None:
        table_name = OPERAND_TABLE[(industry, family)]
        allocation = {table_name: K - len(plan.true_rows)}
    chosen: list[tuple[str, Row, float]] = []
    for table_name, count in allocation.items():
        table, profile = ctx.tables[table_name], profiles[table_name]
        reference: set[str] = set()
        for name, row in plan.true_rows:
            if name == table_name:
                reference |= ctx.tokens(table_name, row, profile)
        scored = []
        for row in table.rows:
            key = str(row.cells[table.key_label].value)
            if key == plan.key:
                continue  # CR-02: distractors never share the target's key
            if any(row.cells[label].value is None or not isinstance(row.cells[label].value, (int, float))
                   for label in profile.operands):
                continue  # keep all operand cells numeric so blank cells do not mark distractors
            scored.append((-jaccard(reference, ctx.tokens(table_name, row, profile)),
                           stable_hash(pack_id, table_name, row.number), row))
        scored.sort(key=lambda item: (item[0], item[1]))
        if len(scored) < count:
            raise AssertionError(f"not enough distractor rows in {table_name}: {len(scored)} < {count}")
        chosen.extend((table_name, row, -score) for score, _, row in scored[:count])
    return chosen


# ----------------------------------------------------------------------------- one pack
def pack_id_for(candidate: dict[str, Any]) -> str:
    text = f"P-GEN-1|{PACK_VERSION}|{candidate['industry']}|{candidate['seed']}|{candidate['family']}|{candidate['target_cell']}"
    return "PK-" + hashlib.sha256(text.encode("utf-8")).hexdigest()[:8]


def build_one(ctx: BinderContext, candidate: dict[str, Any]) -> dict[str, Any]:
    """Return a dict with ``status`` BUILT (payload, gold) or UNMAPPED (reason)."""
    pid = pack_id_for(candidate)
    industry, family = candidate["industry"], candidate["family"]
    base = {"pack_id": pid, "industry": industry, "seed": candidate["seed"], "family": family,
            "target_cell": candidate["target_cell"], "target_path": candidate["target_path"]}
    try:
        plan, notes = make_plan(ctx, candidate)
    except Unmapped as problem:
        located: dict[str, Any] = {}
        try:  # where the target sits and its key, for the shortcut scan of unmapped cells
            table_name, row, key = _target_row(ctx, candidate)
            located = {"key": key, "target": {"document": ctx.tables[table_name].document,
                                              "sheet": ctx.tables[table_name].sheet, "row": row.number}}
        except Unmapped:
            pass
        return {**base, "status": "UNMAPPED", "reason": problem.reason, "detail": problem.detail,
                "gold_value": candidate["gold_value"], **located}
    profiles = PROFILES[(industry, family)]
    members = [(name, row, "true", None) for name, row in plan.true_rows]
    members += [(name, row, "distractor", score) for name, row, score in pick_distractors(ctx, candidate, plan, pid)]
    assert len(members) == K
    members.sort(key=lambda item: stable_hash(pid, "order", item[0], item[1].number))
    records, gold_records = [], []
    formula_operand = formula_total = 0
    for index, (name, row, role, score) in enumerate(members, 1):
        table, profile = ctx.tables[name], profiles[name]
        record_id = f"r{index}"
        records.append(render_record(table, row, profile, record_id))
        labels = shown_labels(table, profile)
        formula_total += sum(row.cells[label].is_formula for label in labels)
        formula_operand += sum(row.cells[label].is_formula for label in profile.operands)
        gold_records.append({
            "record_id": record_id, "role": role, "table": name, "document": table.document, "sheet": table.sheet,
            "row": row.number, "key": str(row.cells[table.key_label].value), "shown_labels": labels,
            "operand_labels": list(profile.operands),
            "masked_labels": [label for label in table.labels if label not in labels],
            "similarity": None if score is None else round(score, 4),
        })
    payload = {
        "pack_id": pid,
        "task_text": TEMPLATES[(industry, family)].format(**plan.slots),
        "records": records,
    }
    target_table = ctx.tables[plan.target_table]
    gold = {
        **base, "status": "BUILT", "tag": plan.tag, "key": plan.key, "gold_value": candidate["gold_value"],
        "target": {"document": target_table.document, "sheet": target_table.sheet, "row": plan.target_row.number,
                   "label": TARGET_LABEL[(industry, family)], "part_b_field": candidate["target_field"]},
        "world": {"table": candidate["gold_table"], "record_id": candidate["gold_record_id"],
                  "field": candidate["gold_field"], "operands": candidate["operands"],
                  "expression": candidate["expression"]},
        "true_record_ids": [r["record_id"] for r in gold_records if r["role"] == "true"],
        "records": gold_records, "operand_checks": plan.operand_checks,
        "same_key_rows": notes.get("same_key_rows"),
        "displayed_rounded": notes.get("displayed_rounded", 0),
        "formula_cells_shown": formula_total, "formula_operand_cells_shown": formula_operand,
    }
    return {**base, "status": "BUILT", "payload": payload, "gold": gold}
