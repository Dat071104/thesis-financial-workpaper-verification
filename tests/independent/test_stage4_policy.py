"""Stage 4 decision-table checks from the partner guide."""

import pytest

from d4.patch.policy import decide, workbook_label


@pytest.mark.parametrize(
    ("choice", "verdict", "level", "expected"),
    [
        ("B", "B_SUPPORTED", "STRONG", "REPAIR"),
        ("A", "A_SUPPORTED", "STRONG", "ACCEPT"),
        ("B", "B_SUPPORTED", "WEAK", "UNRESOLVED"),
        ("B", "CANNOT_DETERMINE", "STRONG", "UNRESOLVED"),
        ("B", "BOTH_UNSUPPORTED", "STRONG", "UNRESOLVED"),
    ],
)
def test_block_decision_table(choice, verdict, level, expected):
    decision = {"forced_choice": choice, "verdict": verdict}
    assert decide(decision, fresh_label="B", evidence_after=level) == expected


def test_ambiguous_alignment_cannot_repair():
    decision = {"forced_choice": "B", "verdict": "B_SUPPORTED"}
    assert decide(decision, fresh_label="B", evidence_after="STRONG", ambiguous=True) == "UNRESOLVED"


@pytest.mark.parametrize(
    ("decisions", "expected"),
    [
        (["ACCEPT"], "ACCEPT_SCOPED"),
        (["ACCEPT", "REPAIR"], "REPAIR"),
        (["REPAIR", "UNRESOLVED"], "ESCALATE"),
        (["ACCEPT", "UNRESOLVED"], "ESCALATE"),
    ],
)
def test_workbook_decision_table(decisions, expected):
    assert workbook_label(decisions) == expected
