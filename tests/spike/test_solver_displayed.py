"""Tests for d4s2.solver_displayed.

No reference answers exist for the 12 brief examples, so the expected values
below were HAND-COMPUTED from the displayed records (arithmetic shown in
comments).  The synthetic packs test behaviour: ambiguity, no-fit, near-identical
identifiers, identity contradictions, determinism and exactness.
"""

from __future__ import annotations

import json
import random
import subprocess
import sys
from pathlib import Path

import pytest

from d4s2 import solver_displayed as sd

EXAMPLES = Path(__file__).resolve().parents[2] / "build" / "spike" / "solver_brief_examples"
KEYS = ["pack_id", "status", "answer", "cited_records", "candidates"]

# name -> (status, answer, cited) ; arithmetic hand-computed from the displayed rows
HAND = {
    # RM-4752: r6 2503.9 + r7 2528.44 = 5032.34
    "aggregate_1": ("ANSWER", "5032.34", ["r6", "r7"]),
    # RM-3549: r1 5463.33 + r8 12019.32 = 17482.65
    "aggregate_2": ("ANSWER", "17482.65", ["r1", "r8"]),
    # INV-60211: 40 + 40 + 8.5 + 40 + 2.75 + 25.75 = 157 (r2 INV-60189 and r7 INV-60358 excluded)
    "aggregate_3": ("ANSWER", "157", ["r1", "r3", "r4", "r5", "r6", "r8"]),
    # INV-21277: 33 + 40 + 32.75 = 105.75
    "aggregate_4": ("ANSWER", "105.75", ["r1", "r3", "r7"]),
    # INV-39396: gross 2174.34 - disc 0 + freight 86.97 - rebate 0 + tax 153.52 = 2414.83
    "arithmetic_1": ("ANSWER", "2414.83", ["r3", "r4"]),
    # INV-54125: gross 3645.18 - 0 + freight 145.81 - 0 + tax 0 = 3790.99
    "arithmetic_2": ("ANSWER", "3790.99", ["r4", "r8"]),
    # INV-60121 staffing: gross and net 3050, no other charge displayed anywhere = 3050
    "arithmetic_3": ("ANSWER", "3050", ["r5", "r7"]),
    # INV-21156 staffing: 7162.5
    "arithmetic_4": ("ANSWER", "7162.5", ["r2", "r6"]),
    # INV-39118 -> only r7 links to it: 0.2
    "copy_1": ("ANSWER", "0.2", ["r7"]),
    # INV-54078 -> r7: 1.14
    "copy_2": ("ANSWER", "1.14", ["r7"]),
    # INV-60424 -> r4 (INV-60426 with rate 60 is a distractor): 120
    "copy_3": ("ANSWER", "120", ["r4"]),
    # INV-21574 -> r7: 120
    "copy_4": ("ANSWER", "120", ["r7"]),
}


def load(name):
    return json.loads((EXAMPLES / f"{name}.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("name", sorted(HAND))
def test_examples_hand_computed(name):
    pack = load(name)
    out = sd.solve_pack(pack)
    status, answer, cited = HAND[name]
    assert list(out) == KEYS
    assert out["pack_id"] == pack["pack_id"]
    assert out["status"] == status
    assert out["answer"] == answer
    assert out["cited_records"] == cited
    assert out["candidates"] == []


# ------------------------------------------------------------------ builders
HEAD = 'In the register "R" (For the year ended December 31, 2025), '
INV_TAIL = (" The invoice is to {c}, dated {d}, for: {g}. Using only the records provided, ")


def task_qty(inv, c="Acme Corp., Inc.", d="2025-06-28", g="Finished metal sheet B; ASTM A36"):
    return (HEAD + f"the Quantity on invoice {inv} is not shown." + INV_TAIL.format(c=c, d=d, g=g) +
            "report the quantity on this invoice, as a number in the unit of measure used in the records.")


def task_rate(inv, c="Acme Staffing, LLC", d="2025-12-03", g="contract staffing services"):
    return (HEAD + f"the Bill rate on invoice {inv} is not shown." + INV_TAIL.format(c=c, d=d, g=g) +
            "report the bill rate applied to this invoice, in US dollars per hour.")


def task_hours(inv, c="Acme Staffing, LLC", d="2025-09-30", g="contract staffing services"):
    return (HEAD + f"the Hours on invoice {inv} are not shown." + INV_TAIL.format(c=c, d=d, g=g) +
            "compute the total hours billed on this invoice as the sum of the billable hours of "
            "all approved time records for it.")


def task_total(inv, c="Acme Corp., Inc.", d="2025-11-22", g="Finished metal sheet B; ASTM A1011"):
    return (HEAD + f"the invoice Total for invoice {inv} is not shown." + INV_TAIL.format(c=c, d=d, g=g) +
            "compute the invoice Total in US dollars as gross amount minus discounts plus freight "
            "minus rebates plus tax.")


def task_sku(sku):
    return (HEAD + f"the Gross inventory for SKU {sku} is not shown. Using only the records provided, "
            "compute the gross inventory cost in US dollars for this SKU as the sum of the total "
            "cost of all of its inventory lots.")


def rec(rid, *fields, doc="Doc"):
    fs = []
    for label, value in fields:
        kind = "number" if isinstance(value, (int, float)) else "text"
        fs.append({"label": label, "value": str(value), "kind": kind})
    return {"record_id": rid, "document": doc, "sheet": doc, "fields": fs}


def pack(task, records, pid="PK-test"):
    return {"pack_id": pid, "task_text": task, "records": records}


def ship(rid, inv, qty, ref=None):
    return rec(rid, ("Quantity", qty), ("Invoice link", inv),
               ("Support reference", ref if ref is not None else f"Shp ({qty} tons)"),
               doc="Shipment")


# ------------------------------------------------------------------- ambiguity
def test_ambiguous_two_different_quantities_for_same_invoice():
    p = pack(task_qty("INV-100"), [ship("r1", "INV-100", "0.5"), ship("r2", "INV-100", "0.7"),
                                   ship("r3", "INV-101", "9")])
    out = sd.solve_pack(p)
    assert out["status"] == "AMBIGUOUS"
    assert out["answer"] is None
    assert out["candidates"] == ["0.5", "0.7"]
    assert out["cited_records"] == ["r1", "r2"]


def test_same_quantity_in_two_records_is_not_ambiguous():
    p = pack(task_qty("INV-100"), [ship("r1", "INV-100", "0.5"), ship("r2", "INV-100", "0.50")])
    out = sd.solve_pack(p)
    assert (out["status"], out["answer"], out["cited_records"]) == ("ANSWER", "0.5", ["r1", "r2"])


def test_quantity_disagreeing_with_support_reference_is_ambiguous():
    p = pack(task_qty("INV-100"), [ship("r1", "INV-100", "0.5", ref="Shp (0.6 tons)")])
    out = sd.solve_pack(p)
    assert out["status"] == "AMBIGUOUS" and out["candidates"] == ["0.5", "0.6"]


def test_conflicting_duplicate_lot_is_ambiguous():
    lot = lambda rid, v: rec(rid, ("SKU", "RM-1"), ("Lot / layer key", "L1"), ("Total", v))
    p = pack(task_sku("RM-1"), [lot("r1", 100), lot("r2", 120), rec("r3", ("SKU", "RM-1"),
                                                                  ("Lot / layer key", "L2"), ("Total", 5))])
    out = sd.solve_pack(p)
    assert out["status"] == "AMBIGUOUS" and out["candidates"] == ["105", "125"]


# ---------------------------------------------------------------------- no fit
def test_no_fit_when_no_record_names_the_invoice():
    p = pack(task_qty("INV-100"), [ship("r1", "INV-200", "1"), ship("r2", "INV-300", "2")])
    out = sd.solve_pack(p)
    assert (out["status"], out["answer"], out["cited_records"], out["candidates"]) == ("NO_FIT", None, [], [])


def test_no_fit_unknown_template():
    out = sd.solve_pack(pack("What is the capital of France?", [ship("r1", "INV-1", "1")]))
    assert out["status"] == "NO_FIT"


def test_no_fit_total_without_gross_amount():
    p = pack(task_total("INV-5"), [rec("r1", ("Customer", "Acme Corp., Inc."), ("Invoice", "INV-5"),
                                       ("Invoice date", "2025-11-22"), ("Taxes", 10), ("Discounts", 0),
                                       ("Freight", 0), doc="Sales")])
    assert sd.solve_pack(p)["status"] == "NO_FIT"


def test_no_fit_when_charge_column_exists_but_value_is_missing():
    # Taxes column is displayed for other invoices but blank for ours: cannot assume zero.
    ours = rec("r1", ("Customer", "Acme Corp., Inc."), ("Invoice", "INV-5"), ("Invoice date", "2025-11-22"),
               ("Discounts", 0), ("Freight", 0), doc="Sales")
    other = rec("r2", ("Customer", "Other"), ("Invoice", "INV-6"), ("Taxes", 3), doc="Sales")
    gross = rec("r3", ("Source Line ID", "Invoice line 1"), ("Invoice", "INV-5"), ("Gross", 100),
                ("Rebate", 0), doc="Rev")
    assert sd.solve_pack(pack(task_total("INV-5"), [ours, other, gross]))["status"] == "NO_FIT"


# ---------------------------------------------- near-identical identifier etc.
def test_near_identical_invoice_numbers_are_not_matched():
    recs = [ship("r1", "INV-12345", "1.1"), ship("r2", "INV-12354", "2.2"), ship("r3", "INV-1234", "3.3"),
            ship("r4", "INV-123450", "4.4"), ship("r5", "inv-12345 ", "1.1")]  # case/space variants DO match
    out = sd.solve_pack(pack(task_qty("INV-12345"), recs))
    assert (out["status"], out["answer"], out["cited_records"]) == ("ANSWER", "1.1", ["r1", "r5"])


def test_near_identical_sku_not_matched():
    mk = lambda rid, sku, lot, v: rec(rid, ("SKU", sku), ("Lot / layer key", lot), ("Total", v))
    p = pack(task_sku("RM-4752"), [mk("r1", "RM-4752", "L1", 10), mk("r2", "RM-4725", "L1", 1000),
                                   mk("r3", "RM-4752", "L2", "20.5"), mk("r4", "RM-47520", "L3", 7)])
    out = sd.solve_pack(p)
    assert (out["status"], out["answer"], out["cited_records"]) == ("ANSWER", "30.5", ["r1", "r3"])


def test_same_invoice_number_but_other_customer_is_excluded():
    good = rec("r1", ("Invoice", "INV-9"), ("Customer", "Acme Staffing, LLC"), ("Bill Rate", 120))
    bad = rec("r2", ("Invoice", "INV-9"), ("Customer", "Zed Staffing, LLC"), ("Bill Rate", 60))
    out = sd.solve_pack(pack(task_rate("INV-9"), [good, bad]))
    assert (out["status"], out["answer"], out["cited_records"]) == ("ANSWER", "120", ["r1"])


def test_hours_exclude_unapproved_and_other_invoices_and_dedupe_same_entry():
    t = lambda rid, inv, wk, h, st=None: rec(
        rid, ("Week Ending", wk), ("Invoice", inv), ("Customer", "Acme Staffing, LLC"),
        ("Assignment", "A1"), ("Worker", "W1"), ("Billable Hours", h), *([("Status", st)] if st else []))
    recs = [t("r1", "INV-7", "2025-09-05", "40", "Approved"), t("r2", "INV-7", "2025-09-12", "7.25", "Approved"),
            t("r3", "INV-7", "2025-09-19", "9", "Pending"), t("r4", "INV-8", "2025-09-05", "11", "Approved"),
            t("r5", "INV-7", "2025-09-05", "40", "Approved")]  # same entry listed twice: counted once
    out = sd.solve_pack(pack(task_hours("INV-7"), recs))
    assert (out["status"], out["answer"], out["cited_records"]) == ("ANSWER", "47.25", ["r1", "r2", "r5"])


def test_total_sums_distinct_revenue_lines_and_never_rounds():
    mkline = lambda rid, line, g: rec(rid, ("Source Line ID", line), ("Invoice", "INV-5"), ("Invoice Date", "2025-11-22"),
                                      ("Customer", "Acme Corp., Inc."), ("Gross", g), ("Rebate", 0), doc="Rev")
    sales = rec("r3", ("Customer", "Acme Corp., Inc."), ("Invoice", "INV-5"), ("Invoice date", "2025-11-22"),
                ("Taxes", "0.001"), ("Discounts", "0.1"), ("Freight", 2), doc="Sales")
    p = pack(task_total("INV-5"), [mkline("r1", "Invoice line 1", "10.005"), mkline("r2", "Invoice line 2", "0.2"), sales])
    out = sd.solve_pack(p)
    # (10.005 + 0.2) - 0.1 + 2 - 0 + 0.001 = 12.106  (exact, no rounding)
    assert (out["status"], out["answer"]) == ("ANSWER", "12.106")
    assert out["cited_records"] == ["r1", "r2", "r3"]


def test_exact_decimal_arithmetic():
    mk = lambda rid, lot, v: rec(rid, ("SKU", "S"), ("Lot / layer key", lot), ("Total", v))
    out = sd.solve_pack(pack(task_sku("S"), [mk("r1", "a", "0.1"), mk("r2", "b", "0.2")]))
    assert out["answer"] == "0.3"


# ----------------------------------------------------------------- determinism
def test_determinism_repeat_and_record_order_independence():
    for name in sorted(HAND):
        p = load(name)
        first = sd.solve_pack(p)
        assert sd.solve_pack(p) == first
        shuffled = dict(p)
        recs = list(p["records"])
        random.Random(12345).shuffle(recs)  # test-only RNG, fixed seed
        shuffled["records"] = recs
        again = sd.solve_pack(shuffled)
        assert again["status"] == first["status"] and again["answer"] == first["answer"]
        assert again["cited_records"] == first["cited_records"]


def test_cli_writes_one_line_per_pack_and_is_byte_identical(tmp_path):
    out1, out2 = tmp_path / "a.jsonl", tmp_path / "b.jsonl"
    for out in (out1, out2):
        assert sd.main(["--packs", str(EXAMPLES), "--out", str(out)]) == 0
    assert out1.read_bytes() == out2.read_bytes()
    lines = out1.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 12
    parsed = [json.loads(x) for x in lines]
    assert all(list(o) == KEYS for o in parsed)
    assert {o["pack_id"]: o["answer"] for o in parsed} == {
        load(n)["pack_id"]: HAND[n][1] for n in HAND}


def test_cli_via_python_dash_m(tmp_path):
    out = tmp_path / "o.jsonl"
    src = Path(sd.__file__).resolve().parents[1]
    r = subprocess.run([sys.executable, "-m", "d4s2.solver_displayed", "--packs", str(EXAMPLES), "--out", str(out)],
                       env={"PYTHONPATH": str(src), "PYTHONUTF8": "1", "SYSTEMROOT": "C:\\Windows"},
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert len(out.read_text(encoding="utf-8").splitlines()) == 12
