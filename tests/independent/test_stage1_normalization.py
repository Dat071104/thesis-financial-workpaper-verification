"""Stage 1 expectations written from the partner guide, using handmade cases."""

from datetime import date
from decimal import Decimal

import pytest

from d4.extract.normalize import declared_scale, normalize_date, number, text


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (" Alpha ", "alpha"),
        ("ALPHA", "alpha"),
        ("alpha", "alpha"),
        (" A   B ", "a b"),
        (" A\tB ", "a b"),
        (" A\nB ", "a b"),
        ("  Accounts   Payable  ", "accounts payable"),
        ("Vendor 271", "vendor 271"),
        ("  YE 2026 ", "ye 2026"),
        ("Mixed CASE", "mixed case"),
        (" A  B  C ", "a b c"),
        ("", ""),
    ],
)
def test_text_normalization(raw, expected):
    assert text(raw) == expected


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("0", "0"),
        ("17", "17"),
        ("1,234", "1234"),
        ("1,234.50", "1234.50"),
        ("(1,234)", "-1234"),
        ("(1,234.50)", "-1234.50"),
        ("5%", "0.05"),
        ("0.5%", "0.005"),
        ("100%", "1"),
        (" 42 ", "42"),
        ("-7", "-7"),
        ("2.25", "2.25"),
        ("+3", "3"),
        ("0.00", "0"),
        (".5", "0.5"),
    ],
)
def test_number_normalization(raw, expected):
    assert Decimal(str(number(raw))) == Decimal(expected)


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (date(2026, 10, 27), "2026-10-27"),
        (date(2024, 2, 29), "2024-02-29"),
        (date(2025, 1, 1), "2025-01-01"),
        (date(2025, 12, 31), "2025-12-31"),
        (date(2000, 1, 1), "2000-01-01"),
    ],
)
def test_date_normalization(raw, expected):
    assert str(normalize_date(raw)) == expected


def test_scale_is_applied_only_when_header_declares_it():
    assert declared_scale("Amounts in thousands") == 1000
    assert declared_scale("Amounts") == 1
    assert Decimal(str(number("2", scale=declared_scale("Amounts in thousands")))) == 2000
    assert Decimal(str(number("2", scale=declared_scale("Amounts")))) == 2
