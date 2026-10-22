#!/usr/bin/env python3
"""Read-only FAB D evidence inventory and bounded extraction sampler.

Importing this module performs no I/O. Functions inspect source files without
writing to them. The --build command writes only the fixed EVID output folder;
--verify and --file-json print metadata only and never write files.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable
from zoneinfo import ZoneInfo

SOURCE_ROOT = Path(r"D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\inputs")
OUTPUT_DIR = Path(r"D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\PREP1B\EVID")
SEED = 20261009
BINDERS = (
    "manufacturing_v1_01",
    "manufacturing_v1_02",
    "manufacturing_v1_03",
    "staffing_v1_01",
    "staffing_v1_02",
    "staffing_v1_03",
)
EXPECTED_COUNTS = {".pdf": 684, ".xlsx": 336, ".csv": 3, ".txt": 5, ".docx": 1}

PDF_REVIEW = {
    "manufacturing_v1_01/pbc_package/documents/inventory_purchase_support/PO-3535 Purchase Order.pdf": ("linear_rows", "SKU, description, quantity/UOM and unit/extended amounts stay on one line; columns rely on spacing and no explicit column header was visible in bounded excerpt."),
    "manufacturing_v1_01/planning/Financial Audit Planning Inputs.pdf": ("linewise_fields", "Input labels and values are linewise; some long entity/value text wraps, and the document is not a stable rectangular table."),
    "manufacturing_v1_01/pbc_package/documents/bank_statements/OCT25 Payroll Stmt.pdf": ("linear_rows", "Transaction dates, descriptions and amounts stay on individual lines; statement-period heading is separate from transaction rows."),
    "manufacturing_v1_01/pbc_package/documents/inventory_purchase_support/RCV-81050 Goods Received Note.pdf": ("linear_rows", "Receipt date is a separate label/value line; item code, description, quantity/UOM and acceptance stay on one line."),
    "manufacturing_v1_01/pbc_package/documents/bank_statements/JAN25 Payroll Stmt.pdf": ("linear_rows", "Transaction dates, descriptions and amounts stay on individual lines; statement-period heading is separate from transaction rows."),
    "manufacturing_v1_02/pbc_package/documents/inventory_purchase_support/PO-3502 Purchase Order.pdf": ("linear_rows", "SKU, description, quantity/UOM and unit/extended amounts stay on one line; columns rely on spacing."),
    "manufacturing_v1_02/planning/Financial Audit Planning Inputs.pdf": ("linewise_fields", "Input labels and values are linewise; long entity/value text wraps, and the document is not a stable rectangular table."),
    "manufacturing_v1_02/pbc_package/documents/inventory_purchase_support/PO-3533 Purchase Order.pdf": ("linear_rows", "SKU, description, quantity/UOM and unit/extended amounts stay on one line; columns rely on spacing."),
    "manufacturing_v1_02/pbc_package/documents/bank_statements/JAN26 Operating Stmt.pdf": ("linear_rows", "Transaction date, description, trace/reference and amount are extracted on individual lines; statement-period heading is separate."),
    "manufacturing_v1_02/pbc_package/documents/inventory_purchase_support/PO-3547 Supplier Invoice 2025-0386.pdf": ("linear_rows", "Invoice/date/terms are label-value lines; the item, quantity/UOM, unit and total amounts remain on one line."),
    "manufacturing_v1_03/pbc_package/documents/inventory_purchase_support/PO-3527 Supplier Invoice 2025-0747.pdf": ("linear_rows", "Invoice/date/terms are label-value lines; the item, quantity/UOM, unit and total amounts remain on one line."),
    "manufacturing_v1_03/pbc_package/documents/inventory_purchase_support/RCV-81033 Goods Received Note.pdf": ("linear_rows", "Receipt date is a separate label/value line; item code, description, quantity/UOM and acceptance stay on one line."),
    "manufacturing_v1_03/pbc_package/documents/inventory_purchase_support/RCV-81009 Goods Received Note.pdf": ("linear_rows", "Receipt date is a separate label/value line; item code, description, quantity/UOM and acceptance stay on one line."),
    "manufacturing_v1_03/pbc_package/documents/journal_entries/Journal Volume Summary 2024.pdf": ("linear_rows", "Month/count pairs and full-year/average totals each occupy one line; period heading is separate."),
    "manufacturing_v1_03/planning/Initial Engagement and Opening Balances Memo.pdf": ("linewise_fields", "Opening balance labels/values and procedure fields are linewise; explanatory prose wraps and does not form a stable table."),
    "staffing_v1_01/planning/Assertion-Level Risk Assessment.pdf": ("mixed_rows", "Header `RELIANCE` and `PLANNED RESPONSE` split across lines; some account labels and response text wrap, so adjacent-row association can be ambiguous."),
    "staffing_v1_01/direct_to_auditor/Loan Confirmation 2025.pdf": ("linewise_fields", "Loan labels and values occupy separate lines; dates are explicit, but the document is a field list rather than a rectangular table."),
    "staffing_v1_01/pbc_package/documents/Interim Trial Balance 6.30.2025.pdf": ("linear_rows", "Account code/name and balance remain together on each line; the as-of date is a separate heading."),
    "staffing_v1_01/pbc_package/documents/bank_statements/SEP25 Payroll Stmt.pdf": ("linear_rows", "Transaction dates, descriptions and amounts stay on individual lines; statement-period heading is separate."),
    "staffing_v1_01/pbc_package/documents/bank_statements/MAR25 Payroll Stmt.pdf": ("linear_rows", "Transaction dates, descriptions and amounts stay on individual lines; statement-period heading is separate."),
    "staffing_v1_02/pbc_package/documents/agreements/Quoxmark Personnel - Zemvortex Zimvorne Holdings Inc Staffing Service-5fd2c7.pdf": ("mixed_rows", "Rate-card rows wrap the rate-authorization date onto a following line after `/`; column headers are compressed into one line."),
    "staffing_v1_02/pbc_package/documents/bank_statements/OCT25 Operating Stmt.pdf": ("linear_rows", "Transaction date, payee/description, trace and amount stay on individual lines across the sampled pages."),
    "staffing_v1_02/pbc_package/documents/bank_statements/NOV25 Operating Stmt.pdf": ("linear_rows", "Transaction date, payee/description, trace and amount stay on individual lines across the sampled pages."),
    "staffing_v1_02/pbc_package/documents/agreements/Quoxmark Personnel - Zemvortex Vultane Services LLC Staffing Services-46539b.pdf": ("mixed_rows", "Rate-card rows wrap the rate-authorization date onto a following line after `/`; column headers are compressed into one line."),
    "staffing_v1_02/pbc_package/documents/Loan Statement 2025.pdf": ("linewise_fields", "Loan and payment fields are one label/value per line; the interest calculation is an expression line, not a rectangular table."),
    "staffing_v1_03/pbc_package/documents/invoices/quaxinov zaxburg holdings inc DUE-2025-8025.pdf": ("linewise_fields", "Invoice identity/date and terms are label/value lines; service/item and amount are on one line."),
    "staffing_v1_03/pbc_package/documents/bank_statements/APR25 Payroll Stmt.pdf": ("linear_rows", "Transaction dates, descriptions and amounts stay on individual lines; statement-period heading is separate."),
    "staffing_v1_03/planning/Audit Selection Plan.pdf": ("mixed_rows", "The `Revenue occurrence` sampling-unit label wraps before its numeric row; the table header and long rationale text use multiple lines."),
    "staffing_v1_03/planning/Sampling Methodology.pdf": ("mixed_rows", "Multi-line column headings and cycle/procedure labels wrap across rows; numeric criteria can be separated from their row labels."),
    "staffing_v1_03/pbc_package/documents/bank_statements/JAN26 Operating Stmt.pdf": ("linear_rows", "Transaction date, payee/description, trace and amount stay on individual lines across the sampled pages."),
}

XLSX_REVIEW = {
    "manufacturing_v1_01/pbc_package/inventory/Inventory Detail 12 31 25.xlsx": ("row 11 is the detail table header; title/As-of date are rows 1-3.", "Detail rows 12-32 carry lot/SKU/category labels, numeric quantities/costs, and a 2025-12-31 date in the same row; summary control values above the table do not carry the date on their own rows."),
    "manufacturing_v1_01/pbc_package/revenue/Shipment and Delivery Log 2025.xlsx": ("row 5 is the detail table header; report parameters are row 3.", "Transaction rows carry support reference, ship/delivery date, customer-related labels, and quantity in the same row; report-window dates remain in separate row 3."),
    "manufacturing_v1_02/pbc_package/Package Index.xlsx": ("row 1 is the header.", "Package-date values share each package-file row with file/category/purpose labels; no numeric financial-value column is present in this index."),
    "manufacturing_v1_02/pbc_package/debt/Debt Maturity Schedule 12 31 25.xlsx": ("row 6 is the schedule header; as-of date is row 3.", "The loan row has bank/loan/rate labels and maturity date together, but principal and Year 1-Thereafter values depend on headings; the 2025 as-of period is separate from the numeric row."),
    "manufacturing_v1_03/pbc_package/revenue/Credit Memo Register 2025.xlsx": ("row 5 is the register header; report year is row 3.", "Each detail row has customer/account, date, amount, and accounting period together; report-year heading is separate."),
    "manufacturing_v1_03/pbc_package/documents/payroll/Payroll Register IPE Control 2025.xlsx": ("Row 15 is the run-detail header; title/report window and extraction dates are separate rows.", "Run-detail rows include a run reference and dated periods alongside numeric control fields; the global report parameter in row 3 is not on each value row. The extracted special dash is U+2014 (em dash), not a replacement character."),
    "staffing_v1_01/pbc_package/cash/Interbank Transfer Activity 2025.xlsx": ("row 5 is the transaction header; report year is row 3.", "Each transfer row carries reference, three dates, both account labels, and amount together; report-year heading is separate."),
    "staffing_v1_01/pbc_package/documents/Income Statement.xlsx": ("No explicit column header detected; category/value lines begin at row 5/6.", "Line-item labels and numeric values share a row, but the fiscal-year period appears only in row 3; a strict same-row period check would fail."),
    "staffing_v1_02/pbc_package/ap_and_accruals/Payments - January 2026.xlsx": ("Control headers are row 5; Bank Debit Control detail header is row 15; AP relief detail header is row 12; Subsequent Disbursements has only a total row.", "As-of/report-window periods are in row 3; summary control amounts share rows with labels but not the period. Bank Debit Control detail rows 16-18 carry dates and amounts. The extracted special dashes are U+2014 (em dashes), not replacement characters."),
    "staffing_v1_03/pbc_package/debt/Note Payable Rollforward and Amort Schedule 2025.xlsx": ("row 10 is the amortization-table header; loan identity and schedule period are rows 5-6.", "Monthly schedule rows carry payment dates, amounts and formulas together; formulas are visible because data_only=False. Entity/loan identity and fiscal period are separate rows, so literal same-row entity context is absent."),
}
PDF_FINANCIAL_PAREN_NEGATIVE_COUNT = {
    "manufacturing_v1_01/planning/Financial Audit Planning Inputs.pdf": 1,
    "manufacturing_v1_02/planning/Financial Audit Planning Inputs.pdf": 1,
}

COMMA_DECIMAL_RE = re.compile(r"(?<![\w])[-+]?\d+(?:\.\d{3})*,\d{1,2}(?![\w.,\d])")
COMMA_GROUPED_RE = re.compile(r"(?<![\w])[-+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\w.,\d])")
DECIMAL_POINT_RE = re.compile(r"(?<![\w,.])[-+]?\d+\.\d+(?![\w,.])")
PAREN_NEGATIVE_RE = re.compile(r"\(\s*\d[\d.,\s]*\d?\s*\)")
PERCENT_RE = re.compile(r"(?<![\w])[-+]?\d[\d., ]*\s*%")
NUMBER_RE = re.compile(r"(?<![\w])[-+]?\(?\d[\d., ]*\)?\s*%?")
PERIOD_RE = re.compile(r"\b(?:19|20)\d{2}\b|\b\d{1,2}[/-]\d{1,2}[/-](?:\d{2}|\d{4})\b|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}\b", re.I)
CONTROL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")
MOJIBAKE_MARKERS = ("\ufffd", "Ã", "Â", "â€", "ï»¿")


def now_iso() -> str:
    return datetime.now(ZoneInfo("Asia/Bangkok")).isoformat(timespec="seconds")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _relative(path: Path, root: Path = SOURCE_ROOT) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def inventory() -> list[dict[str, Any]]:
    """Hash every regular file under the six named binder directories."""
    rows: list[dict[str, Any]] = []
    for binder in BINDERS:
        folder = SOURCE_ROOT / binder
        if not folder.is_dir():
            raise FileNotFoundError(f"Expected binder directory missing: {folder}")
        for path in sorted((p for p in folder.rglob("*") if p.is_file()), key=lambda p: p.as_posix().casefold()):
            rows.append({
                "binder": binder,
                "relative_path": _relative(path),
                "extension": path.suffix.lower() or "[no extension]",
                "bytes": path.stat().st_size,
                "sha256": sha256_file(path),
            })
    return rows


def type_counts(rows: Iterable[dict[str, Any]]) -> dict[str, int]:
    return dict(sorted(Counter(row["extension"] for row in rows).items()))


def _allocation(counts: dict[str, int], target: int) -> dict[str, int]:
    """Hamilton apportionment, with lexical binder tie-break, capped by supply."""
    total = sum(counts.values())
    if total < target:
        raise ValueError(f"Only {total} eligible files available for requested sample {target}")
    quotas = {name: target * count / total for name, count in counts.items()}
    alloc = {name: min(counts[name], math.floor(quotas[name])) for name in counts}
    remaining = target - sum(alloc.values())
    ranked = sorted(counts, key=lambda name: (-(quotas[name] - math.floor(quotas[name])), name))
    while remaining:
        progressed = False
        for name in ranked:
            if alloc[name] < counts[name]:
                alloc[name] += 1
                remaining -= 1
                progressed = True
                if remaining == 0:
                    break
        if not progressed:
            raise ValueError("Could not allocate requested sample")
    return alloc


def deterministic_samples(rows: list[dict[str, Any]] | None = None, seed: int = SEED) -> dict[str, list[str]]:
    """30 PDFs: five per binder if available; 10 XLSX: Hamilton per binder."""
    rows = rows if rows is not None else inventory()
    by_binder_ext: dict[tuple[str, str], list[str]] = {(b, ext): [] for b in BINDERS for ext in (".pdf", ".xlsx")}
    for row in rows:
        key = (row["binder"], row["extension"])
        if key in by_binder_ext:
            by_binder_ext[key].append(row["relative_path"])
    for paths in by_binder_ext.values():
        paths.sort(key=str.casefold)

    pdf_rng = random.Random(seed)
    pdfs: list[str] = []
    for binder in BINDERS:
        paths = by_binder_ext[(binder, ".pdf")]
        pdfs.extend(pdf_rng.sample(paths, min(5, len(paths))))
    if len(pdfs) != 30:
        raise ValueError(f"Expected 30 PDF sample paths, found {len(pdfs)}")

    xlsx_counts = {binder: len(by_binder_ext[(binder, ".xlsx")]) for binder in BINDERS}
    quotas = _allocation(xlsx_counts, 10)
    xlsx_rng = random.Random(seed)
    xlsx: list[str] = []
    for binder in BINDERS:
        paths = by_binder_ext[(binder, ".xlsx")]
        xlsx.extend(xlsx_rng.sample(paths, quotas[binder]))
    if len(xlsx) != 10:
        raise ValueError(f"Expected 10 XLSX sample paths, found {len(xlsx)}")
    return {"pdf": pdfs, "xlsx": xlsx}


def _safe_pdf(path: Path) -> None:
    path.resolve().relative_to(SOURCE_ROOT.resolve())
    if path.suffix.lower() != ".pdf":
        raise ValueError(f"Not a PDF: {path}")


def inspect_pdf(path: str | Path) -> dict[str, Any]:
    """Extract PDF metadata only; never writes source/output or returns source text."""
    from pypdf import PdfReader

    path = Path(path)
    _safe_pdf(path)
    reader = PdfReader(str(path), strict=False)
    page_texts = [page.extract_text() or "" for page in reader.pages]
    text = "\n".join(page_texts)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    numberish_lines = sum(1 for line in lines if len(NUMBER_RE.findall(line)) >= 2)
    tableish_lines = sum(1 for line in lines if len(NUMBER_RE.findall(line)) >= 2 and len(line) >= 12)
    garble_chars = len(CONTROL_RE.findall(text)) + text.count("\ufffd")
    marker_hits = sum(text.count(marker) for marker in MOJIBAKE_MARKERS)
    result: dict[str, Any] = {
        "relative_path": _relative(path),
        "pages": len(reader.pages),
        "nonempty_pages": sum(bool(page.strip()) for page in page_texts),
        "characters": len(text),
        "comma_decimal_candidates": len(COMMA_DECIMAL_RE.findall(text)),
        "comma_grouped_number_candidates": len(COMMA_GROUPED_RE.findall(text)),
        "decimal_point_candidates": len(DECIMAL_POINT_RE.findall(text)),
        "parenthesized_negative_candidates": len(PAREN_NEGATIVE_RE.findall(text)),
        "percent_candidates": len(PERCENT_RE.findall(text)),
        "lines_with_2plus_number_tokens": numberish_lines,
        "tableish_lines_heuristic": tableish_lines,
        "control_or_replacement_chars": garble_chars,
        "mojibake_marker_hits": marker_hits,
    }
    return result


def _cell_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, datetime):
        return value.isoformat(sep=" ")
    return str(value).replace("\n", " ").strip()


def _period_cells(values: tuple[Any, ...] | list[Any]) -> list[str]:
    out: list[str] = []
    for value in values:
        if isinstance(value, datetime):
            out.append(value.isoformat(sep=" "))
        elif value is not None:
            text = _cell_text(value)
            if PERIOD_RE.search(text):
                out.append(text[:80])
    return out


def inspect_xlsx(path: str | Path, max_rows: int | None = None, max_columns: int = 40) -> dict[str, Any]:
    """Read workbook structure in read-only/formula-visible mode; never saves."""
    from openpyxl import load_workbook

    path = Path(path)
    path.resolve().relative_to(SOURCE_ROOT.resolve())
    if path.suffix.lower() != ".xlsx":
        raise ValueError(f"Not an XLSX: {path}")
    workbook = load_workbook(path, read_only=True, data_only=False)
    sheets: list[dict[str, Any]] = []
    for ws in workbook.worksheets:
        sample_rows: list[tuple[int, tuple[Any, ...]]] = []
        last_row = min(ws.max_row or 0, max_rows) if max_rows is not None else ws.max_row
        replacement_chars = 0
        marker_hits = 0
        for row_num, values in enumerate(ws.iter_rows(min_row=1, max_row=last_row, max_col=max_columns, values_only=True), start=1):
            for value in values:
                if isinstance(value, str):
                    replacement_chars += value.count("\ufffd")
                    marker_hits += sum(value.count(marker) for marker in ("Ã", "Â", "â€", "ï»¿"))
            if any(value is not None for value in values):
                sample_rows.append((row_num, values))
        header_candidates: list[int] = []
        for row_num, values in sample_rows[:25]:
            nonempty = [v for v in values if v is not None]
            textlike = sum(isinstance(v, str) and not v.startswith("=") for v in nonempty)
            value_like = any(
                isinstance(v, (int, float, datetime)) or (isinstance(v, str) and v.startswith("="))
                for v in nonempty
            )
            if len(nonempty) >= 3 and textlike >= 2 and not value_like:
                header_candidates.append(row_num)
        header_row = header_candidates[0] if header_candidates else None
        period_rows = [(row_num, _period_cells(values)) for row_num, values in sample_rows if _period_cells(values)]
        data_context: list[dict[str, Any]] = []
        value_rows_with_text = 0
        value_rows_with_period = 0
        value_rows_with_label_and_period = 0
        for row_num, values in sample_rows:
            nonempty = [v for v in values if v is not None]
            numeric_cells = sum(isinstance(v, (int, float)) and not isinstance(v, bool) for v in nonempty)
            formula_cells = sum(isinstance(v, str) and v.startswith("=") for v in nonempty)
            if numeric_cells + formula_cells == 0:
                continue
            text_values = [_cell_text(v) for v in nonempty if isinstance(v, str) and not v.startswith("=") and _cell_text(v)]
            periods = _period_cells(values)
            if text_values:
                value_rows_with_text += 1
            if periods:
                value_rows_with_period += 1
            if text_values and periods:
                value_rows_with_label_and_period += 1
            if len(data_context) < 4:
                data_context.append({
                    "row": row_num,
                    "text_label_count": len(text_values),
                    "period_cell_count": len(periods),
                    "numeric_cells": numeric_cells,
                    "formula_cells_visible": formula_cells,
                })
        sheets.append({
            "sheet": ws.title,
            "max_row_reported": ws.max_row,
            "max_column_reported": ws.max_column,
            "header_row_detected": header_row,
            "header_detection_rule": "first among first 25 nonempty rows with >=3 populated cells, >=2 string-valued cells, and no numeric/date/formula values; otherwise none detected",
            "period_row_numbers_sample": [{"row": row, "period_cell_count": len(periods)} for row, periods in period_rows[:6]],
            "value_rows_with_text_labels": value_rows_with_text,
            "value_rows_with_period_in_same_row": value_rows_with_period,
            "value_rows_with_label_and_period_in_same_row": value_rows_with_label_and_period,
            "value_context_examples": data_context,
            "replacement_character_count": replacement_chars,
            "mojibake_marker_hits": marker_hits,
        })
    workbook.close()
    return {
        "relative_path": _relative(path),
        "sheet_names": [ws["sheet"] for ws in sheets],
        "sheets": sheets,
        "replacement_character_count": sum(ws["replacement_character_count"] for ws in sheets),
        "mojibake_marker_hits": sum(ws["mojibake_marker_hits"] for ws in sheets),
    }


def _sample_rows(inv_rows: list[dict[str, Any]], samples: dict[str, list[str]]) -> list[dict[str, Any]]:
    by_path = {row["relative_path"]: row for row in inv_rows}
    out: list[dict[str, Any]] = []
    for kind, paths in (("pdf", samples["pdf"]), ("xlsx", samples["xlsx"])):
        for relative_path in paths:
            item = by_path[relative_path]
            path = SOURCE_ROOT / Path(relative_path)
            base: dict[str, Any] = {
                "kind": kind,
                "binder": item["binder"],
                "relative_path": relative_path,
                "bytes": item["bytes"],
                "sha256": item["sha256"],
                "pages": "",
                "nonempty_pages": "",
                "characters": "",
                "comma_decimal_candidates": "",
                "comma_grouped_number_candidates": "",
                "decimal_point_candidates": "",
                "parenthesized_negative_candidates": "",
                "parenthesized_financial_negative_count_manual": "",
                "percent_candidates": "",
                "tableish_lines_heuristic": "",
                "table_row_status_manual": "",
                "table_issues_manual": "",
                "garble_status_manual": "",
                "garble_signals": "",
                "header_row_manual": "",
                "value_period_context_manual": "",
                "sheet_names": "",
                "sheet_structure_json": "",
            }
            if kind == "pdf":
                meta = inspect_pdf(path)
                for key in ("pages", "nonempty_pages", "characters", "comma_decimal_candidates", "comma_grouped_number_candidates", "decimal_point_candidates", "parenthesized_negative_candidates", "percent_candidates", "tableish_lines_heuristic"):
                    base[key] = meta[key]
                base["garble_signals"] = f"control/replacement={meta['control_or_replacement_chars']}; mojibake_markers={meta['mojibake_marker_hits']}"
                base["table_row_status_manual"], base["table_issues_manual"] = PDF_REVIEW[relative_path]
                base["parenthesized_financial_negative_count_manual"] = PDF_FINANCIAL_PAREN_NEGATIVE_COUNT.get(relative_path, 0)
                base["garble_status_manual"] = "no_marker_detected_in_extracted_text" if not meta["control_or_replacement_chars"] and not meta["mojibake_marker_hits"] else "marker_detected_in_extracted_text"
            else:
                meta = inspect_xlsx(path)
                base["sheet_names"] = " | ".join(meta["sheet_names"])
                base["sheet_structure_json"] = json.dumps(meta["sheets"], ensure_ascii=False, separators=(",", ":"))
                base["header_row_manual"], base["value_period_context_manual"] = XLSX_REVIEW[relative_path]
                base["garble_signals"] = f"replacement_characters={meta['replacement_character_count']}; mojibake_markers={meta['mojibake_marker_hits']}"
                base["garble_status_manual"] = "replacement_character_present" if meta["replacement_character_count"] else ("mojibake_marker_present" if meta["mojibake_marker_hits"] else "no_marker_detected_in_scanned_cells")
            out.append(base)
    return out


def _hash_map(paths: Iterable[Path]) -> dict[str, str]:
    return {str(path): sha256_file(path) for path in paths}


def build_outputs() -> dict[str, Any]:
    """Build the inventory, deterministic sample and session receipt in OUTPUT_DIR."""
    output_dir = OUTPUT_DIR.resolve()
    if output_dir != OUTPUT_DIR.resolve():
        raise ValueError("Output path check failed")
    output_dir.mkdir(parents=True, exist_ok=True)
    inv_rows = inventory()
    counts = type_counts(inv_rows)
    per_binder_counts = {
        binder: type_counts(row for row in inv_rows if row["binder"] == binder)
        for binder in BINDERS
    }
    samples = deterministic_samples(inv_rows)
    sample_rows = _sample_rows(inv_rows, samples)

    inventory_path = output_dir / "evid_inventory.csv"
    with inventory_path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["binder", "relative_path", "extension", "bytes", "sha256"])
        writer.writeheader()
        writer.writerows(inv_rows)
    sample_path = output_dir / "evid_sample.csv"
    with sample_path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(sample_rows[0].keys()))
        writer.writeheader()
        writer.writerows(sample_rows)

    governance_paths = [
        Path(r"D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md"),
        Path(r"D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\.agents\skills\d4-workspace-rules\SKILL.md"),
        Path(r"D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\.agents\skills\d4-fab-harness-facts\SKILL.md"),
        Path(r"D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\.agents\skills\d4-receipts-manifest\SKILL.md"),
        Path(r"D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\01_PLAN_LOI_D4.md"),
    ]
    for item in governance_paths:
        if not item.is_file():
            raise FileNotFoundError(f"Required read-only governance input missing: {item}")
    import openpyxl
    import pypdf
    script_path = Path(__file__).resolve()
    receipt = {
        "generated": now_iso(),
        "author": "bounded evidence worker (gpt-6-luna, max)",
        "task": "PREP-1b T9 extractability evidence only",
        "runtime": {"python": sys.version.split()[0], "pypdf": pypdf.__version__, "openpyxl": openpyxl.__version__},
        "runtime_checks": {
            "persistent_memory": "not used",
            "memory_summary": "No memory_summary was present in the inherited task context.",
            "neutral_v2_AGENTS_check": "Owner waiver: only the neutral-V2 check is waived for PREP-1b.",
            "first_dispatch_path_clarification": "Root clarified repository root as D:\\GRADUATION_THESIS\\FAB_D4_PLAN_CORE_2026-10-08 and provided the exact skill paths after the initial dispatch used the workspace cwd. This corrected path ambiguity; no input substitution was made.",
        },
        "scope_and_compliance": {
            "source_root_read_only": str(SOURCE_ROOT),
            "output_dir_only_writable": str(output_dir),
            "budget": "$0",
            "web_network_provider_api_docker_replay_grading_benchmark_agent": "not used",
            "credentials_or_env": "not read",
            "prohibited_inputs": "No W0 or review_tasks workbooks, templates, tests, rubric, gold, judge, score, or outcome fields were read. The sampled D evidence XLSX files were read read-only as explicitly assigned.",
            "data_copies": "No source documents or cell values/text excerpts copied to outputs; only paths, file hashes, counts, sheet names, row indices, and qualitative structure classifications recorded. Bounded PDF excerpts were inspected in memory only.",
            "all_binder_file_hashes_recorded": True,
        },
        "governance_inputs_read": [
            {"path": str(path), "sha256": sha256_file(path), "read_scope": "§2.3 VALUE evidence contract used; initial fixed line-window also displayed adjacent §2.4 opening, which was not used" if path.name == "01_PLAN_LOI_D4.md" else "exact required contract or skill"}
            for path in governance_paths
        ],
        "source_inventory": {
            "root": str(SOURCE_ROOT),
            "binder_order": list(BINDERS),
            "file_count": len(inv_rows),
            "extension_counts": counts,
            "per_binder_extension_counts": per_binder_counts,
            "reported_count_check": {"reported": EXPECTED_COUNTS, "observed": counts, "matches": counts == EXPECTED_COUNTS and len(inv_rows) == 1029},
            "hash_algorithm": "SHA-256 over each regular file's raw bytes",
            "inventory_csv": "evid_inventory.csv",
            "inventory_csv_sha256": sha256_file(inventory_path),
        },
        "sampling": {
            "seed": SEED,
            "pdf_rule": "For each binder in fixed BINDERS order, sort case-insensitive by relative POSIX path; a single random.Random(20261009) stream samples min(5, available) without replacement from each stratum; observed 5 from each of 6 binders.",
            "xlsx_rule": "Allocate 10 proportionally across binder XLSX counts by Hamilton largest remainder (lexical binder tie-break), then use a separate random.Random(20261009) stream to sample without replacement from each binder's case-insensitively sorted relative POSIX paths.",
            "pdf_sample": samples["pdf"],
            "xlsx_sample": samples["xlsx"],
            "sample_csv_sha256": sha256_file(sample_path),
            "parenthesized_numeric_context_review": "13 PDF regex candidates in this sample; manual context review identifies 2 financial-negative amount contexts (one in each planning-input PDF), 10 telephone area codes, and 1 year heading.",
            "pdf_review_criteria": {
                "linear_rows": "Extracted record fields stay together in one text line with stable-enough ordering; headers may still rely on spacing.",
                "mixed_rows": "At least one relevant table header, row, or field wraps/splits across extracted lines or columns are compressed/implied.",
                "linewise_fields": "Label/value fields are extractable as lines, but the source is not a stable rectangular table.",
                "garbling": "Marker scan covers all extracted PDF text for replacement/control characters and selected mojibake strings; it does not prove visual or semantic fidelity. No OCR or image rendering was run, so scan-only regions or text-image disagreement may remain undetected.",
            },
            "xlsx_review_criteria": "Workbook read with openpyxl read_only=True and data_only=False; period/value row flags and header heuristics are structural evidence only. Manual notes identify date/title rows separated from value rows.",
            "numeric_pattern_definitions": {
                "comma_decimal_candidates": "comma followed by 1-2 fractional digits with no trailing decimal point/group; 0 means no such extracted token, not that comma-grouped US financial notation is absent.",
                "comma_grouped_number_candidates": "1-3 leading digits plus one or more comma-three-digit groups, with optional period fraction.",
                "decimal_point_candidates": "decimal-point number not embedded in a comma-grouped token.",
                "parenthesized_negative_candidates": "any parenthesized numeric token; manual context review is needed because phone area codes and years also match.",
                "percent_candidates": "numeric token followed by a percent sign.",
            },
            "numeric_and_row_limit": "Regex hits and extracted text row layouts show observed text-layer content only; no original-image or independent source comparison was made, so they do not establish lossless extraction or prove that nothing was lost.",
        },
        "output_hashes_at_receipt_generation": {
            "EVID_EXTRACT.py": sha256_file(script_path),
            "evid_inventory.csv": sha256_file(inventory_path),
            "evid_sample.csv": sha256_file(sample_path),
        },
    }
    receipt_path = output_dir / "session_receipts.json"
    receipt_path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"files": [str(inventory_path), str(sample_path), str(receipt_path)], "file_count": len(inv_rows), "type_counts": counts, "pdf_sample_count": len(samples["pdf"]), "xlsx_sample_count": len(samples["xlsx"])}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", action="store_true", help="write inventory/sample/session receipt only to the fixed EVID folder")
    group.add_argument("--verify", action="store_true", help="print metadata for the first five deterministic sampled PDFs; no writes")
    group.add_argument("--file-json", metavar="PATH", help="print JSON metadata for one D PDF or XLSX; no writes")
    args = parser.parse_args(argv)
    try:
        if args.build:
            print(json.dumps(build_outputs(), ensure_ascii=False, indent=2))
            return 0
        if args.verify:
            samples = deterministic_samples()
            result = [inspect_pdf(SOURCE_ROOT / Path(rel)) for rel in samples["pdf"][:5]]
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        path = Path(args.file_json)
        if path.suffix.lower() == ".pdf":
            result = inspect_pdf(path)
        elif path.suffix.lower() == ".xlsx":
            result = inspect_xlsx(path)
        else:
            raise ValueError("--file-json accepts only .pdf or .xlsx under the specified D inputs root")
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"error": type(exc).__name__, "message": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
