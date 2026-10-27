"""Independent Stage 1 check against a workbook made in this test."""

from openpyxl import Workbook

from d4.extract import extract_files


def test_xlsx_lookup_preserves_file_sheet_cell_and_value(tmp_path):
    expected_file = "pai_stage1_source.xlsx"
    expected_sheet = "Invoices"
    expected_cell = "C4"
    expected_value = "PAI-STAGE1-INV-271"

    source = tmp_path / expected_file
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = expected_sheet
    sheet["A1"] = "Independent extraction fixture"
    sheet["A3"] = "Item"
    sheet["C3"] = "Reference"
    sheet[expected_cell] = expected_value
    workbook.save(source)

    index = extract_files([source], root=tmp_path)
    matches = index.lookup(expected_value)

    assert any(
        (
            match["file"],
            match["page_or_sheet"],
            match["cell_or_line"],
            match["value"],
        )
        == (expected_file, expected_sheet, expected_cell, expected_value)
        for match in matches
    )
