"""Score Part D claims through the frozen checker entry points."""

from __future__ import annotations

from d4.align.core import Block, Change
from d4.evidence.checker import check
from d4.extract.index import EvidenceIndex, Record
from d4s2.checker_part_d import check_v2, check_v15
from d4s2.checker_v21 import check_v21
from d4s2.solver_displayed import parse_task


def check_v1_case(case: dict) -> bool:
    """Project the same requested field and cited evidence into the frozen v1 API."""
    task = parse_task(case["task_text"])
    if task is None:
        raise ValueError("The v1 projection needs a recognised Part D task")
    indexed = {}
    for row in case["records"]:
        row_context = " ".join(f"{field['label']} {field['value']}" for field in row["fields"])
        title = " ".join(part for part in (task["period"], row.get("title_key")) if part)
        for field in row["fields"]:
            label = field["label"]
            entry = Record(
                file=f"{row['document']}.xlsx", page_or_sheet=row["sheet"],
                cell_or_line=f"{row['record_id']}:{label}", value=field["value"],
                row_context=row_context, column_header=label, title_block=title,
            )
            indexed[(row["record_id"], label)] = entry
    citations = []
    for cite in case["citations"]:
        entry = indexed.get((cite["record_id"], cite["field"]))
        if entry is None:
            return False
        citations.append({
            "file": entry.file, "page_or_sheet": entry.page_or_sheet, "cell_or_line": entry.cell_or_line,
            "quote": cite["quote"], "value": cite["quote"],
        })
    decision = {
        "forced_choice": "A", "verdict": "A_SUPPORTED", "evidence_level": "STRONG",
        "self_confidence": "HIGH", "evidence_type": case["evidence_type"], "citations": citations,
        "requested_field": case["requested_field"],
    }
    if case["evidence_type"] == "COMPUTED":
        decision.update(operands=citations, expression=case["expression"])
    value = case["claim_value"]
    block = Block(
        id=case["case_id"],
        changes=[Change("S", "A1", "A1", None, value, None, None, "General", "r")],
        labels=(case["key"],), periods=(case["period"],),
    )
    payload = {"A": [{"value": value, "field": case["requested_field"]}], "B": []}
    return check(decision, block, EvidenceIndex(indexed.values()), payload).passed


CHECKERS = {"v1": check_v1_case, "v1.5": check_v15, "v2": check_v2, "v2.1": check_v21}
SCORING_FIELDS = (
    "case_id", "task_text", "records", "key", "period", "requested_field", "expected_field",
    "evidence_type", "claim_value", "citations", "expression", "family", "account_label",
)


def score_cases(cases: list[dict]) -> list[dict]:
    rows = []
    for original in cases:
        case = {key: original[key] for key in SCORING_FIELDS if key in original}
        for checker, assess in CHECKERS.items():
            supported = checker != "v1.5" or case["evidence_type"] != "COMPUTED"
            accepted = assess(case) if supported else None
            rows.append({
                **{key: original[key] for key in ("case_id", "selection", "industry", "family", "evidence_type", "case_type", "truth")},
                "checker": checker, "accepted": accepted, "error": accepted != original["truth"] if supported else None,
            })
    return rows
