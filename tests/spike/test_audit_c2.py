"""C2: audit classification, frozen solver, human-audit export, pack statistics."""

from __future__ import annotations

import csv
import hashlib
import html
import json
import math
import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

from d4s2.audit import RUNS, audit_run, classify, label_for_families, read_jsonl, summarise
from d4s2.human_audit import PER_STRATUM, STRATA
from d4s2.pack_checks import contains_number, leakage_problems, vocabulary

ROOT = Path(__file__).resolve().parents[2]
SOLVER_SHA = "dbf1c88b97600f8ec2037a3531eaa2436f4c17d7fd6726d01b1986d67a46ad86"


def _gold(required_ids=("r1",), optional_ids=(), distractors=("r2", "r3")):
    records = [{"record_id": r, "role": "true", "operand_labels": ["Total"]} for r in required_ids]
    records += [{"record_id": r, "role": "true", "operand_labels": []} for r in optional_ids]
    records += [{"record_id": r, "role": "distractor", "operand_labels": ["Total"]} for r in distractors]
    return {"gold_value": "140.50", "records": records}


def _answer(value="140.5", cited=("r1",), status="ANSWER", candidates=()):
    return {"pack_id": "PK-x", "status": status, "answer": value if status == "ANSWER" else None,
            "cited_records": list(cited), "candidates": list(candidates)}


def test_classification_follows_solvability_rules():
    gold = _gold(required_ids=("r1", "r4"), optional_ids=("r5",), distractors=("r2", "r3"))
    ok = classify(gold, _answer("140.50", ("r1", "r4")))
    assert ok["class"] == "SOLVED_MATCH"
    assert classify(gold, _answer("140.5", ("r1", "r4", "r5")))["class"] == "SOLVED_MATCH"  # optional true record may be cited
    wrong = classify(gold, _answer("141", ("r1", "r4")))
    assert (wrong["class"], wrong["sub"]) == ("SOLVED_MISMATCH", "value wrong")
    missing = classify(gold, _answer("140.5", ("r1",)))
    assert (missing["class"], missing["sub"], missing["missing"]) == ("SOLVED_MISMATCH", "value correct, citation set differs", ["r4"])
    distractor = classify(gold, _answer("140.5", ("r1", "r4", "r2")))
    assert (distractor["class"], distractor["cited_distractors"]) == ("SOLVED_MISMATCH", ["r2"])
    assert classify(gold, _answer("140.5", ("r1", "r4", "r9")))["cited_unknown"] == ["r9"]
    assert classify(gold, _answer(status="AMBIGUOUS", candidates=("1", "2")))["class"] == "AMBIGUOUS"
    assert classify(gold, _answer(status="NO_FIT"))["class"] == "NO_FIT"
    assert classify(gold, None)["class"] == "SOLVER_ERROR"
    assert classify(gold, {"status": "ANSWER", "answer": "n/a", "cited_records": []})["class"] == "SOLVER_ERROR"
    assert classify(gold, {"status": "MAYBE"})["class"] == "SOLVER_ERROR"


def test_label_rule():
    assert [label_for_families(n) for n in (0, 1, 2, 3, 4)] == ["F-GOLD", "NARROW", "NARROW", "PASS", "PASS"]


def test_solver_is_the_frozen_file_and_audit_matches_the_committed_summary():
    assert hashlib.sha256((ROOT / "src" / "d4s2" / "solver_displayed.py").read_bytes()).hexdigest() == SOLVER_SHA
    committed = json.loads((ROOT / "build" / "spike" / "SOLVABILITY.json").read_text(encoding="utf-8"))
    assert committed["solver_sha256"] == SOLVER_SHA
    for run in RUNS:
        audited = audit_run(ROOT, run)
        assert summarise(audited) == committed["runs"][run]
        built = len(audited["results"])
        assert built == len((ROOT / "spike_out" / "packs" / RUNS[run] / "INDEX.txt").read_text(encoding="utf-8").split())
        assert built + len(audited["unmapped"]) == {"PRIMARY": 357, "SECONDARY_CR06": 357, "SECONDARY_CONFIRM": 338}[run]
        assert all(r["class"] in ("SOLVED_MATCH", "SOLVED_MISMATCH", "AMBIGUOUS", "NO_FIT", "SOLVER_ERROR") for r in audited["results"])


def test_primary_label_uses_only_primary_and_excludes_degenerate_cells():
    committed = json.loads((ROOT / "build" / "spike" / "SOLVABILITY.json").read_text(encoding="utf-8"))["runs"]
    primary = committed["PRIMARY"]
    assert primary["families_at_or_above_bar"] == sorted(primary["families_at_or_above_bar"])
    for family, count in primary["family_matches_excluding_degenerate"].items():
        rows = [r for r in read_jsonl(ROOT / "private" / "AUDIT_RESULTS_DEV.jsonl")
                if r["family"] == family and r["class"] == "SOLVED_MATCH" and r["tag"] is None]
        assert len(rows) == count
    assert label_for_families(len(primary["families_at_or_above_bar"])) in ("NARROW", "F-GOLD", "PASS")


def _items():
    text = (ROOT / "spike_out" / "HUMAN_AUDIT_150" / "ITEMS.html").read_text(encoding="utf-8")
    parts = re.split(r'<section class="item" id="item-(\d+)">', text)
    return text, {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def _key():
    with (ROOT / "private" / "HUMAN_AUDIT_150_KEY.csv").open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def test_human_audit_key_is_stratified_primary_first_and_sealed():
    key = _key()
    assert len(key) == 150 and len({r["pack_id"] for r in key}) == 150
    assert Counter((r["industry"], r["family"]) for r in key) == {s: PER_STRATUM for s in STRATA}
    primary_matches = Counter((r["industry"], r["family"]) for r in read_jsonl(ROOT / "private" / "AUDIT_RESULTS_DEV.jsonl")
                              if r["class"] == "SOLVED_MATCH" and r["tag"] is None)
    for stratum in STRATA:
        tags = {r["run_tag"] for r in key if (r["industry"], r["family"]) == stratum}
        assert tags == ({"PRIMARY"} if primary_matches[stratum] >= PER_STRATUM else {"CR06_ONLY"}), stratum
    assert not (ROOT / "spike_out" / "HUMAN_AUDIT_150" / "HUMAN_AUDIT_150_KEY.csv").exists()
    assert sorted(p.name for p in (ROOT / "spike_out" / "HUMAN_AUDIT_150").iterdir()) == ["ITEMS.html"]


def test_items_html_holds_task_and_pack_only_no_gold_tag_family_path_or_world_name():
    text, items = _items()
    key = _key()
    assert sorted(items) == list(range(1, 151))
    for word in ("COPY", "AGGREGATE", "ARITHMETIC", "PRIMARY", "CR06", "SOLVED", "DEGENERATE", "PK-", "gold", "Gold"):
        assert word not in text, word
    identifiers: set[str] = set()
    names: set[str] = set()
    seen_binders = set()
    for row in key:
        label = "dev" if row["run_tag"] == "PRIMARY" else "dev_cr06"
        payload = json.loads((ROOT / "spike_out" / "packs" / label / f"{row['pack_id']}.json").read_text(encoding="utf-8"))
        block = html.unescape(re.sub(r"<[^>]+>", " ", items[int(row["item"])]))
        assert payload["task_text"] in block
        assert not contains_number(payload["task_text"], row["gold_value"])
        displayed = {Decimal(f["value"]) for r in payload["records"] for f in r["fields"] if f["kind"] == "number"}
        if contains_number(block, row["gold_value"]):  # a gold value may appear only as a displayed record value
            assert Decimal(row["gold_value"]) in displayed
        binder = (row["industry"], row["seed"])
        if binder not in seen_binders:
            seen_binders.add(binder)
            ids, cols = vocabulary(ROOT / "private" / f"{row['industry']}_{row['seed']}" / "sampled_world" / "sampled_world.json")
            identifiers |= ids
            names |= cols
    assert leakage_problems(text, identifiers, names) == []


def test_pack_statistics_recompute_from_the_payload_files():
    stats = json.loads((ROOT / "build" / "spike" / "PACK_STATS.json").read_text(encoding="utf-8"))
    for run, label in (("PRIMARY (original selection)", "dev"), ("CR-06 selection", "dev_cr06")):
        sizes = sorted(len(p.read_text(encoding="utf-8")) for p in (ROOT / "spike_out" / "packs" / label).glob("PK-*.json"))
        recorded = stats[run]["ALL"]["characters_file"]
        assert recorded["n"] == len(sizes) and recorded["max"] == sizes[-1]
        assert recorded["p95"] == sizes[math.ceil(0.95 * len(sizes)) - 1]
        assert abs(recorded["mean"] - sum(sizes) / len(sizes)) < 0.1
