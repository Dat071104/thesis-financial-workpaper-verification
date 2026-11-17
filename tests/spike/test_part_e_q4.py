"""Q4 runner durability, cap and provider mock contracts; no network is used."""

import json
from decimal import Decimal
from urllib.error import HTTPError

import pytest

from d4s2.part_e_runner import _config, _live_call, run
from d4s2.part_e_scorer import classify


@pytest.fixture
def trial(tmp_path, monkeypatch):
    root = tmp_path / "repo"
    trial_dir = root / "build/spike/trial"
    trial_dir.mkdir(parents=True)
    (trial_dir / "PREPARER_PROMPT.md").write_text("Return one JSON object.\n", encoding="utf-8")
    config = {
        "trial_size": 100, "spend_cap_usd": "10", "max_output_tokens": 256,
        "input_token_overhead_reserve": 1024,
        "models": [
            {"key": key, "family": family, "model_id": model_id,
             "endpoint_url": "https://example.invalid/chat", "endpoint_env": "Q4_MOCK_ENDPOINT",
             "api_key_env": "Q4_MOCK_API_KEY", "input_usd_per_million": "1",
             "output_usd_per_million": "1",
             "provider": {"order": [provider], "allow_fallbacks": False},
             "reasoning": {"enabled": False}}
            for key, family, model_id, provider in (
                ("preparer_a", "A", "mock/a", "a-first-party"),
                ("preparer_b", "B", "mock/b", "b-first-party"))
        ],
    }
    config_path = trial_dir / "TRIAL_CONFIG.template.json"
    config_path.write_text(json.dumps(config) + "\n", encoding="utf-8")
    rows = [
        {"trial_id": f"T{i:03d}", "pack": {"pack_id": f"PK-{i}", "task_text": "Mock task", "records": []}}
        for i in (1, 2)
    ]
    public = root / "spike_out/part_e/public_packs.jsonl"
    public.parent.mkdir(parents=True)
    public.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    monkeypatch.setattr("d4s2.part_e_runner._public", lambda _: rows)
    monkeypatch.setattr("d4s2.part_e_runner._gate_passed", lambda _: True)
    monkeypatch.setenv("Q4_MOCK_API_KEY", "test-only")
    return root, config_path, rows


def ledger(root):
    path = root / "spike_out/part_e/ledger.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def live(trial, out_name):
    root, config_path, _ = trial
    return run(root, root / out_name, live=True, paid_go=True, config_path=config_path)


def test_http_error_gets_one_reserved_retry(trial, monkeypatch):
    root, _, _ = trial
    calls = []

    def transport(messages, model, config):
        events = ledger(root)
        assert events[-1]["kind"] == "reserve"  # durable before transport
        calls.append(model["key"])
        if len(calls) == 1:
            raise HTTPError("https://example.invalid/chat", 503, "retry", {}, None)
        return '{"status":"ABSTAIN","value":null,"cited_records":[]}', {"total_tokens": 3}

    monkeypatch.setattr("d4s2.part_e_runner._live_call", transport)
    summary = live(trial, "http_retry")
    events = ledger(root)
    assert len(calls) == 5  # one retry plus four successful pairs
    assert [e["kind"] for e in events[:4]] == ["reserve", "http_error", "reserve", "result"]
    assert len([e for e in events if e["kind"] == "reserve"]) == 5
    assert summary["completed_calls"] == 4
    assert summary["pending_uncertain_calls"] == 0
    assert (root / "http_retry/RUN_SUMMARY.json").is_file()


def test_two_http_errors_record_invalid_without_third_call(trial, monkeypatch):
    root, _, _ = trial
    attempts = []

    def transport(messages, model, config):
        attempts.append(model["key"])
        raise HTTPError("https://example.invalid/chat", 503, "retry", {}, None)

    monkeypatch.setattr("d4s2.part_e_runner._live_call", transport)
    summary = live(trial, "two_errors")
    assert len(attempts) == 8  # exactly two attempts for each of four pairs
    assert summary["completed_calls"] == 4
    rows = (root / "two_errors/responses.jsonl").read_text(encoding="utf-8").splitlines()
    assert all(json.loads(row)["response_text"] is None for row in rows)


def test_crash_then_resume_never_repeats_an_attempt(trial, monkeypatch):
    root, _, _ = trial
    first_calls = []

    def crash(messages, model, config):
        first_calls.append((json.loads(messages[1]["content"])["pack_id"], model["key"]))
        if len(first_calls) == 2:
            raise RuntimeError("simulated crash")
        return '{"status":"ABSTAIN","value":null,"cited_records":[]}', {"total_tokens": 1}

    monkeypatch.setattr("d4s2.part_e_runner._live_call", crash)
    with pytest.raises(RuntimeError, match="simulated crash"):
        live(trial, "resume")
    first_summary = json.loads((root / "resume/RUN_SUMMARY.json").read_text(encoding="utf-8"))
    assert first_summary["completed_calls"] == 1
    assert first_summary["pending_uncertain_calls"] == 1
    assert first_summary["failure_type"] == "RuntimeError"

    resumed_calls = []

    def after_resume(messages, model, config):
        resumed_calls.append((json.loads(messages[1]["content"])["pack_id"], model["key"]))
        return '{"status":"ABSTAIN","value":null,"cited_records":[]}', {"total_tokens": 1}

    monkeypatch.setattr("d4s2.part_e_runner._live_call", after_resume)
    summary = live(trial, "resume")
    assert first_calls == [("PK-1", "preparer_a"), ("PK-1", "preparer_b")]
    assert resumed_calls == [("PK-2", "preparer_a"), ("PK-2", "preparer_b")]
    assert summary["completed_calls"] == 3
    assert summary["pending_uncertain_calls"] == 1
    assert len([e for e in ledger(root) if e["kind"] == "reserve"]) == 4


def test_cumulative_cap_applies_to_new_run_directory(trial, monkeypatch):
    root, config_path, _ = trial
    config = json.loads(config_path.read_text(encoding="utf-8"))
    config["spend_cap_usd"] = "1.0"
    config_path.write_text(json.dumps(config) + "\n", encoding="utf-8")
    monkeypatch.setattr("d4s2.part_e_runner._reserve", lambda *_: Decimal("0.6"))
    calls = []
    monkeypatch.setattr("d4s2.part_e_runner._live_call",
                        lambda *_: (calls.append(1) or '{"status":"ABSTAIN","value":null,"cited_records":[]}', {}))
    first = live(trial, "cap_one")
    second = live(trial, "cap_two")
    assert first["cap_stopped"] and second["cap_stopped"]
    assert len(calls) == 1
    assert len([e for e in ledger(root) if e["kind"] == "reserve"]) == 1
    assert Decimal(second["cumulative_reserved_usd"]) == Decimal("0.6")
    assert (root / "cap_two/RUN_SUMMARY.json").is_file()


def test_null_and_missing_content_are_invalid_but_recorded(trial, monkeypatch):
    root, config_path, _ = trial
    model = _config(root, True, config_path)["models"][0]

    class Response:
        def __init__(self, body):
            self.body = body

        def __enter__(self):
            return self

        def __exit__(self, *_):
            return None

        def read(self):
            return json.dumps(self.body).encode("utf-8")

    for body in (
        {"choices": [{"message": {"content": None}}], "usage": {"total_tokens": 1}},
        {"choices": [{"message": {}}]},
    ):
        monkeypatch.setattr("d4s2.part_e_runner.urlopen", lambda *_args, body=body, **_kwargs: Response(body))
        content, usage = _live_call([], model, {"max_output_tokens": 256})
        assert content is None
        assert classify(content, {"gold_value": "10", "required_records": ["r1"]}, {"r1"}) == "INVALID_OUTPUT"
        assert isinstance(usage, dict)

    monkeypatch.setattr("d4s2.part_e_runner._live_call", lambda *_: (None, {"total_tokens": 1}))
    summary = live(trial, "null_content")
    assert summary["completed_calls"] == 4
    assert all(json.loads(line)["response_text"] is None
               for line in (root / "null_content/responses.jsonl").read_text(encoding="utf-8").splitlines())


def test_provider_and_reasoning_are_sent_and_fallbacks_disabled(trial, monkeypatch):
    root, config_path, _ = trial
    model = _config(root, True, config_path)["models"][0]
    captured = {}

    class Response:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return None

        def read(self):
            return b'{"choices":[{"message":{"content":"ok"}}],"usage":{"total_tokens":1}}'

    def fake_urlopen(request, timeout):
        captured.update(json.loads(request.data))
        return Response()

    monkeypatch.setattr("d4s2.part_e_runner.urlopen", fake_urlopen)
    content, usage = _live_call([], model, {"max_output_tokens": 256})
    assert content == "ok" and usage == {"total_tokens": 1}
    assert captured["provider"] == {"order": ["a-first-party"], "allow_fallbacks": False}
    assert captured["reasoning"] == {"enabled": False}
    assert captured["temperature"] == 0


def test_gate_and_provider_validation_block_paid_transport(trial, monkeypatch):
    root, config_path, _ = trial
    monkeypatch.setattr("d4s2.part_e_runner._gate_passed", lambda _: False)
    with pytest.raises(ValueError, match="GATE R2 PASSED"):
        live(trial, "closed_gate")
    assert not (root / "closed_gate").exists()

    monkeypatch.setattr("d4s2.part_e_runner._gate_passed", lambda _: True)
    config = json.loads(config_path.read_text(encoding="utf-8"))
    config["models"][0]["provider"]["allow_fallbacks"] = True
    config_path.write_text(json.dumps(config) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="fallbacks disabled"):
        live(trial, "bad_provider")
    assert not (root / "bad_provider").exists()


def test_resume_refuses_missing_ledger(trial, monkeypatch):
    root, _, _ = trial
    monkeypatch.setattr("d4s2.part_e_runner._live_call",
                        lambda *_: ('{"status":"ABSTAIN","value":null,"cited_records":[]}', {}))
    live(trial, "lost_ledger")
    path = root / "spike_out/part_e/ledger.jsonl"
    path.rename(path.with_suffix(".saved"))
    with pytest.raises(ValueError, match="ledger is missing"):
        live(trial, "lost_ledger")


def test_incomplete_ledger_writes_failure_summary(trial, monkeypatch):
    root, _, _ = trial
    monkeypatch.setattr("d4s2.part_e_runner._live_call",
                        lambda *_: ('{"status":"ABSTAIN","value":null,"cited_records":[]}', {}))
    live(trial, "corrupt_ledger")
    with (root / "spike_out/part_e/ledger.jsonl").open("ab") as stream:
        stream.write(b"{")
    with pytest.raises(ValueError, match="incomplete ledger line"):
        live(trial, "corrupt_ledger")
    summary = json.loads((root / "corrupt_ledger/RUN_SUMMARY.json").read_text(encoding="utf-8"))
    assert summary["status"] == "LEDGER_NEEDS_RECONCILIATION"
