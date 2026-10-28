"""Stage 4 patch checks on generated workbooks; the original must stay intact."""

import hashlib
import shutil

import pytest
from openpyxl import Workbook, load_workbook

from d4.align.core import Block, Change
from d4.patch.apply import apply_blocks
from d4.workbook.io import read


def _sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _book(path, value):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Data"
    sheet["A1"] = "Account"
    sheet["B1"] = "Balance"
    sheet["A2"] = "Acme"
    sheet["B2"] = value
    workbook.save(path)


class CopyRecalculator:
    """A local file-copy adapter for non-formula patch decisions."""

    def recalc(self, source, destination):
        shutil.copyfile(source, destination)
        return read(destination)


class BrokenRecalculator(CopyRecalculator):
    """Simulate a recalculation that introduces a new formula error."""

    def __init__(self, error):
        self.error = error

    def recalc(self, source, destination):
        shutil.copyfile(source, destination)
        workbook = load_workbook(destination)
        workbook["Data"]["B2"] = self.error
        workbook.save(destination)
        return read(destination)


class OutsideChangeRecalculator(CopyRecalculator):
    def recalc(self, source, destination):
        shutil.copyfile(source, destination)
        workbook = load_workbook(destination)
        workbook["Data"]["C2"] = "unexpected change"
        workbook.save(destination)
        return read(destination)


def test_repair_writes_new_workbook_and_preserves_original_hash(tmp_path):
    base = tmp_path / "W0.xlsx"
    fresh = tmp_path / "fresh.xlsx"
    output = tmp_path / "repaired.xlsx"
    _book(base, 10)
    _book(fresh, 20)
    original_hash = _sha256(base)
    block = Block(
        "pai-repair",
        [Change("Data", "B2", "B2", 10, 20, None, None, "0.00", "Acme")],
        labels=("Acme",),
    )

    outcomes, failures = apply_blocks(base, fresh, [block], {block.id: "REPAIR"}, output, CopyRecalculator())

    assert outcomes[block.id] == "REPAIR"
    assert not failures
    assert _sha256(base) == original_hash
    assert load_workbook(base)["Data"]["B2"].value == 10
    assert load_workbook(output)["Data"]["B2"].value == 20


@pytest.mark.parametrize("error", ["#REF!", "#VALUE!"])
def test_new_formula_error_rolls_back_block_and_preserves_w0(tmp_path, error):
    base = tmp_path / "W0.xlsx"
    fresh = tmp_path / "fresh.xlsx"
    output = tmp_path / "repaired.xlsx"
    _book(base, 10)
    _book(fresh, 20)
    original_hash = _sha256(base)
    block = Block(
        "pai-broken-repair",
        [Change("Data", "B2", "B2", 10, 20, None, None, "0.00", "Acme")],
        labels=("Acme",),
    )

    outcomes, failures = apply_blocks(base, fresh, [block], {block.id: "REPAIR"}, output, BrokenRecalculator(error))

    assert outcomes[block.id] == "UNRESOLVED"
    assert "PATCH_FAIL" in failures[block.id]
    assert _sha256(base) == original_hash
    assert load_workbook(output)["Data"]["B2"].value == 10


def test_change_outside_repair_block_is_rolled_back(tmp_path):
    base = tmp_path / "W0.xlsx"
    fresh = tmp_path / "fresh.xlsx"
    output = tmp_path / "repaired.xlsx"
    _book(base, 10)
    _book(fresh, 20)
    original_hash = _sha256(base)
    block = Block(
        "pai-outside-change",
        [Change("Data", "B2", "B2", 10, 20, None, None, "0.00", "Acme")],
    )

    outcomes, failures = apply_blocks(base, fresh, [block], {block.id: "REPAIR"}, output, OutsideChangeRecalculator())

    assert outcomes[block.id] == "UNRESOLVED"
    assert "PATCH_FAIL" in failures[block.id]
    assert _sha256(base) == original_hash
    assert load_workbook(output)["Data"]["B2"].value == 10
    assert load_workbook(output)["Data"]["C2"].value is None
