"""CR-06 scope rule and selection, CONFIRM pool, generation log (CR-07), Part A/B file integrity."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from collections import Counter
from datetime import date, datetime
from pathlib import Path

import pytest

from d4s2.confirm_pool import CONFIRM_PER_INDUSTRY, CONFIRM_START, failure_rates
from d4s2.exact_answers import FAMILIES, PER_BINDER_FAMILY_CAP
from d4s2.mappable_pool import full_pool_candidates
from d4s2.pack_run import payload_text, run
from d4s2.packs import BinderContext
from d4s2.part_a import INDUSTRIES
from d4s2.scope import fiscal_window, invoice_in_scope, register_period_in_scope
from d4s2.seeds import RANGES, classify_seed
from d4s2.selection import in_scope, manifest_binders, select

ROOT = Path(__file__).resolve().parents[2]
LABEL = "For the year ended December 31, 2025"


def _read(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def test_fiscal_window_parses_the_period_label_and_scope_has_inclusive_boundaries():
    assert fiscal_window(LABEL) == (date(2025, 1, 1), date(2025, 12, 31))
    assert fiscal_window("For the year ended June 30, 2024") == (date(2023, 7, 1), date(2024, 6, 30))
    assert fiscal_window("For the year ended February 29, 2024") == (date(2023, 3, 1), date(2024, 2, 29))
    assert fiscal_window("As of December 31, 2025") is None
    for inside in (date(2025, 1, 1), datetime(2025, 12, 31, 0, 0), "2025-06-15"):
        assert invoice_in_scope(inside, LABEL)
    for outside in (date(2024, 12, 31), datetime(2026, 1, 1), "2024-11-15"):
        assert not invoice_in_scope(outside, LABEL)
    assert register_period_in_scope(LABEL) and not register_period_in_scope("As of December 31, 2025")
    with pytest.raises(ValueError):
        invoice_in_scope(date(2025, 6, 1), "As of December 31, 2025")


def test_scope_rule_is_value_blind_it_reads_only_the_displayed_register():
    """in_scope must work with a context that holds nothing but the invoice register and rollforward."""
    full = BinderContext(ROOT, "manufacturing", 7_100_010)

    class Minimal:
        industry, seed = "manufacturing", 7_100_010
        tables = {"INV": full.tables["INV"], "ROLL": full.tables["ROLL"]}

    candidates = full_pool_candidates(ROOT, "manufacturing", 7_100_010)
    assert all(in_scope(Minimal, c) == in_scope(full, c) for c in candidates)
    flags = {in_scope(full, c) for c in candidates if c["family"] == "COPY"}
    assert flags == {True, False}  # the scope really splits the register


def test_original_rule_reproduces_part_b_and_cr06_is_the_first_six_in_scope():
    part_b = [json.loads(line) for line in (ROOT / "private" / "PART_B_TARGETS_DEV.jsonl").read_text(encoding="utf-8").splitlines()]
    original: set[tuple] = set()
    counts: Counter = Counter()
    for industry, seed in manifest_binders(ROOT, "WORLD_MANIFEST_DEV.csv"):
        ctx = BinderContext(ROOT, industry, seed)
        original |= {(industry, seed, c["family"], c["target_cell"]) for c in select(ROOT, ctx, scoped=False)}
        chosen = select(ROOT, ctx, scoped=True)
        pool = full_pool_candidates(ROOT, industry, seed)
        for family in FAMILIES:
            eligible_in_scope = [c["target_cell"] for c in pool if c["family"] == family and in_scope(ctx, c)]
            picked = [c for c in chosen if c["family"] == family]
            assert [c["target_cell"] for c in picked] == eligible_in_scope[:PER_BINDER_FAMILY_CAP]
            assert all(in_scope(ctx, c) for c in picked)
            counts[(industry, family)] += len(picked)
    assert original == {(c["industry"], c["seed"], c["family"], c["target_cell"]) for c in part_b}
    assert counts == {("manufacturing", "COPY"): 60, ("manufacturing", "AGGREGATE"): 57, ("manufacturing", "ARITHMETIC"): 60,
                      ("staffing_services", "COPY"): 60, ("staffing_services", "AGGREGATE"): 60,
                      ("staffing_services", "ARITHMETIC"): 60}


def test_cr06_dev_packs_are_deterministic_and_match_the_committed_hashes():
    result = run(ROOT, write=False, selection="cr06")
    assert len(result["built"]) == 357 and result["unmapped"] == []
    committed = {row["pack_id"]: row["payload_sha256"] for row in _read(ROOT / "build" / "spike" / "PACKS_DEV_CR06_HASHES.csv")}
    rebuilt = {r["pack_id"]: hashlib.sha256(payload_text(r["payload"]).encode("utf-8")).hexdigest() for r in result["built"]}
    assert committed == rebuilt


def test_confirm_pool_is_ten_per_industry_in_the_dev_range_and_untouched_before_cr06():
    rows = _read(ROOT / "build" / "spike" / "WORLD_MANIFEST_CONFIRM.csv")
    assert Counter(r["industry"] for r in rows) == {i: CONFIRM_PER_INDUSTRY for i in INDUSTRIES}
    dev = {(r["industry"], r["seed"]) for r in _read(ROOT / "build" / "spike" / "WORLD_MANIFEST_DEV.csv")}
    low, high = RANGES["held_out"]
    for row in rows:
        seed = int(row["seed"])
        assert classify_seed(seed) == "dev" and seed >= CONFIRM_START
        assert (row["industry"], row["seed"]) not in dev
        assert not low <= seed <= high


def test_generation_log_counts_failures_and_logs_replacements_cr07():
    log = _read(ROOT / "build" / "spike" / "GENERATION_LOG.csv")
    failed = [r for r in log if r["outcome"] == "failed"]
    assert {(r["pool"], r["industry"], r["seed"]) for r in failed} == {
        ("EXAMPLE", "staffing_services", "7100101"), ("CONFIRM", "manufacturing", "7100024")}
    assert all(r["reason"] and r["replaced_by_seed"] for r in failed)
    for r in failed:  # the replacement is a seed of the same pool that was generated successfully
        replacement = [x for x in log if (x["industry"], x["seed"], x["pool"]) == (r["industry"], r["replaced_by_seed"], r["pool"])]
        assert len(replacement) == 1 and replacement[0]["outcome"] == "ok"
    # 27/54 before the C2 build; ba34a3c appended 10 C2 seeds per industry (all ok) -> 37/74.
    assert sum(r["pool"] == "C2" and r["outcome"] == "ok" for r in log) == 20
    assert failure_rates(log) == {"manufacturing": (1, 37), "staffing_services": (1, 37)}
    assert len({(r["industry"], r["seed"]) for r in log}) == 74
    for r in failed:  # a failed seed has no retained world and no delivered binder
        assert not (ROOT / "private" / f"{r['industry']}_{r['seed']}").exists()
        assert not (ROOT / "spike_out" / "dev" / f"{r['industry']}_{r['seed']}").exists()
    evidence = (ROOT / "build" / "spike" / "STOCK_FAILURE_STAFFING_7100101.txt").read_text(encoding="utf-8")
    assert "staffing_services 7100101: STOCK FAILED" in evidence and "manufacturing 7100024: STOCK FAILED" in evidence


def test_confirm_report_matches_the_pre_declared_criterion():
    spike = ROOT / "build" / "spike"
    pool = json.loads((spike / "MAPPABLE_POOL_CONFIRM.json").read_text(encoding="utf-8"))
    cells = list(pool["cells"].values())
    expected = {
        "in_scope_value_mismatches": sum(c["in_scope_reasons"].get("OPERAND_VALUE_MISMATCH", 0)
                                         + c["in_scope_reasons"].get("OPERAND_COUNT_MISMATCH", 0) for c in cells),
        "in_scope_exactness_failed": sum(c["in_scope_exactness_failed"] for c in cells),
        "in_scope_display_failures": sum(c["in_scope_unmapped"] for c in cells),
    }
    assert {k: pool["criterion"][k] for k in expected} == expected
    assert pool["criterion"]["confirmed"] == (not any(expected.values()))
    report = json.loads((spike / "CONFIRM_POOL_CR06.json").read_text(encoding="utf-8"))
    assert report["criterion"] == pool["criterion"]
    assert sum(c["eligible"] for c in cells) > 15000 and pool["binders"] == 20


def _git_show(commit: str, path: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), "show", f"{commit}:{path}"], capture_output=True, check=True).stdout


def _normalised(data: bytes) -> str:
    return data.decode("utf-8").replace("\r\n", "\n")


def test_pai_part_a_and_b_result_files_are_unchanged_except_for_the_marked_appended_block():
    for name in ("PART_A_RESULT.md", "WORLD_MANIFEST_DEV.csv"):
        assert _normalised((ROOT / "build" / "spike" / name).read_bytes()) == _normalised(_git_show("3023c53", f"build/spike/{name}"))
    assert (ROOT / "build" / "spike" / "LINEAGE_INVENTORY_DEV.csv").read_bytes() == _git_show("3023c53", "build/spike/LINEAGE_INVENTORY_DEV.csv")
    original = _normalised(_git_show("3023c53", "build/spike/COVERAGE.md"))
    current = _normalised((ROOT / "build" / "spike" / "COVERAGE.md").read_bytes())
    assert current.startswith(original.rstrip("\n"))
    assert current.count("BEGIN BUILDER ADDITION") == 1
