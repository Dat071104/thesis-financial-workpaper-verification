"""W3 packs: masking (CR-01), keys (CR-02), numeric rule (CR-03), tags (CR-04), leakage, determinism."""

from __future__ import annotations

import copy
import csv
import hashlib
import json
from decimal import Decimal
from pathlib import Path

import pytest

from d4s2.pack_checks import contains_number, leakage_problems, verify_pack, vocabulary
from d4s2.pack_run import payload_text, run
from d4s2.packs import K, REASONS, BinderContext, displays
from d4s2.part_a import DEV_SEEDS, INDUSTRIES

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def built_twice():
    first = run(ROOT, write=False)
    second = run(ROOT, write=False)
    return first, second


@pytest.fixture(scope="module")
def contexts():
    return {(i, s): BinderContext(ROOT, i, s) for i in INDUSTRIES for s in DEV_SEEDS}


def test_numeric_rule_exact_equality_and_cents_rounding():
    assert displays(72.5, "72.50") == (True, False)  # trailing zeros are not a difference
    assert displays(40.0, "40") == (True, False)
    assert displays(21656.21, "21656.21212121212121212121212") == (True, True)  # manufacturing Price shown in cents
    assert displays(21656.22, "21656.21212121212121212121212") == (False, False)
    assert displays(21656.2, "21656.21212121212121212121212") == (True, True)  # the rule allows any shorter display
    assert displays(21656.3, "21656.21212121212121212121212") == (False, False)  # but only the half-up rounding
    assert displays(0.33, "0.34") == (False, False)  # same number of decimals: no rounding clause
    assert displays("0.33", "0.33") == (False, False)  # a text cell never shows a number
    assert displays(None, "1") == (False, False)


def test_contains_number_is_a_standalone_token_test():
    assert contains_number("the total is 9432.50 dollars", "9432.50")
    assert contains_number("the total is 9432.5 dollars", "9432.50")
    assert contains_number("quantity 1 only", "1")
    assert contains_number("the answer is 140.50.", "140.50")  # sentence-final period
    assert contains_number("hours 8, then 9", "8")
    assert not contains_number("rate 12.5 per hour", "5")
    assert not contains_number("rate 12.5 per hour", "12")
    assert not contains_number("invoice INV-35811 dated 2024-11-15", "1")
    assert not contains_number("period 12/26/2025", "26")
    assert not contains_number("amount 19432.50", "9432.50")


def test_every_built_pack_obeys_masking_key_and_size_rules(built_twice, contexts):
    built = built_twice[0]["built"]
    assert len(built) > 200
    for result in built:
        payload, gold = result["payload"], result["gold"]
        ctx = contexts[(gold["industry"], gold["seed"])]
        assert verify_pack(ctx.tables, payload, gold) == []
        assert len(payload["records"]) == K
        roles = [r["role"] for r in gold["records"]]
        true_count = roles.count("true")
        assert true_count + roles.count("distractor") == K
        if gold["family"] == "COPY":
            assert true_count == 1
        elif gold["family"] == "AGGREGATE":
            assert 2 <= true_count <= 6
        else:
            assert true_count == 2
        # CR-02: only true records share the target key; every distractor has another key
        assert all(r["key"] == gold["key"] for r in gold["records"] if r["role"] == "true")
        assert all(r["key"] != gold["key"] for r in gold["records"] if r["role"] == "distractor")
        # a distractor uses the same column set as a true record of the same document
        by_table: dict[str, set[tuple[str, ...]]] = {}
        for r in gold["records"]:
            by_table.setdefault(r["table"], set()).add(tuple(r["shown_labels"]))
        assert all(len(shapes) == 1 for shapes in by_table.values())


def test_masking_checker_catches_deliberate_leaks(built_twice, contexts):
    built = built_twice[0]["built"]
    staffing_aggregate = next(r for r in built if r["family"] == "AGGREGATE" and r["industry"] == "staffing_services")
    gold = staffing_aggregate["gold"]
    tables = contexts[(gold["industry"], gold["seed"])].tables
    clean = staffing_aggregate["payload"]
    assert verify_pack(tables, clean, gold) == []

    leaked = copy.deepcopy(clean)  # a masked numeric column (Regular Hours) appears in a record
    leaked["records"][0]["fields"].append({"label": "Regular Hours", "value": "40", "kind": "number"})
    assert any("masked column" in p for p in verify_pack(tables, leaked, gold))

    extra_numeric = copy.deepcopy(clean)  # a number in a column that is not a declared operand
    extra_numeric["records"][0]["fields"][0]["kind"] = "number"
    assert any("not a declared operand" in p for p in verify_pack(tables, extra_numeric, gold))

    with_answer = copy.deepcopy(clean)  # the answer in the task text
    with_answer["task_text"] += f" The answer is {gold['gold_value']}."
    assert any("task text contains the gold value" in p for p in verify_pack(tables, with_answer, gold))

    shared_key = copy.deepcopy(gold)  # a distractor that shares the target key
    next(r for r in shared_key["records"] if r["role"] == "distractor")["key"] = gold["key"]
    assert any("shares the target key" in p for p in verify_pack(tables, clean, shared_key))

    target_row = copy.deepcopy(gold)  # a COPY/AGGREGATE pack holding a record from the target row
    victim = next(r for r in target_row["records"] if r["role"] == "distractor")
    target_row["target"].update(document=victim["document"], sheet=victim["sheet"], row=victim["row"])
    assert any("holds a record from the target row" in p for p in verify_pack(tables, clean, target_row))


def test_arithmetic_target_row_shows_only_identifiers_and_declared_components():
    """Example ARITHMETIC packs (manufacturing and staffing): the target row hides Total, Quantity/Hours, Price/Rate."""
    root = ROOT / "spike_out" / "packs" / "examples"
    gold_rows = [json.loads(line) for line in (ROOT / "private" / "PACK_GOLD_EXAMPLES.jsonl").read_text(encoding="utf-8").splitlines()]
    arithmetic = [g for g in gold_rows if g["family"] == "ARITHMETIC"]
    assert {g["industry"] for g in arithmetic} == set(INDUSTRIES)
    for gold in arithmetic:
        payload = json.loads((root / f"{gold['pack_id']}.json").read_text(encoding="utf-8"))
        target_meta = next(r for r in gold["records"] if (r["document"], r["sheet"], r["row"]) ==
                           (gold["target"]["document"], gold["target"]["sheet"], gold["target"]["row"]))
        record = next(r for r in payload["records"] if r["record_id"] == target_meta["record_id"])
        labels = {f["label"] for f in record["fields"]}
        assert not labels & {"Total", "Quantity", "Price", "Hours", "Bill rate", "Tax rate"}
        numeric = {f["label"] for f in record["fields"] if f["kind"] == "number"}
        assert numeric <= ({"Discounts", "Freight", "Taxes"} if gold["industry"] == "manufacturing" else set())


def test_packs_are_deterministic_and_match_the_committed_hashes(built_twice):
    first, second = built_twice
    texts_first = {r["pack_id"]: payload_text(r["payload"]) for r in first["built"]}
    texts_second = {r["pack_id"]: payload_text(r["payload"]) for r in second["built"]}
    assert texts_first == texts_second
    with (ROOT / "build" / "spike" / "PACKS_DEV_HASHES.csv").open("r", encoding="utf-8", newline="") as stream:
        committed = {row["pack_id"]: row["payload_sha256"] for row in csv.DictReader(stream)}
    assert committed == {pid: hashlib.sha256(text.encode("utf-8")).hexdigest() for pid, text in texts_first.items()}
    assert len(texts_first) == len(first["built"]), "pack ids collide"


def test_every_kept_cell_is_a_pack_or_a_counted_unmapped_cell(built_twice):
    result = built_twice[0]
    kept = [json.loads(line) for line in (ROOT / "private" / "PART_B_TARGETS_DEV.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(kept) == len(result["built"]) + len(result["unmapped"]) == 357
    covered = {(r["industry"], r["seed"], r["family"], r["target_cell"]) for r in result["built"] + result["unmapped"]}
    assert covered == {(k["industry"], k["seed"], k["family"], k["target_cell"]) for k in kept}
    assert {r["reason"] for r in result["unmapped"]} <= set(REASONS)
    funnel = json.loads((ROOT / "build" / "spike" / "PACK_FUNNEL_DEV.json").read_text(encoding="utf-8"))["cells"]
    for key, counts in funnel.items():
        industry, family = key.split("|")
        built_n = sum(1 for r in result["built"] if (r["industry"], r["family"]) == (industry, family))
        unmapped_n = sum(1 for r in result["unmapped"] if (r["industry"], r["family"]) == (industry, family))
        assert (counts["built"], counts["unmapped"]) == (built_n, unmapped_n)


def test_degenerate_tag_follows_the_world_components_and_only_arithmetic(built_twice):
    for result in built_twice[0]["built"]:
        gold = result["gold"]
        components = {op["field"]: Decimal(op["value"]) for op in gold["world"]["operands"]}
        if gold["family"] != "ARITHMETIC":
            assert gold["tag"] is None
            continue
        zero = all(components[f] == 0 for f in ("discount_amount", "freight_amount", "rebate_amount", "tax_amount"))
        assert (gold["tag"] == "ARITHMETIC_DEGENERATE") == zero


def test_no_answer_store_identifier_field_name_or_path_in_any_pack(built_twice):
    vocab = {}
    for result in built_twice[0]["built"]:
        gold = result["gold"]
        key = (gold["industry"], gold["seed"])
        if key not in vocab:
            vocab[key] = vocabulary(ROOT / "private" / f"{key[0]}_{key[1]}" / "sampled_world" / "sampled_world.json")
        identifiers, names = vocab[key]
        own = {gold["world"]["record_id"], *(op["record_id"] for op in gold["world"]["operands"])}
        text = payload_text(result["payload"])
        assert leakage_problems(text, identifiers | own, names) == []
        assert gold["pack_id"] in text and gold["target_cell"] not in text.replace(gold["pack_id"], "")


def test_example_payloads_for_the_solver_brief_are_payload_only_and_not_dev_packs():
    examples = sorted((ROOT / "build" / "spike" / "solver_brief_examples").glob("*.json"))
    assert len(examples) == 12
    dev_ids = set((ROOT / "spike_out" / "packs" / "dev" / "INDEX.txt").read_text(encoding="utf-8").split())
    names = {p.stem.rsplit("_", 1)[0] for p in examples}
    assert names == {"copy", "aggregate", "arithmetic"}
    for path in examples:
        payload = json.loads(path.read_text(encoding="utf-8"))
        assert set(payload) == {"pack_id", "task_text", "records"}
        assert payload["pack_id"] not in dev_ids
        assert len(payload["records"]) == K
        assert all(set(r) == {"record_id", "document", "sheet", "fields"} for r in payload["records"])


def test_solver_brief_contains_only_the_allowed_material():
    brief = (ROOT / "build" / "spike" / "SOLVER_BRIEF.md").read_text(encoding="utf-8")
    lowered = brief.lower()
    for word in ("operand", "distractor", "gold", "lineage", "cell_map", "pbc_", "sampled_world", "private",
                 "world", "mask", "unmapped", "shortcut", "degenerate", "true record", "answer store"):
        assert word not in lowered, word
    for name in ("unit_price", "billable_hours", "gross_amount", "extended_cost", "ending_gross_cost", "net_amount",
                 "customer_invoice_line", "staffing_time_entry", "inventory_lot_balance"):
        assert name not in brief
    # the six task-text templates in the brief are the ones the builder uses
    from d4s2.packs import TEMPLATES
    for template in TEMPLATES.values():
        assert template.replace("\n", " ") in brief
