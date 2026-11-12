"""CR-02: how often another delivered record with the same key shows the gold value exactly.

The scan reads every worksheet of every ``.xlsx`` file of the delivered binder (all rows, not
only lineage-mapped ones).  A row "has the key" if any text cell contains the invoice number or
SKU as a token.  A row "shows the gold value" if any numeric cell equals it exactly (Decimal
equality, no tolerance).  This is a finding about binder redundancy, not something the pack
builder repairs.  Text files, CSV and Word files are not scanned.
"""

from __future__ import annotations

import re
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from openpyxl import load_workbook

from d4s2.delivered import is_number

KEY_TOKEN = re.compile(r"[A-Z]{2,5}-\d{3,6}")


class BinderIndex:
    """Token -> rows (document, sheet, row number, numeric cell values) for one delivered binder."""

    def __init__(self, binder: Path) -> None:
        self.rows_by_token: dict[str, list[tuple[str, str, int, list[Decimal]]]] = defaultdict(list)
        self.files_scanned = 0
        for path in sorted(binder.rglob("*.xlsx")):
            relative = path.relative_to(binder).as_posix()
            book = load_workbook(path, read_only=True, data_only=True, keep_links=False)
            try:
                for sheet in book.worksheets:
                    for number, row in enumerate(sheet.iter_rows(values_only=True), 1):
                        tokens: set[str] = set()
                        numbers: list[Decimal] = []
                        for value in row:
                            if isinstance(value, str):
                                tokens.update(KEY_TOKEN.findall(value))
                            elif is_number(value):
                                numbers.append(Decimal(str(value)))
                        if tokens and numbers:
                            entry = (relative, sheet.title, number, numbers)
                            for token in tokens:
                                self.rows_by_token[token].append(entry)
            finally:
                book.close()
            self.files_scanned += 1

    def hits(self, key: str, gold: str, target_row: tuple[str, str, int],
             operand_rows: set[tuple[str, str, int]]) -> dict[str, list[tuple[str, str]]]:
        """Rows with the key that show the gold value, split by the CR-02 definition."""
        expected = Decimal(gold)
        other, including_operand_records = [], []
        for document, sheet, number, numbers in self.rows_by_token.get(key, ()):
            if (document, sheet, number) == target_row or expected not in numbers:
                continue
            including_operand_records.append((document, sheet))
            if (document, sheet, number) not in operand_rows:
                other.append((document, sheet))
        return {"other": other, "including_operand_records": including_operand_records}
