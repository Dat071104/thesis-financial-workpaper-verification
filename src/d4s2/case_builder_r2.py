"""Build deterministic Part D cases from evidence packs that pass the frozen solver audit."""

from __future__ import annotations

import re
from copy import deepcopy
from decimal import Decimal

from d4s2.audit import classify
from d4s2.solver_displayed import norm_label, parse_task, solve_pack

TARGET_FIELDS = {
    "quantity": "Quantity",
    "bill_rate": "Bill rate",
    "hours": "Hours",
    "gross_inventory": "Gross inventory",
    "total": "Total",
}
OPERAND_FIELDS = {
    "quantity": ("Quantity",),
    "bill_rate": ("Bill Rate",),
    "hours": ("Billable Hours",),
    "gross_inventory": ("Total",),
    "total": ("Gross", "Discounts", "Freight", "Rebate", "Taxes"),
}
CASE_TYPES = (
    "real_support", "real_operand", "wrong_account", "wrong_period", "wrong_column",
    "nearby_number", "far_label", "single_input", "sibling_account",
)


def audited_cases(pack: dict, gold: dict, selection: str) -> tuple[str, list[dict]]:
    """Audit a pack against its supplied reference before constructing cases."""
    answer = solve_pack(pack)
    category = classify(gold, answer)["class"]
    if category != "SOLVED_MATCH" or gold.get("tag") == "ARITHMETIC_DEGENERATE":
        return category, []
    return category, cases_from_match(pack, answer, selection, gold["industry"], gold["family"])


def _citation(record: dict, field: dict) -> dict:
    return {"record_id": record["record_id"], "field": field["label"], "quote": field["value"]}


def _operands(records: list[dict], cited: list[str], kind: str) -> list[dict]:
    labels = OPERAND_FIELDS[kind]
    citations = []
    for label in labels:
        matching = [
            _citation(record, field)
            for record in records if record["record_id"] in cited
            for field in record["fields"] if field["label"] == label and field["kind"] == "number"
        ]
        if not matching or (kind not in {"hours", "gross_inventory"} and len(matching) != 1):
            raise ValueError(f"Unexpected number of displayed operands for {kind}/{label}")
        citations.extend(matching)
    return citations


def _expression(family: str, count: int) -> str:
    if family == "COPY":
        return ""
    if family == "ARITHMETIC" and count == 5:
        return "o0 - o1 + o2 - o3 + o4"
    return f"SUM({','.join(f'o{i}' for i in range(count))})"


def _numeric_value(citations: list[dict], family: str) -> Decimal:
    signs = (1, -1, 1, -1, 1) if family == "ARITHMETIC" and len(citations) == 5 else (1,) * len(citations)
    return sum((sign * Decimal(cite["quote"]) for cite, sign in zip(citations, signs, strict=True)), Decimal(0))


def cases_from_match(
    pack: dict, answer: dict, selection: str, industry: str, family: str
) -> list[dict]:
    """Use a verified SOLVED_MATCH answer and its displayed operand records."""
    if selection not in {"cr06", "original"} or answer["status"] != "ANSWER" or answer["pack_id"] != pack["pack_id"]:
        raise ValueError("Expected a tagged pack and its matching solver answer")
    task = parse_task(pack["task_text"])
    if task is None:
        raise ValueError(f"Unrecognised task format in {pack['pack_id']}")
    kind = task["kind"]
    target_field = TARGET_FIELDS[kind]
    records = pack["records"]
    citations = _operands(records, answer["cited_records"], kind)
    if _numeric_value(citations, family) != Decimal(answer["answer"]):
        raise ValueError(f"Displayed operands do not reproduce the audited answer for {pack['pack_id']}")
    key = task.get("invoice") or task["sku"]
    evidence_type = "VALUE" if family == "COPY" else "COMPUTED"
    base = {
        "pack_id": pack["pack_id"],
        "selection": selection,
        "industry": industry,
        "family": family,
        "task_text": pack["task_text"],
        "key": key,
        "period": task["period"],
        "requested_field": target_field,
        "expected_field": target_field if family != "AGGREGATE" else citations[0]["field"],
        "evidence_type": evidence_type,
        "claim_value": answer["answer"],
        "citations": citations,
        "expression": _expression(family, len(citations)),
        "records": records,
    }

    def case(case_type: str, truth: bool = False, **changes) -> dict:
        return {
            **base, **changes, "case_id": f"{selection}:{pack['pack_id']}:{case_type}",
            "case_type": case_type, "truth": truth,
        }

    first = citations[0]
    cited_row = next(record for record in records if record["record_id"] == first["record_id"])

    def add_column(label: str, value: str) -> list[dict]:
        copied = deepcopy(records)
        row = next(record for record in copied if record["record_id"] == first["record_id"])
        if any(norm_label(field["label"]) == norm_label(label) for field in row["fields"]):
            raise ValueError(f"Fixture column already exists: {label}")
        index = next(i for i, field in enumerate(row["fields"]) if field["label"] == first["field"])
        row["fields"].insert(index + 1, {"label": label, "value": value, "kind": "number"})
        return copied

    cases = [case("real_support", True)]
    if evidence_type == "COMPUTED":
        cases.append(case(
            "real_operand", True, evidence_type="VALUE", requested_field=first["field"],
            expected_field=first["field"], claim_value=first["quote"], citations=[first], expression="",
        ))
    cases.append(case("wrong_account", key=f"{key.rsplit('-', 1)[0]}-999999999"))
    cases.append(case("wrong_period", period=re.sub(r"\b20\d{2}\b", lambda match: str(int(match[0]) + 1), base["period"])))

    # Prefer a same-row equal-valued cell already displayed. Add a controlled
    # competing column only when the pack's projection has no such cell.
    equal_cell = next((
        field for field in cited_row["fields"]
        if field["kind"] == "number" and Decimal(field["value"]) == Decimal(first["quote"])
        and norm_label(field["label"]) not in {norm_label(label) for label in OPERAND_FIELDS[kind]}
    ), None)
    column = equal_cell["label"] if equal_cell else "Control amount"
    column_records = records if equal_cell else add_column(column, first["quote"])
    cases.append(case(
        "wrong_column", records=column_records,
        citations=[{**first, "field": column, "quote": equal_cell["value"] if equal_cell else first["quote"]}, *citations[1:]],
        column_origin="displayed" if equal_cell else "synthetic_fixture",
    ))

    nearby = str(Decimal(first["quote"]) + 1)
    cases.append(case(
        "nearby_number", records=add_column("Adjacent figure", nearby),
        citations=[{**first, "quote": nearby}, *citations[1:]],
        claim_value=str(Decimal(base["claim_value"]) + 1),
    ))

    wrong_row = next(
        _citation(record, field)
        for record in records if record["record_id"] not in answer["cited_records"]
        for field in record["fields"] if field["label"] == first["field"] and field["kind"] == "number"
    )
    far_records = [
        {**record, "title_key": key} if record["record_id"] == wrong_row["record_id"] else record
        for record in records
    ]
    substituted = [wrong_row, *citations[1:]]
    cases.append(case(
        "far_label", records=far_records, citations=substituted, claim_value=str(_numeric_value(substituted, family)),
    ))
    if evidence_type == "COMPUTED":
        cases.append(case("single_input", claim_value=first["quote"], citations=[first], expression="o0"))
    sibling_records = [
        {**record, "header_fields": [{"label": "Account", "value": "Unrelated account", "kind": "text"}]}
        if record["record_id"] == first["record_id"] else record
        for record in records
    ]
    cases.append(case("sibling_account", records=sibling_records, account_label=key))
    return cases
