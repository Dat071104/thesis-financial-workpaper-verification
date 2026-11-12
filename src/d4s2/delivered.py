"""Read delivered workbook tables (what an auditor, and so a model, is shown) row by row.

Nothing here touches the retained world.  A table is a worksheet block found by its header
labels; each data row keeps, per displayed column label, the cell value, its coordinate and
whether the stored cell is a formula (the formula-cell caveat is counted from that flag).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

HEADER_SEARCH_ROWS = 20


@dataclass(frozen=True)
class Cell:
    value: Any
    coordinate: str
    is_formula: bool


@dataclass
class Row:
    number: int
    cells: dict[str, Cell]


@dataclass
class Table:
    document: str  # path relative to the binder, with forward slashes
    sheet: str
    period: str  # displayed period line (row 3 of the sheet)
    header_row: int
    labels: list[str]
    key_label: str
    rows: list[Row] = field(default_factory=list)
    by_key: dict[str, list[Row]] = field(default_factory=dict)
    by_number: dict[int, Row] = field(default_factory=dict)

    @property
    def stem(self) -> str:
        return Path(self.document).stem


def is_number(value: Any) -> bool:
    return isinstance(value, (int, float, Decimal)) and not isinstance(value, bool)


def to_decimal(value: Any) -> Decimal | None:
    if not is_number(value):
        return None
    return Decimal(str(value))


def format_decimal(value: Decimal) -> str:
    text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def render_value(value: Any) -> tuple[str, str]:
    """Return ``(kind, text)`` for one displayed cell: kind is number, date, text or empty."""
    if value is None or value == "":
        return "empty", ""
    if is_number(value):
        return "number", format_decimal(Decimal(str(value)))
    if isinstance(value, datetime):
        if value.time() == datetime.min.time():
            return "date", value.date().isoformat()
        return "date", value.isoformat(timespec="seconds")
    if isinstance(value, date):
        return "date", value.isoformat()
    return "text", str(value)


def _sheet_grid(path: Path, sheet: str | None, data_only: bool) -> tuple[str, list[list[Any]]]:
    book = load_workbook(path, read_only=True, data_only=data_only, keep_links=False)
    try:
        worksheet = book[sheet] if sheet else book.worksheets[0]
        grid: list[list[Any]] = []
        for row in worksheet.iter_rows():
            if data_only:
                grid.append([cell.value for cell in row])
            else:
                grid.append([getattr(cell, "data_type", None) == "f" for cell in row])
        return worksheet.title, grid
    finally:
        book.close()


def read_table(
    binder: Path,
    document: str,
    sheet: str | None,
    required: tuple[str, ...],
    key_label: str,
    key_regex: str,
) -> Table:
    """Find the header row holding every ``required`` label and read the keyed data rows below it."""
    path = (binder / document).resolve()
    if not path.is_relative_to(binder.resolve()) or not path.is_file():
        raise FileNotFoundError(f"delivered file missing: {document}")
    title, values = _sheet_grid(path, sheet, True)
    _, flags = _sheet_grid(path, sheet, False)
    header_index = None
    for index, row in enumerate(values[:HEADER_SEARCH_ROWS]):
        labels = {str(v) for v in row if v is not None}
        if all(label in labels for label in required):
            header_index = index
            break
    if header_index is None:
        raise ValueError(f"header with {required} not found in {document}")
    header = [None if v is None else str(v) for v in values[header_index]]
    named = [(i, label) for i, label in enumerate(header) if label]
    if len({label for _, label in named}) != len(named):
        raise ValueError(f"duplicate column labels in {document}")
    period = ""
    if len(values) > 2 and values[2] and values[2][0] is not None:
        period = str(values[2][0])
    table = Table(
        document=document.replace("\\", "/"), sheet=title, period=period,
        header_row=header_index + 1, labels=[label for _, label in named], key_label=key_label,
    )
    key_pattern = re.compile(key_regex)
    key_column = next(i for i, label in named if label == key_label)
    for row_index in range(header_index + 1, len(values)):
        row_values = values[row_index]
        row_flags = flags[row_index] if row_index < len(flags) else []
        key = row_values[key_column] if key_column < len(row_values) else None
        if not isinstance(key, str) or not key_pattern.fullmatch(key):
            continue
        cells = {}
        for column, label in named:
            value = row_values[column] if column < len(row_values) else None
            is_formula = bool(row_flags[column]) if column < len(row_flags) else False
            cells[label] = Cell(value, f"{get_column_letter(column + 1)}{row_index + 1}", is_formula)
        row = Row(row_index + 1, cells)
        table.rows.append(row)
        table.by_key.setdefault(key, []).append(row)
        table.by_number[row.number] = row
    return table
