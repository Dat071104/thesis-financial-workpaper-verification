"""Q2 v2.1 contracts on public example packs; no private answers are read."""

import json
from copy import deepcopy
from decimal import Decimal
from pathlib import Path

import pytest

from d4s2.checker_part_d import check_v2
from d4s2.checker_v21 import check_v21
from d4s2.solver_displayed import parse_task

EXAMPLES = Path(__file__).resolve().parents[2] / "build/spike/solver_brief_examples"


def _pack(name: str) -> dict:
    return json.loads((EXAMPLES / name).read_text(encoding="utf-8"))


def _matching(record: dict, invoice: str) -> bool:
    return any(field["label"] in ("Invoice", "Invoice link") and field["value"] == invoice
               for field in record["fields"])


@pytest.fixture
def arithmetic_case():
    pack = _pack("arithmetic_1.json")
    task = parse_task(pack["task_text"])
    assert task and task["kind"] == "total"
    citations = []
    values = {}
    for role, label in (("gross", "Gross"), ("discount", "Discounts"), ("freight", "Freight"),
                        ("rebate", "Rebate"), ("tax", "Taxes")):
        matches = [(record, field) for record in pack["records"] if _matching(record, task["invoice"])
                   for field in record["fields"] if field["label"] == label]
        assert len(matches) == 1
        record, field = matches[0]
        citations.append({"record_id": record["record_id"], "field": label, "quote": field["value"]})
        values[role] = Decimal(field["value"])
    claim = values["gross"] - values["discount"] + values["freight"] - values["rebate"] + values["tax"]
    return {
        "case_id": "public-arithmetic-1", "pack_id": pack["pack_id"], "family": "ARITHMETIC",
        "industry": "manufacturing", "task_text": pack["task_text"], "records": pack["records"],
        "key": task["invoice"], "period": task["period"], "expected_field": "Total",
        "evidence_type": "COMPUTED", "claim_value": str(claim), "citations": citations,
        "expression": "o0-o1+o2-o3+o4",
    }


@pytest.fixture
def copy_case():
    pack = _pack("copy_1.json")
    task = parse_task(pack["task_text"])
    assert task and task["kind"] == "quantity"
    matches = [(record, field) for record in pack["records"] if _matching(record, task["invoice"])
               for field in record["fields"] if field["label"] == "Quantity"]
    assert len(matches) == 1
    record, field = matches[0]
    return {
        "case_id": "public-copy-1", "pack_id": pack["pack_id"], "family": "COPY",
        "industry": "manufacturing", "task_text": pack["task_text"], "records": pack["records"],
        "key": task["invoice"], "period": task["period"], "expected_field": "Quantity",
        "evidence_type": "VALUE", "claim_value": field["value"],
        "citations": [{"record_id": record["record_id"], "field": "Quantity", "quote": field["value"]}],
        "expression": "",
    }


def test_v21_accepts_exact_arithmetic_and_existing_copy(arithmetic_case, copy_case):
    assert not check_v2(arithmetic_case)  # frozen v2 has no ARITHMETIC support
    assert check_v21(arithmetic_case)
    assert check_v2(copy_case)
    assert check_v21(copy_case)


def test_arithmetic_formula_follows_operand_roles_not_citation_order(arithmetic_case):
    case = deepcopy(arithmetic_case)
    case["citations"][0], case["citations"][1] = case["citations"][1], case["citations"][0]
    case["expression"] = "o1-o0+o2-o3+o4"
    assert check_v21(case)


@pytest.mark.parametrize("name,family,kind,key_label,operand", [
    ("aggregate_1.json", "AGGREGATE", "gross_inventory", "SKU", "Total"),
    ("aggregate_3.json", "AGGREGATE", "hours", "Invoice", "Billable Hours"),
])
def test_v21_keeps_frozen_v2_aggregate_support(name, family, kind, key_label, operand):
    pack = _pack(name)
    task = parse_task(pack["task_text"])
    assert task and task["kind"] == kind
    key = task.get("invoice") or task["sku"]
    matches = [(record, field) for record in pack["records"]
               if any(f["label"] == key_label and f["value"] == key for f in record["fields"])
               for field in record["fields"] if field["label"] == operand]
    assert 2 <= len(matches) <= 6
    citations = [{"record_id": record["record_id"], "field": operand, "quote": field["value"]}
                 for record, field in matches]
    case = {"case_id": name, "family": family, "task_text": pack["task_text"],
            "records": pack["records"], "key": key, "period": task["period"],
            "expected_field": operand, "evidence_type": "COMPUTED",
            "claim_value": str(sum(Decimal(field["value"]) for _, field in matches)),
            "citations": citations,
            "expression": "SUM(" + ",".join(f"o{i}" for i in range(len(citations))) + ")"}
    assert check_v2(case)
    assert check_v21(case)


@pytest.mark.parametrize("change", [
    "missing_zero_operand", "wrong_claim", "wrong_quote", "wrong_expression",
    "repeated_operand", "constant_substitution", "wrong_period", "wrong_key",
    "wrong_target_field", "not_computed",
])
def test_arithmetic_rejects_incomplete_or_wrong_evidence(arithmetic_case, change):
    case = deepcopy(arithmetic_case)
    if change == "missing_zero_operand":
        case["citations"].pop(1)  # Discounts is displayed as zero in this public example.
        case["expression"] = "o0+o1-o2+o3"
    elif change == "wrong_claim":
        case["claim_value"] = str(Decimal(case["claim_value"]) + 1)
    elif change == "wrong_quote":
        case["citations"][0]["quote"] = "999"
    elif change == "wrong_expression":
        case["expression"] = "o0+o1+o2-o3+o4"
    elif change == "repeated_operand":
        case["expression"] = "o0-o1+o2-o3+o4+o0-o0"
    elif change == "constant_substitution":
        case["expression"] = "o0-o1+o2-o3+o4+0"
    elif change == "wrong_period":
        case["period"] = "For the year ended December 31, 2024"
    elif change == "wrong_key":
        case["key"] = "INV-OTHER"
    elif change == "wrong_target_field":
        case["expected_field"] = "Freight"
    elif change == "not_computed":
        case["evidence_type"] = "VALUE"
    assert not check_v21(case)


def test_sibling_customer_on_same_row_is_rejected(copy_case):
    case = deepcopy(copy_case)
    cited = next(record for record in case["records"]
                 if record["record_id"] == case["citations"][0]["record_id"])
    cited["fields"].append({"label": "Customer", "value": "Another account", "kind": "text"})
    assert check_v2(case)  # frozen v2 does not see this conflict
    assert not check_v21(case)


def test_sibling_customer_or_invoice_in_header_is_rejected(copy_case):
    for label, value in (("Customer", "Another account"), ("Invoice", "INV-OTHER")):
        case = deepcopy(copy_case)
        cited = next(record for record in case["records"]
                     if record["record_id"] == case["citations"][0]["record_id"])
        cited["header_fields"] = [{"label": label, "value": value, "kind": "text"}]
        assert check_v2(case)
        assert not check_v21(case)


def test_explicit_account_header_must_match_target(copy_case):
    case = deepcopy(copy_case)
    case["account_label"] = "Receivables"
    cited = next(record for record in case["records"]
                 if record["record_id"] == case["citations"][0]["record_id"])
    cited["header_fields"] = [{"label": "Account", "value": "Receivables", "kind": "text"}]
    assert check_v21(case)
    no_target_account = deepcopy(case)
    del no_target_account["account_label"]
    assert not check_v21(no_target_account)
    cited["header_fields"][0]["value"] = "Payables"
    assert not check_v21(case)


def test_arithmetic_rejects_conflicting_sibling(arithmetic_case):
    case = deepcopy(arithmetic_case)
    cited = next(record for record in case["records"]
                 if record["record_id"] == case["citations"][0]["record_id"])
    cited["header_fields"] = [{"label": "Customer", "value": "Another account", "kind": "text"}]
    assert not check_v21(case)
