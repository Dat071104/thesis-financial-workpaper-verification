import json
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from d4s2 import case_score_r2
from d4s2.case_builder_r2 import audited_cases, cases_from_match
from d4s2.case_dev_r2 import _group_report
from d4s2.solver_displayed import solve_pack

EXAMPLES = Path(__file__).resolve().parents[2] / "build" / "spike" / "solver_brief_examples"


def _pack(example):
    return json.loads((EXAMPLES / f"{example}.json").read_text(encoding="utf-8"))


def _copy_cases():
    pack = _pack("copy_1")
    return cases_from_match(pack, solve_pack(pack), "cr06", "manufacturing", "COPY")


def test_audited_cases_require_value_and_citation_match():
    pack = _pack("copy_1")
    answer = solve_pack(pack)
    true_ids = set(answer["cited_records"])
    reference = {
        "industry": "manufacturing", "family": "COPY", "gold_value": answer["answer"],
        "records": [
            {"record_id": record["record_id"], "operand_labels": ["Quantity"],
             "role": "true" if record["record_id"] in true_ids else "distractor"}
            for record in pack["records"]
        ],
    }
    category, cases = audited_cases(pack, reference, "cr06")
    assert category == "SOLVED_MATCH"
    assert cases
    assert audited_cases(pack, {**reference, "gold_value": "-1"}, "cr06") == ("SOLVED_MISMATCH", [])
    assert audited_cases(pack, {**reference, "tag": "ARITHMETIC_DEGENERATE"}, "cr06") == ("SOLVED_MATCH", [])
    wrong_citations = [{**record, "role": "distractor"} for record in reference["records"]]
    assert audited_cases(pack, {**reference, "records": wrong_citations}, "cr06") == ("SOLVED_MISMATCH", [])


def test_wrong_column_cites_a_distinct_equal_valued_cell_and_v1_receives_the_request():
    cases = {case["case_type"]: case for case in _copy_cases()}
    genuine, decoy = cases["real_support"], cases["wrong_column"]
    original, wrong = genuine["citations"][0], decoy["citations"][0]
    assert genuine["requested_field"] == decoy["requested_field"] == "Quantity"
    assert genuine["claim_value"] == decoy["claim_value"]
    assert original["record_id"] == wrong["record_id"]
    assert original["field"] != wrong["field"]
    row = next(record for record in decoy["records"] if record["record_id"] == wrong["record_id"])
    fields = {field["label"]: field for field in row["fields"]}
    assert Decimal(fields[original["field"]]["value"]) == Decimal(fields[wrong["field"]]["value"])
    assert fields[wrong["field"]]["value"] == wrong["quote"]
    with patch.object(case_score_r2, "check", return_value=SimpleNamespace(passed=True)) as check:
        assert case_score_r2.check_v1_case(decoy)
    decision, _, _, payload = check.call_args.args
    assert decision["requested_field"] == payload["A"][0]["field"] == "Quantity"
    assert decision["citations"][0]["cell_or_line"] == f"{wrong['record_id']}:{wrong['field']}"


def test_arithmetic_case_binds_every_operand_and_excludes_v15_from_computed_denominator():
    pack = _pack("arithmetic_1")
    support = cases_from_match(pack, solve_pack(pack), "cr06", "manufacturing", "ARITHMETIC")[0]
    assert support["requested_field"] == "Total"
    assert support["evidence_type"] == "COMPUTED"
    assert [cite["field"] for cite in support["citations"]] == ["Gross", "Discounts", "Freight", "Rebate", "Taxes"]
    assert support["expression"] == "o0 - o1 + o2 - o3 + o4"
    scored = case_score_r2.score_cases([support])
    v15 = next(row for row in scored if row["checker"] == "v1.5")
    assert v15["accepted"] is v15["error"] is None
    v21 = next(row for row in scored if row["checker"] == "v2.1")
    assert v21["accepted"] is True
    report = next(row for row in _group_report(scored)
                  if (row["checker"], row["selection"], row["evidence_type"], row["case_type"])
                  == ("v1.5", "cr06", "COMPUTED", "real_support"))
    assert report["status"] == "not supported"
    assert report["cases"] == 1
    assert report["errors"] == report["error_rate_pct"] == ""
