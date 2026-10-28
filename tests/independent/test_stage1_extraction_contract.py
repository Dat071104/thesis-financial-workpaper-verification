"""Stage 1 context and failure checks using newly created source files."""

from openpyxl import Workbook

from d4.extract import extract_files


def test_xlsx_lookup_keeps_row_header_column_header_and_title(tmp_path):
    source = tmp_path / "pai_context.xlsx"
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Payables"
    sheet["A1"] = "FY 2026 Accounts Payable"
    sheet["A3"] = "Vendor"
    sheet["C3"] = "Balance"
    sheet["A4"] = "Pai Fixture Vendor"
    sheet["C4"] = 271
    workbook.save(source)

    records = extract_files([source], root=tmp_path).lookup("271")
    matching = [
        record
        for record in records
        if (record["file"], record["page_or_sheet"], record["cell_or_line"])
        == ("pai_context.xlsx", "Payables", "C4")
    ]
    assert len(matching) == 1
    assert "Pai Fixture Vendor" in matching[0]["row_context"]
    assert matching[0]["column_header"] == "Balance"
    assert "FY 2026 Accounts Payable" in matching[0]["title_block"]


def test_unreadable_pdf_is_reported_as_a_failure(tmp_path):
    source = tmp_path / "unreadable.pdf"
    source.write_bytes(b"This is not a PDF")

    index = extract_files([source], root=tmp_path)

    assert any("unreadable.pdf" in str(failure) for failure in index.failures)
