"""CR-06: value-blind fiscal-year scope for structural eligibility.

A target is in scope only if its invoice date (for manufacturing inventory SKUs: the register
period) falls inside the audited fiscal year stated in the register's period label, for example
"For the year ended December 31, 2025".  The rule reads only the displayed date and the displayed
period label.  It never looks at operand records, values, or the outcome of the display check.
"""

from __future__ import annotations

import re
from datetime import date, datetime, timedelta
from typing import Any

PERIOD = re.compile(r"year ended\s+([A-Za-z]+)\s+(\d{1,2}),\s+(\d{4})")
MONTHS = {name: number for number, name in enumerate(
    ("january", "february", "march", "april", "may", "june", "july", "august",
     "september", "october", "november", "december"), 1)}


def fiscal_window(period_label: str) -> tuple[date, date] | None:
    """``(first day, last day)`` of the fiscal year named by a "year ended ..." label, or ``None``."""
    found = PERIOD.search(period_label or "")
    if not found or found.group(1).lower() not in MONTHS:
        return None
    end = date(int(found.group(3)), MONTHS[found.group(1).lower()], int(found.group(2)))
    try:
        previous = end.replace(year=end.year - 1)
    except ValueError:  # 29 February
        previous = end.replace(year=end.year - 1, day=28)
    return previous + timedelta(days=1), end


def as_date(value: Any) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}.*", value):
        return date.fromisoformat(value[:10])
    raise ValueError(f"not a date: {value!r}")


def invoice_in_scope(invoice_date: Any, period_label: str) -> bool:
    window = fiscal_window(period_label)
    if window is None:
        raise ValueError(f"register period label states no fiscal year: {period_label!r}")
    return window[0] <= as_date(invoice_date) <= window[1]


def register_period_in_scope(period_label: str) -> bool:
    """Inventory registers cover one period; in scope when that period is a stated fiscal year."""
    return fiscal_window(period_label) is not None
