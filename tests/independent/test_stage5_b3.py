"""Stage 5 B3 checks on a generated arithmetic workbook and recorded LO."""

from pathlib import Path

import pytest
from openpyxl import Workbook, load_workbook

from d4.baselines.numeric import inject, numeric_rules, run_b3
from d4.workbook.io import Recalculator


RECORDED_LO = Path("build/tooling/lo747/LibreOffice/program/soffice.com")


def _recalculator(tmp_path):
    if not RECORDED_LO.is_file():
        pytest.skip("Recorded LibreOffice 7.4.7.2 runtime unavailable")
    return Recalculator(executable=RECORDED_LO, cache_dir=tmp_path / "lo-cache")


def _arithmetic_workbook(path):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Data"
    sheet["A1"] = "Item"
    sheet["B1"] = "Amount"
    sheet["C1"] = "Cross-foot"
    sheet["D1"] = "Left"
    sheet["E1"] = "Right"
    sheet["A2"] = "A"
    sheet["B2"] = 2
    sheet["C2"] = "=SUM(D2:E2)"
    sheet["D2"] = 4
    sheet["E2"] = 6
    sheet["A3"] = "B"
    sheet["B3"] = 3
    sheet["A4"] = "Total"
    sheet["B4"] = "=SUM(B2:B3)"
    sheet["D4"] = "=B2*B3"
    workbook.save(path)


def test_injected_arithmetic_faults_are_all_restored(tmp_path):
    recalc = _recalculator(tmp_path)
    template = tmp_path / "template.xlsx"
    w0 = tmp_path / "W0.xlsx"
    injected = tmp_path / "injected.xlsx"
    repaired = tmp_path / "repaired.xlsx"
    _arithmetic_workbook(template)
    recalc.recalc(template, w0)
    assert numeric_rules(template)

    injection_log = inject(template, w0, injected, recalc, seed=20261009)
    assert {entry["kind"] for entry in injection_log} >= {"footing", "cross_footing", "formula"}
    result = run_b3(template, injected, repaired, recalc)

    repaired_values = load_workbook(repaired, data_only=True)
    repaired_formulas = load_workbook(repaired, data_only=False)
    for planted in injection_log:
        address = planted["cell"]
        assert repaired_values[planted["sheet"]][address].value == planted["expected_numeric"]
        assert repaired_formulas[planted["sheet"]][address].value == planted["expected_formula"]
    assert not result["unresolved"]


def test_b3_leaves_clean_arithmetic_workbook_unchanged(tmp_path):
    recalc = _recalculator(tmp_path)
    template = tmp_path / "template.xlsx"
    w0 = tmp_path / "W0.xlsx"
    output = tmp_path / "clean_output.xlsx"
    _arithmetic_workbook(template)
    recalc.recalc(template, w0)

    run_b3(template, w0, output, recalc)

    before = load_workbook(w0, data_only=False)["Data"]
    after = load_workbook(output, data_only=False)["Data"]
    addresses = ("B2", "B3", "B4", "C2", "D2", "E2", "D4")
    assert [(before[cell].value, before[cell].number_format) for cell in addresses] == [
        (after[cell].value, after[cell].number_format) for cell in addresses
    ]
