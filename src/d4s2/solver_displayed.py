"""Deterministic, stdlib-only solver for one evidence pack ("displayed" solver).

Reads a pack (task text + eight displayed records) and returns one of
ANSWER / AMBIGUOUS / NO_FIT, exactly as described in the solver brief.

Design principles
-----------------
* The task text is parsed against the six fixed templates; the requested item
  (invoice or SKU) is identified from the identifiers in the task text only.
* A record belongs to the requested item only if its displayed identifier
  (invoice number / SKU) equals the task identifier EXACTLY (after case,
  whitespace, Unicode-dash normalisation).  Near-identical identifiers
  (INV-54123 vs INV-54125) never match.
* A record that carries the right identifier but displays a customer, an
  invoice date or a goods description that contradicts the task text is
  excluded (it describes a different invoice that merely shares a number).
* Every figure is a ``decimal.Decimal`` computed in a context that traps any
  rounding, so a result is exact or the run fails loudly.  The answer is never
  rounded; only trailing zeros of the decimal string are dropped.
* Each quantity to be summed is organised in "slots" (one slot per distinct
  physical item: a lot, a weekly time entry, a revenue line, an invoice-level
  charge).  A slot holds the distinct values that the pack displays for it.
  If every combination of slot values yields the same total the result is an
  ANSWER; if different totals are supported the result is AMBIGUOUS (the
  distinct totals are the candidates); if nothing supports a total, NO_FIT.
* No network, no model, no randomness, no reads other than the pack files
  named on the command line.

CLI:  python -m d4s2.solver_displayed --packs <dir-or-file> --out <file.jsonl>
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from decimal import Context, Decimal, Inexact, Rounded
from pathlib import Path

# --------------------------------------------------------------------------
# Exact arithmetic
# --------------------------------------------------------------------------

# Any operation that would have to round raises instead of silently rounding.
_CTX = Context(prec=120, traps=[Inexact, Rounded])
_NUMBER_RE = re.compile(r"^[+-]?\d+(\.\d+)?$")


class Unsolvable(Exception):
    """The records displayed for the item cannot support an exact answer."""


def parse_number(text: str) -> Decimal:
    """Strict parse of the brief's number format (dot, no thousands separator)."""
    t = text.strip()
    if not _NUMBER_RE.match(t):
        raise Unsolvable(f"unparseable number {text!r}")
    return Decimal(t)


def fmt(d: Decimal) -> str:
    """Decimal string, no exponent, no trailing zeros, never rounded."""
    s = format(d, "f")
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    if s in ("", "-0", "+0", "-"):
        s = "0"
    return s


# --------------------------------------------------------------------------
# Normalisation
# --------------------------------------------------------------------------

_DASHES = dict.fromkeys(map(ord, "‐‑‒–—−"), "-")


def norm_id(text: str) -> str:
    """Identifier normalisation: case, whitespace and dash glyphs only."""
    t = unicodedata.normalize("NFKC", text).translate(_DASHES)
    return re.sub(r"\s+", "", t).casefold()


def norm_text(text: str) -> str:
    """Free-text normalisation: case, punctuation and whitespace."""
    t = unicodedata.normalize("NFKC", text).casefold()
    return re.sub(r"[\W_]+", " ", t).strip()


def norm_label(text: str) -> str:
    return norm_text(text)


# --------------------------------------------------------------------------
# Synonym table (built from the brief and the 12 examples only)
#
# Role -> ordered tuple of normalised column labels (first listed wins when a
# record displays more than one).  Labels are matched after norm_label(), so
# "Goods/services" and "Goods / Services" are the same label.  Only EXACT
# label equality is used: "Customer PO" is not "Customer".
# --------------------------------------------------------------------------
SYNONYMS: dict[str, tuple[str, ...]] = {
    # --- identifiers -----------------------------------------------------
    # "Invoice" (time records, sales register, revenue detail), "Invoice link"
    # (shipment evidence: the column that links a shipment to an invoice, copy_*),
    # "Staffing invoice number" (staffing revenue detail, arithmetic_3/4).
    "invoice": ("invoice", "invoice number", "invoice no", "invoice id",
                "invoice link", "staffing invoice number"),
    # Line identifiers.  "Source Line ID" (goods revenue detail: "Invoice line
    # 0417") distinguishes the lines of one invoice; "Staffing invoice-line ID"
    # (staffing revenue detail) holds the invoice number itself.
    "line_id": ("source line id", "staffing invoice line id"),
    "sku": ("sku",),                                   # inventory listing, aggregate_1/2
    "lot_key": ("lot layer key",),                     # "Lot / layer key"
    # --- identity cross-checks --------------------------------------------
    "customer": ("customer", "customer name"),         # task states the customer
    "invoice_date": ("invoice date",),                 # task states the invoice date
    # "Goods/services" (sales register, goods revenue detail) and "Staffing
    # service description" carry the task's "for: {description}" text.
    "description": ("goods services", "staffing service description", "description"),
    # --- figures ----------------------------------------------------------
    "quantity": ("quantity", "qty"),                   # shipment evidence, copy_1/2
    "bill_rate": ("bill rate", "billing rate"),        # time records, copy_3/4
    "hours": ("billable hours",),                      # brief: "billable hours of all approved time records"
    "status": ("approval status", "status"),           # brief: only "approved" time records count
    "week": ("week ending",),                          # time-entry key (with worker, assignment)
    "worker": ("worker",),
    "assignment": ("assignment",),
    # Lot cost: the inventory listing shows it as "Total" (aggregate_1/2); "Total
    # cost" is the same quantity named as in the task text.
    "lot_cost": ("total cost", "total"),
    # Invoice-total components (task: gross - discounts + freight - rebates + tax).
    # "Staffing gross and net amount": staffing revenue detail shows ONE amount that
    # is both gross and net, i.e. the gross amount (arithmetic_3/4).
    "gross": ("gross", "gross amount", "staffing gross and net amount"),
    "discount": ("discounts", "discount"),
    "freight": ("freight",),
    "rebate": ("rebate", "rebates"),
    "tax": ("taxes", "tax"),
}
_SYN_NORM = {role: tuple(norm_label(x) for x in labels) for role, labels in SYNONYMS.items()}

# Status values that mean "approved".  Anything else (draft, pending,
# rejected, unapproved, unknown) is NOT approved, because the task asks for
# approved time records only and we never guess.
_APPROVED_VALUES = {"approved", "yes", "y", "true", "1"}


# --------------------------------------------------------------------------
# Task templates
# --------------------------------------------------------------------------

_HEAD = r'In the register "(?P<register>.+?)" \((?P<period>.+?)\), '
_INV_TAIL = (r" The invoice is to (?P<customer>.+?), dated (?P<date>\d{4}-\d{2}-\d{2}), "
             r"for: (?P<description>.+)\.")
_TEMPLATES: tuple[tuple[str, str], ...] = (
    ("quantity", _HEAD + r"the Quantity on invoice (?P<invoice>\S+) is not shown\." + _INV_TAIL +
     r" Using only the records provided, report the quantity on this invoice, "
     r"as a number in the unit of measure used in the records\."),
    ("total", _HEAD + r"the invoice Total for invoice (?P<invoice>\S+) is not shown\." + _INV_TAIL +
     r" Using only the records provided, compute the invoice Total in US dollars as "
     r"gross amount minus discounts plus freight minus rebates plus tax\."),
    ("gross_inventory", _HEAD + r"the Gross inventory for SKU (?P<sku>\S+) is not shown\."
     r" Using only the records provided, compute the gross inventory cost in US dollars "
     r"for this SKU as the sum of the total cost of all of its inventory lots\."),
    ("bill_rate", _HEAD + r"the Bill rate on invoice (?P<invoice>\S+) is not shown\." + _INV_TAIL +
     r" Using only the records provided, report the bill rate applied to this invoice, "
     r"in US dollars per hour\."),
    ("hours", _HEAD + r"the Hours on invoice (?P<invoice>\S+) are not shown\." + _INV_TAIL +
     r" Using only the records provided, compute the total hours billed on this invoice "
     r"as the sum of the billable hours of all approved time records for it\."),
)
_COMPILED = tuple((name, re.compile(rx, re.DOTALL)) for name, rx in _TEMPLATES)


def parse_task(text: str) -> dict | None:
    t = re.sub(r"\s+", " ", unicodedata.normalize("NFKC", str(text))).strip()
    for kind, rx in _COMPILED:
        m = rx.fullmatch(t)
        if m:
            d = m.groupdict()
            d["kind"] = kind
            return d
    return None


# --------------------------------------------------------------------------
# Records
# --------------------------------------------------------------------------

def _rid_key(rid: str):
    m = re.fullmatch(r"r(\d+)", rid)
    return (0, int(m.group(1)), rid) if m else (1, 0, rid)


class Rec:
    def __init__(self, raw: dict):
        self.rid = str(raw.get("record_id", ""))
        self.document = str(raw.get("document", ""))
        self.sheet = str(raw.get("sheet", ""))
        self.fields: list[tuple[str, str, str]] = []  # (label_norm, value, kind)
        for f in raw.get("fields", []) or []:
            if not isinstance(f, dict):
                continue
            self.fields.append((norm_label(str(f.get("label", ""))),
                                "" if f.get("value") is None else str(f.get("value")),
                                str(f.get("kind", "text"))))

    def labels(self) -> set[str]:
        return {lab for lab, _, _ in self.fields}

    def has_column(self, role: str) -> bool:
        return any(s in self.labels() for s in _SYN_NORM[role])

    def first(self, role: str) -> str | None:
        """Displayed value for a role (first synonym with a non-empty value)."""
        for syn in _SYN_NORM[role]:
            for lab, val, kind in self.fields:
                if lab == syn and kind != "empty" and val.strip():
                    return val.strip()
        return None

    def raw_label_value(self, label: str) -> str | None:
        for lab, val, kind in self.fields:
            if lab == norm_label(label) and kind != "empty" and val.strip():
                return val.strip()
        return None


# --------------------------------------------------------------------------
# Item matching
# --------------------------------------------------------------------------

def match_invoice(rec: Rec, task: dict) -> str:
    """'ok' (belongs to the invoice), 'excluded' (same number, contradicting
    identifiers) or 'none' (not this invoice)."""
    inv = rec.first("invoice")
    if inv is not None:
        if norm_id(inv) != norm_id(task["invoice"]):
            return "none"
    else:
        line = rec.first("line_id")
        if line is None or norm_id(line) != norm_id(task["invoice"]):
            return "none"
    cust = rec.first("customer")
    if cust is not None and norm_text(cust) != norm_text(task["customer"]):
        return "excluded"
    date = rec.first("invoice_date")
    if date is not None and date.strip() != task["date"]:
        return "excluded"
    desc = rec.first("description")
    if desc is not None and norm_text(desc) != norm_text(task["description"]):
        return "excluded"
    return "ok"


def match_sku(rec: Rec, task: dict) -> str:
    sku = rec.first("sku")
    if sku is None or norm_id(sku) != norm_id(task["sku"]):
        return "none"
    return "ok"


# --------------------------------------------------------------------------
# Slots
# --------------------------------------------------------------------------

class Slots:
    """Ordered collection of slots; each slot has a sign and {value: [rids]}."""

    def __init__(self):
        self._slots: dict[tuple, dict] = {}

    def add(self, key: tuple, value: Decimal, rid: str, sign: int = 1):
        s = self._slots.setdefault(key, {"sign": sign, "alts": {}})
        s["alts"].setdefault(value, [])
        if rid and rid not in s["alts"][value]:
            s["alts"][value].append(rid)

    def add_zero(self, key: tuple, sign: int = 1):
        self._slots.setdefault(key, {"sign": sign, "alts": {}})["alts"].setdefault(Decimal(0), [])

    def has_prefix(self, prefix: str) -> bool:
        return any(k[0] == prefix for k in self._slots)

    def resolve(self, extra_cited=()) -> tuple[str, list[Decimal], set[str]]:
        if not self._slots:
            return "NO_FIT", [], set()
        sums = {Decimal(0)}
        cited: set[str] = set(extra_cited)
        for key in sorted(self._slots, key=repr):
            slot = self._slots[key]
            new = set()
            for base in sums:
                for v in slot["alts"]:
                    new.add(_CTX.add(base, v if slot["sign"] > 0 else _CTX.minus(v)))
            sums = new
            for rids in slot["alts"].values():
                cited.update(rids)
        totals = sorted(sums)
        if len(totals) == 1:
            return "ANSWER", totals, cited
        return "AMBIGUOUS", totals, cited


def _result(pack_id, status, totals=(), cited=()):
    ordered = sorted(cited, key=_rid_key)
    if status == "ANSWER":
        return {"pack_id": pack_id, "status": "ANSWER", "answer": fmt(totals[0]),
                "cited_records": ordered, "candidates": []}
    if status == "AMBIGUOUS":
        return {"pack_id": pack_id, "status": "AMBIGUOUS", "answer": None,
                "cited_records": ordered, "candidates": [fmt(t) for t in totals]}
    return {"pack_id": pack_id, "status": "NO_FIT", "answer": None,
            "cited_records": [], "candidates": []}


# --------------------------------------------------------------------------
# Per-template solvers
# --------------------------------------------------------------------------

_SUPPORT_REF_RE = re.compile(r"\((-?\d+(?:\.\d+)?)\s+[A-Za-z][A-Za-z ./]*\)")


def _solve_copy(recs, task, role):
    """Report a single displayed figure (quantity / bill rate)."""
    values: dict[Decimal, list[str]] = {}
    for r in recs:
        if match_invoice(r, task) != "ok":
            continue
        raw = r.first(role)
        if raw is None:
            continue
        vals = [parse_number(raw)]
        if role == "quantity":
            # Shipment evidence repeats the quantity and unit in a support
            # reference "(0.2 tons)".  If that disagrees with the Quantity
            # column the record supports two answers.
            ref = r.raw_label_value("Support reference")
            if ref:
                m = _SUPPORT_REF_RE.search(ref)
                if m:
                    vals.append(Decimal(m.group(1)))
        for v in vals:
            values.setdefault(v, [])
            if r.rid not in values[v]:
                values[v].append(r.rid)
    if not values:
        return "NO_FIT", [], set()
    cited = {rid for rids in values.values() for rid in rids}
    totals = sorted(values)
    return ("ANSWER" if len(totals) == 1 else "AMBIGUOUS"), totals, cited


def _solve_hours(recs, task):
    slots = Slots()
    for r in recs:
        if match_invoice(r, task) != "ok":
            continue
        raw = r.first("hours")
        if raw is None:
            continue
        status = r.first("status")
        if status is not None and norm_text(status) not in _APPROVED_VALUES:
            continue                                   # not an approved record
        parts = (r.first("week"), r.first("assignment"), r.first("worker"))
        key = (("e",) + tuple(norm_text(p) for p in parts) if all(parts) else ("r", r.rid))
        slots.add(key, parse_number(raw), r.rid)
    return slots.resolve()


def _solve_inventory(recs, task):
    slots = Slots()
    for r in recs:
        if match_sku(r, task) != "ok":
            continue
        raw = r.first("lot_cost")
        if raw is None:
            continue
        lot = r.first("lot_key")
        key = ("lot", norm_id(lot)) if lot is not None else ("r", r.rid)
        slots.add(key, parse_number(raw), r.rid)
    return slots.resolve()


def _solve_total(recs, task, pack_recs):
    matched = [r for r in recs if match_invoice(r, task) == "ok"]
    slots = Slots()
    contributors: set[str] = set()
    comp_sign = {"gross": 1, "discount": -1, "freight": 1, "rebate": -1, "tax": 1}
    line_keyed = {"gross", "rebate"}   # revenue lines: one slot per distinct line id
    for comp, sign in comp_sign.items():
        for r in matched:
            raw = r.first(comp)
            if raw is None:
                continue
            line = r.first("line_id") if comp in line_keyed else None
            key = (comp, norm_id(line) if line is not None else "")
            slots.add(key, parse_number(raw), r.rid, sign)
            contributors.add(r.rid)
    if not slots.has_prefix("gross"):
        return "NO_FIT", [], set()           # without the gross amount nothing is computable
    for comp, sign in comp_sign.items():
        if slots.has_prefix(comp):
            continue
        # The component is not displayed for this invoice.  It may be treated as
        # zero only if no record anywhere in the pack carries a column for it
        # (the pack then shows no such charge at all, e.g. staffing invoices);
        # if a column exists but the invoice's value is missing or blank we
        # cannot know it and must not guess.
        if any(r.has_column(comp) for r in pack_recs):
            return "NO_FIT", [], set()
        slots.add_zero((comp, ""), sign)
    # Cite what the answer relies on: every record contributing a figure, plus
    # the invoice-header rows (they display the customer / description that
    # identify the invoice in the task text).
    header = {r.rid for r in matched if r.first("customer") or r.first("description")}
    return slots.resolve(extra_cited=contributors | header)


# --------------------------------------------------------------------------
# Public API
# --------------------------------------------------------------------------

def solve_pack(pack: dict) -> dict:
    pack_id = str(pack.get("pack_id", "")) if isinstance(pack, dict) else ""
    try:
        task = parse_task(pack.get("task_text", ""))
        if task is None:
            return _result(pack_id, "NO_FIT")
        recs = [Rec(r) for r in (pack.get("records") or []) if isinstance(r, dict)]
        kind = task["kind"]
        if kind == "quantity":
            res = _solve_copy(recs, task, "quantity")
        elif kind == "bill_rate":
            res = _solve_copy(recs, task, "bill_rate")
        elif kind == "hours":
            res = _solve_hours(recs, task)
        elif kind == "gross_inventory":
            res = _solve_inventory(recs, task)
        elif kind == "total":
            res = _solve_total(recs, task, recs)
        else:  # pragma: no cover
            res = ("NO_FIT", [], set())
        status, totals, cited = res
        return _result(pack_id, status, totals, cited)
    except Unsolvable:
        return _result(pack_id, "NO_FIT")


def _iter_pack_files(path: Path):
    if path.is_file():
        yield path
    else:
        yield from sorted(path.glob("*.json"), key=lambda p: p.name)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Deterministic displayed-record solver.")
    ap.add_argument("--packs", required=True, help="directory of pack .json files (or one file)")
    ap.add_argument("--out", required=True, help="output .jsonl file")
    args = ap.parse_args(argv)
    lines = []
    for p in _iter_pack_files(Path(args.packs)):
        try:
            pack = json.loads(p.read_text(encoding="utf-8"))
            out = solve_pack(pack)
            if not out["pack_id"]:
                out["pack_id"] = p.stem
        except (OSError, ValueError):
            out = _result(p.stem, "NO_FIT")
        lines.append(json.dumps(out, ensure_ascii=False, sort_keys=False))
    Path(args.out).write_text("".join(line + "\n" for line in lines), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
