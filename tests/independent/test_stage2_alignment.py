"""Stage 2 black-box workbook pairs with expected differences from the guide."""

from dataclasses import replace
from pathlib import Path

import pytest
from openpyxl import Workbook

from d4.align.core import SheetSchema, align, blind, infer_schema
from d4.common import canonical
from d4.workbook.io import Recalculator, read


SCHEMA = {"Data": SheetSchema(header_row=1, key_columns=(1,))}


def _workbook(root, name, rows, title="Key", amount_title="Amount"):
    path = root / f"{name}.xlsx"
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Data"
    sheet["A1"] = title
    sheet["B1"] = amount_title
    for row_number, (key, value) in enumerate(rows, 2):
        sheet.cell(row_number, 1, key)
        sheet.cell(row_number, 2, value)
    workbook.save(path)
    return read(path, require_cache=False)


def _align(root, base_rows, fresh_rows, template_rows=None, **headers):
    template = _workbook(root, "template", template_rows or base_rows, **headers)
    base = _workbook(root, "base", base_rows, **headers)
    fresh = _workbook(root, "fresh", fresh_rows, **headers)
    return align(template, base, fresh, schemas=SCHEMA)


def _changes(result):
    return [change for block in result.blocks for change in block.changes]


def test_added_and_missing_rows_have_explicit_kinds(tmp_path):
    result = _align(tmp_path, [("A", 10), ("B", 20)], [("A", 10), ("C", 30)])
    kinds = {change.kind for change in _changes(result)}
    assert "ROW_ADDED" in kinds
    assert "ROW_MISSING" in kinds


def test_duplicate_keys_with_swapped_order_are_not_silently_matched(tmp_path):
    result = _align(
        tmp_path,
        [("Duplicate", 10), ("Duplicate", 20)],
        [("Duplicate", 20), ("Duplicate", 10)],
    )
    assert any(block.ambiguous for block in result.blocks)


def test_duplicate_keys_in_stable_order_are_not_marked_ambiguous(tmp_path):
    result = _align(
        tmp_path,
        [("Duplicate", 10), ("Duplicate", 20)],
        [("Duplicate", 10), ("Duplicate", 20)],
    )
    assert not result.blocks


def test_percent_and_decimal_representations_compare_equal(tmp_path):
    result = _align(tmp_path, [("Rate", "5%")], [("Rate", 0.05)])
    assert not result.blocks


def test_parenthesized_negative_and_numeric_value_compare_equal(tmp_path):
    result = _align(tmp_path, [("Loss", "(1,234)")], [("Loss", -1234)])
    assert not result.blocks


def test_displayed_decimal_tolerance_uses_half_a_last_decimal(tmp_path):
    template = _workbook(tmp_path, "template", [("Balance", 10)])
    base = _workbook(tmp_path, "base", [("Balance", 10.0)])
    close = _workbook(tmp_path, "close", [("Balance", 10.004)])
    far = _workbook(tmp_path, "far", [("Balance", 10.006)])
    for view in (base, close, far):
        view.cells[("Data", "B2")] = replace(view.cells[("Data", "B2")], number_format="0.00")
    assert not align(template, base, close, schemas=SCHEMA).blocks
    assert align(template, base, far, schemas=SCHEMA).blocks


def test_equal_value_with_different_formula_is_latent_not_difference(tmp_path):
    template = _workbook(tmp_path, "template", [("Total", 10)])
    base = _workbook(tmp_path, "base", [("Total", 10)])
    fresh = _workbook(tmp_path, "fresh", [("Total", 10)])
    base.cells[("Data", "B2")] = replace(base.cells[("Data", "B2")], formula="=5+5")
    fresh.cells[("Data", "B2")] = replace(fresh.cells[("Data", "B2")], formula="=6+4")

    result = align(template, base, fresh, schemas=SCHEMA)

    assert not result.blocks
    assert result.latent


def test_scale_is_inferred_only_from_template_header(tmp_path):
    declared = _workbook(tmp_path, "declared", [("Balance", 2)], amount_title="Amount in thousands")
    ordinary = _workbook(tmp_path, "ordinary", [("Balance", 2)], amount_title="Amount")
    assert infer_schema(declared)["Data"].scale == 1000
    assert infer_schema(ordinary)["Data"].scale == 1


def test_same_row_differences_form_one_block(tmp_path):
    template = _workbook(tmp_path, "template", [("A", 10)])
    base = _workbook(tmp_path, "base", [("A", 10)])
    fresh = _workbook(tmp_path, "fresh", [("A", 20)])
    for view, value in ((template, 30), (base, 30), (fresh, 40)):
        view.cells[("Data", "C2")] = replace(view.cells[("Data", "B2")], coordinate="C2", column=3, value=value)

    result = align(template, base, fresh, schemas=SCHEMA)

    assert len(result.blocks) == 1
    assert {change.base_cell for change in result.blocks[0].changes} == {"B2", "C2"}


def test_formula_dependency_links_changes_across_rows(tmp_path):
    template = _workbook(tmp_path, "template", [("Input", 10), ("Output", 20)])
    base = _workbook(tmp_path, "base", [("Input", 10), ("Output", 20)])
    fresh = _workbook(tmp_path, "fresh", [("Input", 11), ("Output", 22)])
    for view, value in ((template, 20), (base, 20), (fresh, 22)):
        view.cells[("Data", "C3")] = replace(
            view.cells[("Data", "B3")], coordinate="C3", column=3, value=value, formula="=B2*2"
        )

    result = align(template, base, fresh, schemas=SCHEMA)

    assert len(result.blocks) == 1
    assert {change.base_cell for change in result.blocks[0].changes} >= {"B2", "C3"}


def test_same_input_produces_identical_alignment_and_blind_labels(tmp_path):
    template = _workbook(tmp_path, "template", [("A", 10)])
    base = _workbook(tmp_path, "base", [("A", 10)])
    fresh = _workbook(tmp_path, "fresh", [("A", 20)])

    first = align(template, base, fresh, schemas=SCHEMA)
    second = align(template, base, fresh, schemas=SCHEMA)

    assert canonical(first) == canonical(second)
    assert blind(first.blocks[0], "pai-fixture-task") == blind(second.blocks[0], "pai-fixture-task")


@pytest.mark.recalc
def test_recalculated_equal_formulas_are_latent_not_differences(tmp_path):
    recorded_lo = Path("build/tooling/lo747/LibreOffice/program/soffice.com")
    if not recorded_lo.is_file():
        pytest.skip("Recorded LibreOffice 7.4.7.2 runtime unavailable")
    recalc = Recalculator(executable=recorded_lo, cache_dir=tmp_path / "lo-cache")
    _workbook(tmp_path, "template", [("Total", "=2+3")])
    _workbook(tmp_path, "base", [("Total", "=2+3")])
    _workbook(tmp_path, "fresh", [("Total", "=1+4")])
    views = []
    for name in ("template", "base", "fresh"):
        views.append(recalc.recalc(tmp_path / f"{name}.xlsx", tmp_path / f"{name}_cached.xlsx"))

    assert views[1].cell("Data", "B2").value == 5
    assert views[2].cell("Data", "B2").value == 5
    result = align(*views, schemas=SCHEMA)
    assert not result.blocks
    assert result.latent
