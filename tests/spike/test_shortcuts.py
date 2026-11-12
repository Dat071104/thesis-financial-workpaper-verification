"""CR-02 shortcut scan: key match, exact numeric equality, and the two exclusion definitions."""

from __future__ import annotations

from decimal import Decimal

from openpyxl import Workbook

from d4s2.shortcuts import BinderIndex


def _binder(tmp_path):
    book = Workbook()
    sheet = book.active
    sheet.title = "Register"
    sheet.append(["Invoice", "Hours", "Rate", "Total"])
    sheet.append(["INV-12345", 72.5, 80, 5800])          # row 2: the target row
    sheet.append(["INV-12345", 5800, None, None])         # row 3: another record with the key, shows the gold value
    sheet.append(["INV-99999", 5800, 1, 2])               # row 4: other key, same number: never a hit
    sheet.append(["Invoice INV-12345 memo", 5800.004, 1, 2])  # row 5: key inside text, number not equal
    sheet.append(["INV-12345", 5800.0, 3, 4])             # row 6: key, equal value (declared operand record below)
    other = book.create_sheet("Other")
    other.append(["note INV-12345", 5800])                # a second worksheet is scanned too
    (tmp_path / "pbc_package").mkdir()
    book.save(tmp_path / "pbc_package" / "file.xlsx")
    return tmp_path


def test_hits_follow_the_two_definitions(tmp_path):
    index = BinderIndex(_binder(tmp_path))
    target = ("pbc_package/file.xlsx", "Register", 2)
    operand = {("pbc_package/file.xlsx", "Register", 6)}
    found = index.hits("INV-12345", "5800.00", target, operand)
    # target row is never a hit; row 5 differs by 0.004 (no tolerance); row 4 has another key
    assert sorted(found["including_operand_records"]) == [
        ("pbc_package/file.xlsx", "Other"), ("pbc_package/file.xlsx", "Register"), ("pbc_package/file.xlsx", "Register")]
    # excluding the declared operand record leaves rows 3 and the other worksheet
    assert sorted(found["other"]) == [("pbc_package/file.xlsx", "Other"), ("pbc_package/file.xlsx", "Register")]
    assert index.hits("INV-12345", "5800.01", target, operand) == {"other": [], "including_operand_records": []}
    assert index.hits("INV-00000", "5800", target, operand) == {"other": [], "including_operand_records": []}
    assert Decimal("5800.00") == Decimal("5800")
