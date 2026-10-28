"""Stage 3 evidence cases use only hand-authored source records and claims."""

import pytest

from d4.align.core import Block, Change
from d4.evidence.checker import check, safe_expression, validate_decision
from d4.extract.index import EvidenceIndex, Record


def _claim(value=20, label="Acme", period="2026", source_value=None):
    if source_value is None:
        source_value = f"{label} {period} {value}"
    record = Record(
        "pai_source.xlsx",
        "Evidence",
        "B2",
        source_value,
        row_context=source_value,
        column_header="Balance",
        title_block=f"FY {period}",
    )
    block = Block(
        "pai-block",
        [Change("Data", "B2", "B2", 10, value, None, None, "0.00", label)],
        labels=(label,),
        periods=(period,),
    )
    citation = {
        "file": "pai_source.xlsx",
        "page_or_sheet": "Evidence",
        "cell_or_line": "B2",
        "quote": source_value,
    }
    decision = {
        "forced_choice": "B",
        "verdict": "B_SUPPORTED",
        "evidence_level": "STRONG",
        "self_confidence": "HIGH",
        "evidence_type": "VALUE",
        "citations": [citation],
        "operands": [],
        "expression": "",
    }
    return decision, block, EvidenceIndex([record]), {"A": [{"value": 10}], "B": [{"value": value}]}


@pytest.mark.parametrize("case", range(10))
def test_valid_value_citations_keep_strong_evidence(case):
    decision, block, index, payload = _claim(
        value=20 + case, label=f"Vendor {case}", period=f"20{20 + case}"
    )
    result = check(decision, block, index, payload)
    assert result.passed
    assert (result.before, result.after) == ("STRONG", "STRONG")


@pytest.mark.parametrize(
    "defect",
    [
        "wrong_file",
        "wrong_sheet",
        "wrong_cell",
        "wrong_quote",
        "wrong_value",
        "wrong_label",
        "wrong_period",
        "no_citations",
        "wrong_row_scope",
        "forged_number",
    ],
)
def test_bad_value_citations_never_remain_strong(defect):
    decision, block, index, payload = _claim()
    citation = decision["citations"][0]
    if defect == "wrong_file":
        citation["file"] = "other.xlsx"
    elif defect == "wrong_sheet":
        citation["page_or_sheet"] = "Other"
    elif defect == "wrong_cell":
        citation["cell_or_line"] = "B99"
    elif defect == "wrong_quote":
        citation["quote"] = "not present in the source"
    elif defect == "wrong_value":
        payload["B"][0]["value"] = 999
    elif defect == "wrong_label":
        block.labels = ("Different Vendor",)
    elif defect == "wrong_period":
        block.periods = ("2039",)
    elif defect == "no_citations":
        decision["citations"] = []
    elif defect == "wrong_row_scope":
        index = EvidenceIndex([Record("pai_source.xlsx", "Evidence", "B2", "20", row_context="20")])
        citation["quote"] = "20"
    elif defect == "forged_number":
        citation["quote"] = "Acme 2026 21"

    try:
        result = check(decision, block, index, payload)
    except ValueError:
        return  # Rejected at the schema boundary.
    assert not result.passed
    assert result.after != "STRONG"


def test_valid_derived_sum_can_pass_without_result_in_source():
    decision, block, _, payload = _claim(value=5)
    records = [
        Record("pai_source.xlsx", "Evidence", "B2", "Acme 2026 2", row_context="Acme 2026 2"),
        Record("pai_source.xlsx", "Evidence", "B3", "Acme 2026 3", row_context="Acme 2026 3"),
    ]
    citations = [
        {"file": "pai_source.xlsx", "page_or_sheet": "Evidence", "cell_or_line": "B2", "quote": "Acme 2026 2"},
        {"file": "pai_source.xlsx", "page_or_sheet": "Evidence", "cell_or_line": "B3", "quote": "Acme 2026 3"},
    ]
    decision.update(
        evidence_type="COMPUTED",
        citations=citations,
        operands=[dict(citations[0], value=2), dict(citations[1], value=3)],
        expression="o0 + o1",
    )
    result = check(decision, block, EvidenceIndex(records), payload)
    assert result.passed
    assert result.after == "STRONG"


def _computed_claim(values, expression, result_value):
    decision, block, _, payload = _claim(value=result_value)
    records = []
    operands = []
    for offset, value in enumerate(values, 2):
        quote = f"Acme 2026 {value}"
        address = f"B{offset}"
        records.append(Record("pai_source.xlsx", "Evidence", address, quote, row_context=quote))
        operands.append(
            {
                "file": "pai_source.xlsx",
                "page_or_sheet": "Evidence",
                "cell_or_line": address,
                "quote": quote,
                "value": value,
            }
        )
    decision.update(
        evidence_type="COMPUTED",
        citations=[{key: operand[key] for key in ("file", "page_or_sheet", "cell_or_line", "quote")} for operand in operands],
        operands=operands,
        expression=expression,
    )
    return decision, block, EvidenceIndex(records), payload


@pytest.mark.parametrize(
    ("values", "expression", "expected"),
    [
        ((2, 3), "o0 + o1", 5),
        ((7, 2), "o0 - o1", 5),
        ((2, 3), "o0 * o1", 6),
        ((10, 2), "o0 / o1", 5),
        ((1, 2, 3), "SUM(o0, o1, o2)", 6),
        ((-5,), "ABS(o0)", 5),
        ((5.246, 2), "ROUND(o0, o1)", 5.25),
        ((-5,), "-o0", 5),
        ((4, 3, 2), "o0 + o1 - o2", 5),
        ((2, 3), "o0 × o1", 6),
    ],
)
def test_valid_computed_citations_support_derived_results(values, expression, expected):
    decision, block, index, payload = _computed_claim(values, expression, expected)
    result = check(decision, block, index, payload)
    assert result.passed
    assert result.after == "STRONG"


@pytest.mark.parametrize(
    "defect",
    [
        "wrong_operand_file",
        "wrong_operand_sheet",
        "wrong_operand_cell",
        "wrong_operand_quote",
        "wrong_operand_value",
        "wrong_result",
        "forbidden_operator",
        "divide_by_zero",
        "missing_operand",
        "wrong_context_label",
    ],
)
def test_bad_computed_citations_are_rejected_or_downgraded(defect):
    decision, block, index, payload = _computed_claim((2, 3), "o0 + o1", 5)
    operand = decision["operands"][0]
    if defect == "wrong_operand_file":
        operand["file"] = "other.xlsx"
    elif defect == "wrong_operand_sheet":
        operand["page_or_sheet"] = "Other"
    elif defect == "wrong_operand_cell":
        operand["cell_or_line"] = "Z99"
    elif defect == "wrong_operand_quote":
        operand["quote"] = "not in source"
    elif defect == "wrong_operand_value":
        operand["value"] = 999
    elif defect == "wrong_result":
        payload["B"][0]["value"] = 99
    elif defect == "forbidden_operator":
        decision["expression"] = "o0 ** o1"
    elif defect == "divide_by_zero":
        decision, block, index, payload = _computed_claim((2, 0), "o0 / o1", 5)
    elif defect == "missing_operand":
        decision["operands"] = []
    elif defect == "wrong_context_label":
        block.labels = ("Different Vendor",)

    try:
        result = check(decision, block, index, payload)
    except ValueError:
        return
    assert not result.passed
    assert result.after != "STRONG"


@pytest.mark.parametrize("case", range(10))
def test_valid_text_citations_require_independent_agreement(case):
    decision, block, index, payload = _claim(
        value=30 + case, label=f"Text Vendor {case}", period="2026"
    )
    decision["evidence_type"] = "TEXT"
    result = check(decision, block, index, payload, text_support=lambda quote, a, b: "B")
    assert result.passed
    assert result.text_choice == "B"
    assert result.after == "STRONG"


@pytest.mark.parametrize(
    "defect",
    [
        "opposite_choice",
        "undecided",
        "session_error",
        "session_missing",
        "wrong_file",
        "wrong_sheet",
        "wrong_cell",
        "wrong_quote",
        "wrong_label",
        "wrong_period",
    ],
)
def test_bad_text_citations_or_disagreement_never_stay_strong(defect):
    decision, block, index, payload = _claim()
    decision["evidence_type"] = "TEXT"
    text_support = lambda quote, a, b: "B"
    if defect == "opposite_choice":
        text_support = lambda quote, a, b: "A"
    elif defect == "undecided":
        text_support = lambda quote, a, b: "undecided"
    elif defect == "session_error":
        def text_support(quote, a, b):
            raise RuntimeError("synthetic transport failure")
    elif defect == "session_missing":
        text_support = None
    elif defect == "wrong_file":
        decision["citations"][0]["file"] = "other.xlsx"
    elif defect == "wrong_sheet":
        decision["citations"][0]["page_or_sheet"] = "Other"
    elif defect == "wrong_cell":
        decision["citations"][0]["cell_or_line"] = "Z99"
    elif defect == "wrong_quote":
        decision["citations"][0]["quote"] = "not in source"
    elif defect == "wrong_label":
        block.labels = ("Different Vendor",)
    elif defect == "wrong_period":
        block.periods = ("2039",)

    result = check(decision, block, index, payload, text_support=text_support)
    assert not result.passed
    assert result.after != "STRONG"


@pytest.mark.parametrize("expression", ["o0 ** o1", "__import__('os')", "o0[0]", "o0 // o1"])
def test_forbidden_computed_expressions_are_rejected(expression):
    with pytest.raises((ValueError, KeyError, TypeError)):
        safe_expression(expression, [2, 3])


@pytest.mark.parametrize("missing", ["forced_choice", "citations", "evidence_type"])
def test_schema_rejects_missing_required_fields(missing):
    decision, _, _, _ = _claim()
    decision.pop(missing)
    with pytest.raises(ValueError):
        validate_decision(decision)
