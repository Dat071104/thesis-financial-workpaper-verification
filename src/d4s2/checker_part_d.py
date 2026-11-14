"""Part D field-bound evidence checkers and the unchanged v1 comparison adapter.

The assay uses displayed eight-record packs. Its address syntax is a stable
pack record ID plus a displayed column label; it is not an Excel coordinate.
No private world or answer key is passed to any checker.
"""

from __future__ import annotations

import ast
from collections import Counter
from decimal import Decimal, InvalidOperation
import re

from d4.align.core import Block, Change
from d4.evidence.checker import check as check_v1, safe_expression
from d4.extract.index import EvidenceIndex, Record
from d4s2.scope import as_date, fiscal_window
from d4s2.solver_displayed import norm_id, norm_label, parse_task


def _fields(record: dict) -> dict[str, dict]:
    return {norm_label(field["label"]): field for field in record["fields"]}


def _number(value: object) -> Decimal | None:
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    return result if result.is_finite() else None


def _record_key(record: dict, task: dict) -> str | None:
    fields = _fields(record)
    labels = ("sku",) if task["kind"] == "gross_inventory" else (
        "invoice", "invoice link", "staffing invoice number", "staffing invoice line id"
    )
    for label in labels:
        found = fields.get(norm_label(label))
        if found and found["value"]:
            return str(found["value"])
    return None


def _period_matches(record: dict, period: str) -> bool:
    window = fiscal_window(period)
    if window is None:
        return False
    fields = _fields(record)
    for label in ("invoice date", "date", "week ending", "ship/delivery/acceptance date"):
        found = fields.get(norm_label(label))
        if found and found["value"]:
            try:
                return window[0] <= as_date(found["value"]) <= window[1]
            except (ValueError, TypeError):
                return False
    return False


def _resolve(case: dict, citation: dict, task: dict) -> tuple[dict, dict] | None:
    matches = [r for r in case["records"] if r["record_id"] == citation["record_id"]]
    if len(matches) != 1:
        return None
    record = matches[0]
    field = _fields(record).get(norm_label(citation["field"]))
    if field is None or field["kind"] != "number" or field["value"] != citation["quote"]:
        return None
    if _record_key(record, task) is None:
        return None
    return record, field


def _bound(case: dict, citation: dict, task: dict) -> Decimal | None:
    found = _resolve(case, citation, task)
    if found is None:
        return None
    record, field = found
    key = case["key"]
    if norm_id(_record_key(record, task)) != norm_id(key):
        return None
    if not _period_matches(record, case["period"]):
        return None
    if norm_label(field["label"]) != norm_label(case["expected_field"]):
        return None
    return _number(field["value"])


def check_v15(case: dict) -> bool:
    """Deterministic account/key, period and cited-column match for VALUE."""
    task = parse_task(case["task_text"])
    if task is None or case["evidence_type"] != "VALUE" or len(case["citations"]) != 1:
        return False
    value = _bound(case, case["citations"][0], task)
    return value is not None and value == _number(case["claim_value"])


def check_v2(case: dict) -> bool:
    """v1.5 plus a complete, exact aggregate from bound operands."""
    task = parse_task(case["task_text"])
    if task is None:
        return False
    if case["evidence_type"] == "VALUE":
        return check_v15(case)
    if case["evidence_type"] != "COMPUTED" or task["kind"] not in ("hours", "gross_inventory"):
        return False
    citations = case["citations"]
    if len(citations) < 2 or len(citations) > 6:
        return False
    identifiers = [(c["record_id"], norm_label(c["field"])) for c in citations]
    if len(set(identifiers)) != len(identifiers):
        return False
    values = [_bound(case, citation, task) for citation in citations]
    if any(value is None for value in values):
        return False
    # The task asks for all displayed lots or approved time records. A subset
    # is not sufficient even if its sum happens to equal the claimed number.
    expected = set()
    key = case["key"]
    for record in case["records"]:
        if (_record_key(record, task) is None or
                norm_id(_record_key(record, task)) != norm_id(key) or
                not _period_matches(record, case["period"])):
            continue
        if task["kind"] == "hours":
            status = _fields(record).get(norm_label("Approval status"))
            if status and norm_label(status["value"]) != "approved":
                continue
        field = _fields(record).get(norm_label(case["expected_field"]))
        if field and field["kind"] == "number":
            expected.add((record["record_id"], norm_label(field["label"])))
    if set(identifiers) != expected:
        return False
    expression = case.get("expression", "")
    try:
        parsed = ast.parse(expression, mode="eval")
    except SyntaxError:
        return False
    used = Counter(node.id for node in ast.walk(parsed)
                   if isinstance(node, ast.Name) and re.fullmatch(r"o\d+", node.id))
    if used != Counter({f"o{i}": 1 for i in range(len(values))}):
        return False  # every bound input is used exactly once
    if not re.search(r"[+*/-]|\bSUM\s*\(", expression):
        return False  # a bare operand is not a computation
    try:
        computed = safe_expression(expression, values)
    except (ValueError, SyntaxError, IndexError, ArithmeticError):
        return False
    claimed = _number(case["claim_value"])
    return claimed is not None and computed == claimed and sum(values, Decimal(0)) == claimed


def check_v1_adapter(case: dict) -> bool:
    """Present the same pack citation to frozen Study 1 v1 without editing it."""
    task = parse_task(case["task_text"])
    if task is None:
        return False
    index_records = []
    for record in case["records"]:
        context = " ".join(f"{f['label']} {f['value']}" for f in record["fields"])
        for field in record["fields"]:
            index_records.append(Record(
                file=record["document"] + ".xlsx", page_or_sheet=record["sheet"],
                cell_or_line=record["record_id"] + ":" + field["label"],
                value=str(field["value"]), row_context=context,
                column_header=field["label"],
                title_block=task["period"] +
                (" " + case["title_key"] if case.get("title_key") else ""),
            ))
    records_by_id = {record["record_id"]: record for record in case["records"]}
    citations = []
    for citation in case["citations"]:
        record = records_by_id.get(citation["record_id"])
        if record is None:
            return False
        citations.append({
            "file": record["document"] + ".xlsx", "page_or_sheet": record["sheet"],
            "cell_or_line": record["record_id"] + ":" + citation["field"],
            "quote": citation["quote"], "value": citation["quote"],
        })
    decision = {
        "forced_choice": "A", "verdict": "A_SUPPORTED", "evidence_level": "STRONG",
        "self_confidence": "HIGH", "evidence_type": case["evidence_type"],
        "citations": citations,
    }
    if case["evidence_type"] == "COMPUTED":
        decision["operands"] = citations
        decision["expression"] = case["expression"]
    block = Block(
        id=case["case_id"],
        changes=[Change("S", "A1", "A1", None, case["claim_value"], None, None, "General", "r")],
        labels=(case["key"],), periods=(case["period"],),
    )
    try:
        return check_v1(decision, block, EvidenceIndex(index_records),
                        {"A": [{"value": case["claim_value"]}], "B": []}).passed
    except (ValueError, SyntaxError, IndexError, ArithmeticError, KeyError, TypeError):
        return False
