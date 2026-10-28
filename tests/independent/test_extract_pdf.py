"""Independent Stage 1 check against a one-page PDF made in this test."""

from reportlab.pdfgen import canvas

from d4.extract import extract_files


def test_pdf_lookup_preserves_file_page_line_and_text(tmp_path):
    expected_file = "pai_stage1_source.pdf"
    expected_page = "1"
    expected_line = "1"
    expected_text = "PAI-STAGE1-PDF-271"

    source = tmp_path / expected_file
    pdf = canvas.Canvas(str(source))
    pdf.drawString(72, 720, expected_text)
    pdf.showPage()
    pdf.save()

    index = extract_files([source], root=tmp_path)
    matches = index.lookup(expected_text)

    assert any(
        (
            match["file"],
            match["page_or_sheet"],
            match["cell_or_line"],
            match["value"],
        )
        == (expected_file, expected_page, expected_line, expected_text)
        for match in matches
    )


def test_second_pdf_page_and_line_have_separate_addresses(tmp_path):
    source = tmp_path / "pai_two_pages.pdf"
    pdf = canvas.Canvas(str(source))
    pdf.drawString(72, 720, "PAI-PAGE-ONE")
    pdf.showPage()
    pdf.drawString(72, 720, "PAI-PAGE-TWO-LINE-ONE")
    pdf.drawString(72, 690, "PAI-PAGE-TWO-LINE-TWO")
    pdf.showPage()
    pdf.save()

    index = extract_files([source], root=tmp_path)
    matches = index.lookup("PAI-PAGE-TWO-LINE-TWO")

    assert any(
        (match["file"], match["page_or_sheet"], match["cell_or_line"])
        == ("pai_two_pages.pdf", "2", "2")
        for match in matches
    )
