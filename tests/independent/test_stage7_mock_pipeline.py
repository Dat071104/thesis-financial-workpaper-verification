"""Stage 7 fail-closed checks with fake workbooks and no network client."""

import hashlib
import json
import shutil

import pytest
from openpyxl import Workbook

from d4.arms.eir import run_eir
from d4.extract.index import EvidenceIndex, Record
from d4.llm.mock import MockLLM
from d4.workbook.io import read


def _sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _book(path, value):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Data"
    sheet["A1"] = "Account"
    sheet["B1"] = "Balance"
    sheet["A2"] = "Acme"
    sheet["B2"] = value
    workbook.save(path)


class CopyRecalculator:
    def recalc(self, source, destination):
        shutil.copyfile(source, destination)
        return read(destination)


class FailingRecalculator:
    def recalc(self, source, destination):
        raise RuntimeError("synthetic recalculation failure")


class CannedLLM(MockLLM):
    def __init__(self, answer):
        super().__init__(mode="abstain")
        self.answer = answer

    def adjudicate(self, blocks_text, task_context):
        if isinstance(self.answer, list):
            return [dict(row, block_id=blocks_text[position]["block_id"]) for position, row in enumerate(self.answer)]
        return self.answer


@pytest.mark.parametrize(
    ("answer", "expected_reason"),
    [
        ("{this is not JSON", "INFRA"),
        ([{"forced_choice": "B", "verdict": "B_SUPPORTED", "evidence_level": "STRONG", "self_confidence": "HIGH", "evidence_type": "VALUE", "citations": []}], "INFRA"),
        ([{"forced_choice": "B", "verdict": "B_SUPPORTED", "evidence_level": "STRONG", "self_confidence": "HIGH", "evidence_type": "VALUE", "citations": [{"file": "wrong.xlsx", "page_or_sheet": "Data", "cell_or_line": "B2", "quote": "Acme 20"}]}], "QUOTE_OR_ADDRESS_NOT_FOUND"),
        ([{"verdict": "B_SUPPORTED", "evidence_level": "STRONG", "self_confidence": "HIGH", "evidence_type": "VALUE", "citations": [{"file": "source.xlsx", "page_or_sheet": "Evidence", "cell_or_line": "B2", "quote": "Acme 20"}]}], "INFRA"),
    ],
    ids=["bad-json", "missing-citation", "wrong-file", "missing-forced-choice"],
)
def test_malformed_mock_answer_never_silently_changes_w0(tmp_path, answer, expected_reason):
    template = tmp_path / "template.xlsx"
    w0 = tmp_path / "W0.xlsx"
    fresh = tmp_path / "fresh.xlsx"
    _book(template, 10)
    _book(w0, 10)
    _book(fresh, 20)
    original_hash = _sha256(w0)
    index = EvidenceIndex([Record("source.xlsx", "Evidence", "B2", "Acme 20", row_context="Acme 20")])

    result = run_eir(
        "manufacturing_v1_01_pai_synthetic", template, w0, fresh, index, CannedLLM(answer),
        CopyRecalculator(), tmp_path / "out"
    )

    assert _sha256(w0) == original_hash
    assert result["label"] in ("ESCALATE", "INFRA_FAIL")
    assert _sha256(tmp_path / "out" / "workbook.xlsx") == original_hash
    log = json.loads((tmp_path / "out" / "decisions.json").read_text(encoding="utf-8"))
    assert all(item["decision"] != "REPAIR" for item in log["decisions"])
    if expected_reason == "INFRA":
        assert log["decisions"][0].get("reason") == "INFRA"
    else:
        assert expected_reason in log["decisions"][0]["evidence_check"]["reasons"]


def test_abstaining_mock_preserves_w0_and_writes_decision_log(tmp_path):
    template = tmp_path / "template.xlsx"
    w0 = tmp_path / "W0.xlsx"
    fresh = tmp_path / "fresh.xlsx"
    _book(template, 10)
    _book(w0, 10)
    _book(fresh, 20)
    original_hash = _sha256(w0)

    result = run_eir(
        "manufacturing_v1_01_pai_synthetic", template, w0, fresh, EvidenceIndex(),
        MockLLM(mode="abstain"), CopyRecalculator(), tmp_path / "out"
    )

    assert _sha256(w0) == original_hash
    assert result["label"] == "ESCALATE"
    assert _sha256(tmp_path / "out" / "workbook.xlsx") == original_hash
    log = json.loads((tmp_path / "out" / "decisions.json").read_text(encoding="utf-8"))
    assert log["decisions"]
    assert all(item["decision"] == "UNRESOLVED" for item in log["decisions"])
    assert {"locations", "before", "after", "citations", "decision"} <= set(log["decisions"][0])


def test_mock_pipeline_caps_blocks_and_flags_unadmitted_work(tmp_path):
    template = tmp_path / "template.xlsx"
    w0 = tmp_path / "W0.xlsx"
    fresh = tmp_path / "fresh.xlsx"
    for path, increment in ((template, 0), (w0, 0), (fresh, 1)):
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Data"
        sheet["A1"] = "Account"
        sheet["B1"] = "Balance"
        for row in range(2, 63):
            sheet.cell(row, 1, f"Account {row}")
            sheet.cell(row, 2, row + increment)
        workbook.save(path)
    original_hash = _sha256(w0)

    result = run_eir(
        "manufacturing_v1_01_pai_synthetic", template, w0, fresh,
        EvidenceIndex(), MockLLM(mode="abstain"), CopyRecalculator(), tmp_path / "out"
    )

    log = json.loads((tmp_path / "out" / "decisions.json").read_text(encoding="utf-8"))
    assert result["label"] == "ESCALATE"
    assert len(log["blocks"]) > 60
    assert any(item.get("reason") == "BUDGET_LIMIT" for item in log["decisions"])
    assert _sha256(w0) == original_hash
    assert _sha256(tmp_path / "out" / "workbook.xlsx") == original_hash


def test_recalculation_failure_returns_original_with_infra_status(tmp_path):
    template = tmp_path / "template.xlsx"
    w0 = tmp_path / "W0.xlsx"
    fresh = tmp_path / "fresh.xlsx"
    for path, value in ((template, 10), (w0, 10), (fresh, 20)):
        _book(path, value)
    original_hash = _sha256(w0)

    result = run_eir(
        "manufacturing_v1_01_pai_synthetic", template, w0, fresh,
        EvidenceIndex(), MockLLM(mode="abstain"), FailingRecalculator(), tmp_path / "out"
    )

    assert result["status"] == "INFRA_FAIL"
    assert _sha256(w0) == original_hash
    assert _sha256(tmp_path / "out" / "workbook.xlsx") == original_hash
