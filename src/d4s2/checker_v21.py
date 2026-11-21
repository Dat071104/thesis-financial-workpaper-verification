"""Part D checker v2.1: frozen v2 plus exact ARITHMETIC and sibling identity checks.

The input is the same displayed-pack case used by v2. No world or gold file is
read. A cited row (or structured header_fields, if present) cannot carry a
conflicting invoice, SKU, customer, or explicit account label.
"""

from __future__ import annotations

import ast
import re
from collections import Counter
from decimal import Context, Decimal, Inexact, Rounded, localcontext

from d4s2.checker_part_d import (
    _number,
    _period_matches,
    _record_key,
    _resolve,
    check_v2,
)
from d4s2.solver_displayed import norm_id, norm_label, norm_text, parse_task

ROLE = {
    norm_label("Gross"): "gross",
    norm_label("Gross amount"): "gross",
    norm_label("Staffing gross and net amount"): "gross",
    norm_label("Discounts"): "discount",
    norm_label("Freight"): "freight",
    norm_label("Rebate"): "rebate",
    norm_label("Taxes"): "tax",
}
SIGNS = {"gross": 1, "discount": -1, "freight": 1, "rebate": -1, "tax": 1}
INVOICE_LABELS = {norm_label(x) for x in ("Invoice", "Invoice link", "Staffing invoice number")}
CUSTOMER_LABELS = {norm_label(x) for x in ("Customer", "Customer name", "Client")}
ACCOUNT_LABELS = {norm_label(x) for x in ("Account", "Account name", "Account label")}


def _task_key(task: dict) -> str:
    return task.get("invoice") or task["sku"]


def _fields_with_header(record: dict) -> list[dict] | None:
    row = record.get("fields")
    header = record.get("header_fields", [])
    if not isinstance(row, list) or not isinstance(header, list):
        return None
    fields = row + header
    return fields if all(isinstance(field, dict) for field in fields) else None


def _sibling_conflict(record: dict, case: dict, task: dict) -> bool:
    """Fail closed if a row or structured header identifies another account/item."""
    fields = _fields_with_header(record)
    if fields is None:
        return True
    expected_key = _task_key(task)
    expected_customer = task.get("customer")
    expected_account = case.get("account_label")
    for field in fields:
        label = norm_label(str(field.get("label", "")))
        value = str(field.get("value") or "").strip()
        if not value:
            continue
        if ((label in INVOICE_LABELS and "invoice" in task) or
                (label == norm_label("SKU") and "sku" in task)):
            if norm_id(value) != norm_id(expected_key):
                return True
        elif label in CUSTOMER_LABELS and expected_customer:
            if norm_text(value) != norm_text(expected_customer):
                return True
        elif label in ACCOUNT_LABELS and (not expected_account or norm_text(value) != norm_text(expected_account)):
            return True
    return False


def _compatible(record: dict, case: dict, task: dict) -> bool:
    key = _record_key(record, task)
    return (key is not None and norm_id(key) == norm_id(_task_key(task))
            and _period_matches(record, task["period"])
            and not _sibling_conflict(record, case, task))


def _terms(node: ast.AST, sign: int = 1) -> list[tuple[int, int]] | None:
    """A computation may only add/subtract each cited operand with its fixed sign."""
    if isinstance(node, ast.Expression):
        return _terms(node.body, sign)
    if isinstance(node, ast.Name) and re.fullmatch(r"o\d+", node.id):
        return [(int(node.id[1:]), sign)]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        return _terms(node.operand, sign * (-1 if isinstance(node.op, ast.USub) else 1))
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
        left = _terms(node.left, sign)
        right = _terms(node.right, sign * (-1 if isinstance(node.op, ast.Sub) else 1))
        return left + right if left is not None and right is not None else None
    return None


def _arithmetic(case: dict, task: dict) -> bool:
    if (case.get("family") != "ARITHMETIC" or case.get("evidence_type") != "COMPUTED"
            or norm_label(case.get("expected_field", "")) != norm_label("Total")):
        return False
    citations = case.get("citations")
    records = case.get("records")
    if not isinstance(citations, list) or not isinstance(records, list) or len(citations) < 5:
        return False
    record_ids = [record["record_id"] for record in records]
    if len(record_ids) != len(set(record_ids)):
        return False

    # All displayed numeric components for this invoice must be cited. This
    # rejects a missing zero operand as well as a missing nonzero operand.
    expected: dict[tuple[str, str], str] = {}
    for record in records:
        key = _record_key(record, task)
        if key is None or norm_id(key) != norm_id(_task_key(task)):
            continue
        if not _compatible(record, case, task):
            return False
        labels = [norm_label(str(field["label"])) for field in record["fields"]]
        if len(labels) != len(set(labels)):
            return False
        for field in record["fields"]:
            role = ROLE.get(norm_label(str(field["label"])))
            if role is None:
                continue
            if field.get("kind") != "number" or _number(field.get("value")) is None:
                return False
            expected[(record["record_id"], norm_label(field["label"]))] = role
    if set(expected.values()) != set(SIGNS):
        return False

    values: list[Decimal] = []
    roles: list[str] = []
    positions: list[tuple[str, str]] = []
    for citation in citations:
        found = _resolve(case, citation, task)
        if found is None:
            return False
        record, field = found
        if not _compatible(record, case, task):
            return False
        position = (record["record_id"], norm_label(field["label"]))
        role = expected.get(position)
        value = _number(field["value"])
        if role is None or value is None:
            return False
        positions.append(position)
        roles.append(role)
        values.append(value)
    if len(set(positions)) != len(positions) or set(positions) != set(expected):
        return False

    # Discount, freight and tax are invoice-level charges. Gross and rebate
    # may be shown on more than one distinct revenue line.
    counts = Counter(roles)
    if any(counts[role] != 1 for role in ("discount", "freight", "tax")):
        return False
    for role in ("gross", "rebate"):
        if counts[role] > 1:
            lines = []
            for citation, cited_role in zip(citations, roles, strict=True):
                if cited_role == role:
                    record = next(record for record in records if record["record_id"] == citation["record_id"])
                    line_ids = [str(f["value"]) for f in record["fields"]
                                if norm_label(str(f["label"])) == norm_label("Source Line ID")]
                    if len(line_ids) != 1:
                        return False
                    lines.append(norm_id(line_ids[0]))
            if len(set(lines)) != len(lines):
                return False

    expression = case.get("expression")
    if not isinstance(expression, str) or len(expression) > 2000:
        return False
    try:
        terms = _terms(ast.parse(expression, mode="eval"))
    except SyntaxError:
        return False
    required = Counter((index, SIGNS[role]) for index, role in enumerate(roles))
    if terms is None or Counter(terms) != required or len(terms) != len(citations):
        return False
    try:
        with localcontext(Context(prec=120, traps=[Inexact, Rounded])):
            computed = sum((value * SIGNS[role] for value, role in zip(values, roles, strict=True)), Decimal(0))
    except ArithmeticError:
        return False
    claimed = _number(case.get("claim_value"))
    return claimed is not None and computed == claimed


def check_v21(case: dict) -> bool:
    """Check a displayed claim without reading private answers or changing v1/v1.5/v2."""
    try:
        task = parse_task(case["task_text"])
        if task is None or norm_id(case["key"]) != norm_id(_task_key(task)):
            return False
        if norm_text(case["period"]) != norm_text(task["period"]):
            return False
        if task["kind"] == "total":
            return _arithmetic(case, task)
        if not check_v2(case):
            return False
        records = {record["record_id"]: record for record in case["records"]}
        if len(records) != len(case["records"]):
            return False
        return all(_compatible(records[citation["record_id"]], case, task)
                   for citation in case["citations"])
    except (KeyError, TypeError, ValueError, AttributeError):
        return False
