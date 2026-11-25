"""Part E planning, public/private split, fake run, and scorer contracts."""

import json
from collections import Counter
from pathlib import Path

import pytest

from d4s2.part_a import sha256_file
from d4s2.part_e_runner import run
from d4s2.part_e_scorer import classify, score
from d4s2.part_e_trial import QUOTAS, select

ROOT = Path(__file__).resolve().parents[2]


def test_capacity_cr06_capped_matches_dev_funnel():
    """Replaces the retired run-1 capacity test (original-selection basis, superseded by E-3 CR-06 final;
    it also needed the run-1 held-out log kept on the run-1 tag). Q5 capacity: part_e_capacity_r2."""
    result = json.loads((ROOT / "build/spike/CAPACITY_CR06.json").read_text(encoding="utf-8"))
    capped = {scope: {i: f["usable_per_binder"]["mean"] for i, f in result["scopes"][scope]["forecast_capped"].items()}
              for scope in ("cr06", "original")}
    # first-six capped yield = nondegenerate SOLVED_MATCH packs of part_d_dev_r2/pack_funnel.csv / 10 binders
    assert capped == {"cr06": {"manufacturing": 15.2, "staffing_services": 12},
                      "original": {"manufacturing": 11.7, "staffing_services": 6}}
    assert result["binders"] == 20
    assert all(f["binders_with_6_usable"] == "10/10"
               for s in result["scopes"].values() for f in s["forecast_capped"].values())


def test_trial_selection_is_cr06_and_public_payload_has_no_gold():
    chosen = select(ROOT)
    assert len(chosen) == 100
    assert Counter((r["industry"], r["family"]) for r in chosen) == QUOTAS
    assert all(r["class"] == "SOLVED_MATCH" and r["tag"] is None
               and r["run"] == "SECONDARY_CR06" for r in chosen)
    public = [json.loads(line) for line in (ROOT / "spike_out/part_e/public_packs.jsonl").read_text(encoding="utf-8").splitlines()]
    manifest = json.loads((ROOT / "build/spike/trial/TRIAL_MANIFEST.json").read_text(encoding="utf-8"))
    assert len(public) == 100
    assert manifest["selection"] == "CR-06 nondegenerate SOLVED_MATCH only"
    assert manifest["packs"] == 100
    assert sha256_file(ROOT / "spike_out/part_e/public_packs.jsonl") == manifest["public_packs_sha256"]
    assert all(set(row) == {"trial_id", "pack"} for row in public)
    assert all(set(row["pack"]) == {"pack_id", "task_text", "records"} for row in public)
    assert all(set(item) == {"trial_id", "pack_id", "industry", "family", "seed", "pack_sha256"}
               for item in manifest["items"])
    for row, item in zip(public, manifest["items"], strict=True):
        assert row["trial_id"] == item["trial_id"]
        assert row["pack"]["pack_id"] == item["pack_id"]
        pack_path = ROOT / "spike_out/packs/dev_cr06" / f"{item['pack_id']}.json"
        assert sha256_file(pack_path) == item["pack_sha256"]
        assert row["pack"] == json.loads(pack_path.read_text(encoding="utf-8"))

    def keys(value):
        if isinstance(value, dict):
            return set(value) | {key for item in value.values() for key in keys(item)}
        if isinstance(value, list):
            return {key for item in value for key in keys(item)}
        return set()

    forbidden = {"gold", "gold_value", "required_records", "answer", "cited_records"}
    assert not keys(public) & forbidden
    assert not keys(manifest) & forbidden


def test_scorer_distinguishes_value_citation_and_format_errors():
    gold = {"gold_value": "10.00", "required_records": ["r1", "r2"]}
    known = {"r1", "r2", "r3"}
    answer = {"status": "ANSWER", "value": "10", "cited_records": ["r1", "r2"]}
    assert classify(json.dumps(answer), gold, known) == "CORRECT_VALUE_AND_CITATION"
    wrong_cite = {**answer, "cited_records": ["r1", "r3"]}
    assert classify(json.dumps(wrong_cite), gold, known) == "CORRECT_VALUE_WRONG_CITATION"
    wrong_value = {**answer, "value": "11"}
    assert classify(json.dumps(wrong_value), gold, known) == "WRONG_VALUE"
    assert classify("not json", gold, known) == "INVALID_OUTPUT"
    assert classify(None, gold, known) == "INVALID_OUTPUT"
    assert classify('{"status":"ANSWER","value":"10"}', gold, known) == "INVALID_OUTPUT"
    assert classify('{"status":"ANSWER","value":"1e1","cited_records":["r1"]}', gold, known) == "INVALID_OUTPUT"
    assert classify('{"status":"ANSWER","value":"10","cited_records":["unknown"]}', gold, known) == "INVALID_OUTPUT"
    assert classify('{"status":"ANSWER","value":"10","value":"11","cited_records":["r1"]}', gold, known) == "INVALID_OUTPUT"
    assert classify('{"status":"ABSTAIN","value":null,"cited_records":[]}', gold, known) == "ABSTAIN"


def test_fake_run_makes_no_live_call_and_scores_all_items(tmp_path, monkeypatch):
    def no_network(*args, **kwargs):
        raise AssertionError("fake mode must not call transport")
    monkeypatch.setattr("d4s2.part_e_runner._live_call", no_network)
    output = tmp_path / "fake"
    test_ledger = tmp_path / "fake_ledger.jsonl"
    summary = run(ROOT, output, ledger_path=test_ledger)
    assert summary["mode"] == "fake" and summary["completed_calls"] == 200
    assert summary["reserved_usd"] == "0"
    result = score(ROOT, output / "responses.jsonl")
    assert result["mode"] == "fake"
    assert result["denominator_calls"] == 200 and result["usable_wrong_drafts"] == 0
    assert all(row["ABSTAIN"] == 100 for key, row in result["by_model_and_stratum"].items()
               if key in ("preparer_a", "preparer_b"))


def test_fake_mode_refuses_pilot_ledger(tmp_path):
    with pytest.raises(ValueError, match="separate ledger"):
        run(ROOT, tmp_path / "fake_default")
    with pytest.raises(ValueError, match="separate ledger"):
        run(ROOT, tmp_path / "fake_explicit", ledger_path=ROOT / "spike_out/part_e/ledger.jsonl")
    assert not (tmp_path / "fake_default").exists()
    assert not (tmp_path / "fake_explicit").exists()


def test_paid_mode_requires_separate_go_before_any_call(tmp_path, monkeypatch):
    def no_network(*args, **kwargs):
        raise AssertionError("paid mode must stop before transport")
    monkeypatch.setattr("d4s2.part_e_runner._live_call", no_network)
    with pytest.raises(ValueError, match="separate GO"):
        run(ROOT, tmp_path / "live", live=True, paid_go=False,
            ledger_path=tmp_path / "go_ledger.jsonl")
    assert not (tmp_path / "live").exists()


def test_live_reservation_cap_stops_before_transport(tmp_path, monkeypatch):
    config = json.loads((ROOT / "build/spike/trial/TRIAL_CONFIG.template.json").read_text(encoding="utf-8"))
    config["spend_cap_usd"] = "0.00000001"
    for model in config["models"]:
        model["input_usd_per_million"] = "100"
        model["output_usd_per_million"] = "100"
    monkeypatch.setattr("d4s2.part_e_runner._config", lambda root, live, path: config)
    monkeypatch.setattr("d4s2.part_e_runner._gate_passed", lambda root: True)
    monkeypatch.setattr("d4s2.part_e_runner._live_call",
                        lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("transport called")))
    summary = run(ROOT, tmp_path / "capped", live=True, paid_go=True,
                  ledger_path=tmp_path / "capped_ledger.jsonl")
    assert summary["cap_stopped"] and summary["completed_calls"] == 0
