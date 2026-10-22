"""Shared, conservative value normalization; no implicit unit inference."""
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
import math
import re

def text(value):
    return ' '.join(str('' if value is None else value).split()).casefold()

def decimals(fmt, default=2):
    fmt = str(fmt).split(';')[0]
    fmt = re.sub(r'"[^"]*"|\\.', '', fmt)
    match = re.search(r'\.([0#?]+)', fmt)
    if match:
        return len(match.group(1))
    return 0 if re.search(r'[0#]', fmt) else default

def number(value, percent=False, scale=1):
    if isinstance(value, bool) or value is None or isinstance(value, (date, datetime)):
        return None
    raw = str(value).strip()
    if not raw:
        return None
    negative = raw.startswith('(') and raw.endswith(')')
    if negative:
        raw = raw[1:-1].strip()
    explicit_percent = raw.endswith('%')
    if explicit_percent:
        raw = raw[:-1].strip()
    raw = raw.replace(',', '').replace('\u2212', '-').strip()
    raw = re.sub(r'^[\$\u00a3\u20ac]\s*', '', raw)
    if not re.fullmatch(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[Ee][+-]?\d+)?', raw):
        return None
    try:
        result = Decimal(raw)
    except InvalidOperation:
        return None
    if not result.is_finite():
        return None
    if negative:
        result = -result
    if explicit_percent:
        result /= 100
    # Numeric Excel percent values are already fractions. A bare string 0.05 is too.
    return result * Decimal(str(scale))

def normalize_date(value):
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if not isinstance(value, str):
        return None
    for fmt in ('%Y-%m-%d', '%Y/%m/%d', '%m/%d/%Y', '%d-%b-%Y'):
        try:
            return datetime.strptime(value.strip(), fmt).date().isoformat()
        except ValueError:
            pass
    return None

def equivalent(a, b, fmt='General', default=2, scale_a=1, scale_b=1):
    da, db = normalize_date(a), normalize_date(b)
    if da is not None or db is not None:
        return da is not None and da == db
    na, nb = number(a, '%' in fmt, scale_a), number(b, '%' in fmt, scale_b)
    if na is not None and nb is not None:
        tolerance = Decimal('0.5') * Decimal(10) ** (-decimals(fmt, default))
        if '%' in fmt:
            tolerance /= 100
        return abs(na - nb) <= tolerance * Decimal(str(scale_a))
    return text(a) == text(b)

def declared_scale(header):
    normalized = text(header)
    return 1000 if re.search(r'\bin thousands\b|\b000s\b', normalized) else 1
