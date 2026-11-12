"""WORLD_RECEIPTS_DEV.csv: attempts_used / validation_status receipts beside Part A's manifest."""

from __future__ import annotations

import csv
from pathlib import Path

from d4s2.seeds import FORBIDDEN_RANGES, classify_seed
from d4s2.world_receipts import normalised_file_map_sha256, receipt_row

ROOT = Path(__file__).resolve().parents[2]


def _rows(name):
    with (ROOT / "build" / "spike" / name).open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def test_receipts_cover_the_same_20_binders_and_all_passed():
    manifest = {(r["industry"], r["seed"]) for r in _rows("WORLD_MANIFEST_DEV.csv")}
    receipts = _rows("WORLD_RECEIPTS_DEV.csv")
    assert {(r["industry"], r["seed"]) for r in receipts} == manifest and len(receipts) == 20
    for row in receipts:
        assert row["world_replay_identical"] == "True"
        assert row["generation_validation_status"] == row["pbc_validation_status"] == "passed"
        assert row["world_checks_status"] == "passed" and row["cash_feasible"] == "True"
        assert int(row["pbc_validation_failures"]) == 0
        assert 1 <= int(row["attempts_used"]) <= 32
        assert classify_seed(int(row["draw_seed"])) not in FORBIDDEN_RANGES
    manifest_counts = {(r["industry"], r["seed"]): r["artifact_count"] for r in _rows("WORLD_MANIFEST_DEV.csv")}
    assert all(manifest_counts[(r["industry"], r["seed"])] == r["delivered_artifact_count"] for r in receipts)


def test_normalised_file_map_hashes_recompute_for_all_20_retained_worlds():
    for row in _rows("WORLD_RECEIPTS_DEV.csv"):
        path = ROOT / "private" / f"{row['industry']}_{row['seed']}" / "sampled_world" / "pbc_file_map.json"
        assert normalised_file_map_sha256(path) == row["pbc_file_map_normalised_sha256"]


def test_replay_reproduces_a_multi_attempt_receipt_row():
    rows = [r for r in _rows("WORLD_RECEIPTS_DEV.csv") if int(r["attempts_used"]) > 1]
    assert rows, "expected at least one DEV world that FAB re-rolled"
    chosen = min(rows, key=lambda r: int(r["attempts_used"]))
    fresh = receipt_row(ROOT, chosen["industry"], int(chosen["seed"]))
    assert {k: str(v) for k, v in fresh.items()} == chosen
