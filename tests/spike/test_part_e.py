"""Part E planning, public/private split, fake run, and scorer contracts."""

import json
from pathlib import Path

import pytest

from d4s2.part_e_capacity import calculate
from d4s2.part_e_runner import run
from d4s2.part_e_scorer import classify, score
from d4s2.part_e_trial import QUOTAS, select

ROOT = Path(__file__).resolve().parents[2]


def test_capacity_uses_primary_nondegenerate_matches_and_separate_cr06():
    result = calculate(ROOT)
    primary = result["primary"]["summary"]
    cr06 = result["secondary_cr06"]["summary"]
    assert sum(r["total_usable"] for r in primary.values()) == 177
    assert primary["manufacturing"]["family"]["ARITHMETIC"]["total"] == 0
    assert primary["staffing_services"]["family"]["COPY"]["total"] == 0
    assert sum(r["total_usable"] for r in cr06.values()) == 272
    assert all(r["six_cell_binders"] == 10 for r in primary.values())
    assert sum(r["estimated_generation_attempts"] for r in result["forecast"]["test_60_binders_six_cells_each"].values()) == 64


def test_trial_selection_is_primary_only_and_public_pack_has_no_private_key():
    chosen = select(ROOT)
    assert len(chosen) == 100
    assert {(r["industry"], r["family"]) for r in chosen} == set(QUOTAS)
    assert all(r["class"] == "SOLVED_MATCH" and r["tag"] is None and r["run"] == "PRIMARY" for r in chosen)
    public = [json.loads(line) for line in (ROOT / "spike_out/part_e/public_packs.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(public) == 100
    assert all(set(row) == {"trial_id", "pack"} for row in public)
    assert all(set(row["pack"]) == {"pack_id", "task_text", "records"} for row in public)
    assert all("gold_value" not in json.dumps(row) and "required_records" not in json.dumps(row) for row in public)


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
    assert classify('{"status":"ABSTAIN","value":null,"cited_records":[]}', gold, known) == "ABSTAIN"


def test_fake_run_makes_no_live_call_and_scores_all_items(tmp_path, monkeypatch):
    def no_network(*args, **kwargs):
        raise AssertionError("fake mode must not call transport")
    monkeypatch.setattr("d4s2.part_e_runner._live_call", no_network)
    output = tmp_path / "fake"
    summary = run(ROOT, output)
    assert summary["mode"] == "fake" and summary["completed_calls"] == 200
    assert summary["reserved_usd"] == "0"
    result = score(ROOT, output / "responses.jsonl")
    assert result["mode"] == "fake"
    assert all(row["ABSTAIN"] == 100 for key, row in result["by_model_and_stratum"].items()
               if key in ("preparer_a", "preparer_b"))


def test_paid_mode_requires_separate_go_before_any_call(tmp_path, monkeypatch):
    def no_network(*args, **kwargs):
        raise AssertionError("paid mode must stop before transport")
    monkeypatch.setattr("d4s2.part_e_runner._live_call", no_network)
    with pytest.raises(ValueError, match="separate GO"):
        run(ROOT, tmp_path / "live", live=True, paid_go=False)
    assert not (tmp_path / "live").exists()


def test_live_reservation_cap_stops_before_transport(tmp_path, monkeypatch):
    config = json.loads((ROOT / "build/spike/trial/TRIAL_CONFIG.template.json").read_text(encoding="utf-8"))
    config["spend_cap_usd"] = "0.00000001"
    for model in config["models"]:
        model["input_usd_per_million"] = "100"
        model["output_usd_per_million"] = "100"
    monkeypatch.setattr("d4s2.part_e_runner._config", lambda root, live, path: config)
    monkeypatch.setattr("d4s2.part_e_runner._live_call",
                        lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("transport called")))
    summary = run(ROOT, tmp_path / "capped", live=True, paid_go=True)
    assert summary["cap_stopped"] and summary["completed_calls"] == 0
