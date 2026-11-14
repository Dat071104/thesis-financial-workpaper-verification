"""Part D checker contracts on displayed-pack DEV cases."""

from copy import deepcopy
from pathlib import Path

import pytest

from d4s2.checker_cases import load_dev_cases
from d4s2.checker_part_d import check_v1_adapter, check_v15, check_v2


@pytest.fixture(scope="module")
def cases():
    return load_dev_cases(Path(__file__).resolve().parents[2])


def test_dev_suite_has_required_types_and_both_industries(cases):
    assert len(cases) >= 200
    assert {c["industry"] for c in cases} == {"manufacturing", "staffing_services"}
    assert {c["case_type"] for c in cases} == {
        "real_support", "real_operand", "wrong_account", "wrong_period",
        "wrong_column", "nearby_number", "far_label", "single_input",
    }
    assert len({c["case_id"] for c in cases}) == len(cases)


def test_value_binding_rejects_each_decoy_and_accepts_real_copy(cases):
    copy = [c for c in cases if c["family"] == "COPY"]
    assert copy
    for case in copy:
        assert check_v15(case) is case["truth"]
        assert check_v2(case) is case["truth"]


def test_aggregate_binds_all_inputs_and_recomputes(cases):
    case = next(c for c in cases if c["case_type"] == "real_support"
                and c["family"] == "AGGREGATE" and len(c["citations"]) >= 2)
    assert check_v1_adapter(case)
    assert not check_v15(case)
    assert check_v2(case)

    missing = deepcopy(case)
    missing["citations"] = missing["citations"][:-1]
    missing["expression"] = "SUM(" + ",".join(f"o{i}" for i in range(len(missing["citations"]))) + ")"
    assert not check_v2(missing)

    repeated = deepcopy(case)
    repeated["citations"][1] = repeated["citations"][0]
    assert not check_v2(repeated)

    bare = deepcopy(case)
    bare["citations"] = bare["citations"][:1]
    bare["claim_value"] = bare["citations"][0]["quote"]
    bare["expression"] = "o0"
    assert not check_v2(bare)


def test_aggregate_expression_uses_every_bound_operand_once(cases):
    case = next(c for c in cases if c["case_type"] == "real_support"
                and c["family"] == "AGGREGATE" and len(c["citations"]) >= 2)
    omitted = deepcopy(case)
    omitted["expression"] = "o0 + o0"
    assert not check_v2(omitted)
    constant = deepcopy(case)
    constant["expression"] = f"o0 + {case['claim_value']} - o0"
    assert not check_v2(constant)
