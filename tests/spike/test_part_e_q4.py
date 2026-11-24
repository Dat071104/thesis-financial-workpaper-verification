"""Q4 runner durability, cap and provider mock contracts; no network is used."""

import json
from decimal import Decimal
from io import BytesIO
from urllib.error import HTTPError

import pytest

from d4s2.part_e_runner import NonRetryableHTTPError, _config, _live_call, run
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
    path = root / "test_ledger.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def live(trial, out_name, max_new_calls=None):
    root, config_path, _ = trial
    return run(root, root / out_name, live=True, paid_go=True, config_path=config_path,
               ledger_path=root / "test_ledger.jsonl", max_new_calls=max_new_calls)


@pytest.mark.parametrize("status", [408, 429, 503])
def test_http_error_gets_one_reserved_retry_after_wait(trial, monkeypatch, status):
    root, _, _ = trial
    calls = []
    waits = []
    monkeypatch.setattr("d4s2.part_e_runner.sleep", waits.append)

    def transport(messages, model, config):
        events = ledger(root)
        assert events[-1]["kind"] == "reserve"  # durable before transport
        calls.append(model["key"])
        if len(calls) == 1:
            raise HTTPError("https://example.invalid/chat", status, "retry", {}, None)
        return '{"status":"ABSTAIN","value":null,"cited_records":[]}', {"total_tokens": 3}

    monkeypatch.setattr("d4s2.part_e_runner._live_call", transport)
    summary = live(trial, "http_retry")
    events = ledger(root)
    assert len(calls) == 5  # one retry plus four successful pairs
    assert [e["kind"] for e in events[:4]] == ["reserve", "http_error", "reserve", "result"]
    assert len([e for e in events if e["kind"] == "reserve"]) == 5
    assert waits == [20]
    assert summary["completed_calls"] == 4
    assert summary["pending_uncertain_calls"] == 0
    assert (root / "http_retry/RUN_SUMMARY.json").is_file()


def test_two_http_errors_record_invalid_without_third_call(trial, monkeypatch):
    root, _, _ = trial
    attempts = []
    waits = []
    monkeypatch.setattr("d4s2.part_e_runner.sleep", waits.append)

    def transport(messages, model, config):
        attempts.append(model["key"])
        raise HTTPError("https://example.invalid/chat", 503, "retry", {}, None)

    monkeypatch.setattr("d4s2.part_e_runner._live_call", transport)
    summary = live(trial, "two_errors")
    assert len(attempts) == 8  # exactly two attempts for each of four pairs
    assert waits == [20] * 4
    assert summary["completed_calls"] == 4
    rows = (root / "two_errors/responses.jsonl").read_text(encoding="utf-8").splitlines()
    assert all(json.loads(row)["response_text"] is None for row in rows)


def test_smoke_limit_then_resume_same_run_without_repeating_pairs(trial, monkeypatch):
    root, _, _ = trial
    called = []

    def transport(messages, model, config):
        called.append((json.loads(messages[1]["content"])["pack_id"], model["key"]))
        return '{"status":"ABSTAIN","value":null,"cited_records":[]}', {}

    monkeypatch.setattr("d4s2.part_e_runner._live_call", transport)
    smoke = live(trial, "smoke", max_new_calls=2)
    assert smoke["completed_calls"] == smoke["new_reservations"] == 2
    assert smoke["call_limit_stopped"] and not smoke["cap_stopped"]
    repeated_smoke = live(trial, "smoke", max_new_calls=2)
    assert repeated_smoke["completed_calls"] == 2 and repeated_smoke["new_reservations"] == 0
    assert len(called) == 2
    finished = live(trial, "smoke")
    assert finished["run_id"] == smoke["run_id"]
    assert finished["completed_calls"] == 4
    assert len(called) == len(set(called)) == 4
    assert len([event for event in ledger(root) if event["kind"] == "reserve"]) == 4


def test_smoke_resume_completes_all_200_synthetic_pairs(trial, monkeypatch):
    root, _, _ = trial
    rows = [
        {"trial_id": f"T{i:03d}", "pack": {"pack_id": f"PK-{i}", "task_text": "Mock", "records": []}}
        for i in range(1, 101)
    ]
    (root / "spike_out/part_e/public_packs.jsonl").write_text(
        "".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    monkeypatch.setattr("d4s2.part_e_runner._public", lambda _: rows)
    called = []

    def transport(messages, model, config):
        called.append((json.loads(messages[1]["content"])["pack_id"], model["key"]))
        return '{"status":"ABSTAIN","value":null,"cited_records":[]}', {}

    monkeypatch.setattr("d4s2.part_e_runner._live_call", transport)
    smoke = live(trial, "full_smoke", max_new_calls=2)
    assert smoke["completed_calls"] == 2
    finished = live(trial, "full_smoke")
    assert finished["run_id"] == smoke["run_id"]
    assert finished["completed_calls"] == 200
    assert len(called) == len(set(called)) == 200
    assert len([event for event in ledger(root) if event["kind"] == "reserve"]) == 200


def test_limit_can_pause_before_retry_and_resume_after_wait(trial, monkeypatch):
    root, _, _ = trial
    waits = []
    calls = []
    monkeypatch.setattr("d4s2.part_e_runner.sleep", waits.append)

    def transport(messages, model, config):
        calls.append((json.loads(messages[1]["content"])["pack_id"], model["key"]))
        if len(calls) == 1:
            raise HTTPError("https://example.invalid/chat", 503, "retry", {}, None)
        return '{"status":"ABSTAIN","value":null,"cited_records":[]}', {}

    monkeypatch.setattr("d4s2.part_e_runner._live_call", transport)
    paused = live(trial, "retry_pause", max_new_calls=1)
    assert paused["completed_calls"] == 0 and paused["call_limit_stopped"]
    assert len(calls) == 1 and waits == []
    resumed = live(trial, "retry_pause")
    assert resumed["completed_calls"] == 4
    assert waits == [20]
    assert calls[:2] == [("PK-1", "preparer_a")] * 2
    assert len([event for event in ledger(root) if event["kind"] == "reserve"]) == 5


@pytest.mark.parametrize("status", [400, 401, 402, 403, 404, 409])
def test_nonretryable_http_stops_without_result_and_new_run_can_retry(trial, monkeypatch, status):
    root, config_path, _ = trial
    body = ("test-only " + "x" * 700).encode()
    calls = []

    def rejected(messages, model, config):
        calls.append(model["key"])
        raise HTTPError("https://example.invalid/chat", status, "rejected", {}, BytesIO(body))

    monkeypatch.setattr("d4s2.part_e_runner._live_call", rejected)
    with pytest.raises(NonRetryableHTTPError, match=str(status)):
        live(trial, "bad_config")
    events = ledger(root)
    assert calls == ["preparer_a"]
    assert [event["kind"] for event in events] == ["reserve", "http_error"]
    assert events[-1]["http_status"] == status
    assert len(events[-1]["response_body"]) == 512
    assert "test-only" not in events[-1]["response_body"]
    assert (root / "bad_config/responses.jsonl").read_text(encoding="utf-8") == ""
    summary = json.loads((root / "bad_config/RUN_SUMMARY.json").read_text(encoding="utf-8"))
    assert summary["failure_type"] == "NonRetryableHTTPError" and summary["completed_calls"] == 0

    monkeypatch.setattr("d4s2.part_e_runner._live_call",
                        lambda *_: ('{"status":"ABSTAIN","value":null,"cited_records":[]}', {}))
    with pytest.raises(NonRetryableHTTPError):
        live(trial, "bad_config")
    corrected_config = json.loads(config_path.read_text(encoding="utf-8"))
    corrected_config["models"][0]["model_id"] = "mock/a-corrected"
    config_path.write_text(json.dumps(corrected_config) + "\n", encoding="utf-8")
    new_run = live(trial, "corrected_config")
    assert new_run["completed_calls"] == 4
    assert len([event for event in ledger(root) if event["kind"] == "result"]) == 4


def test_prior_retryable_error_keeps_pair_blocked_after_permanent_stop(trial, monkeypatch):
    root, _, _ = trial
    calls = []
    monkeypatch.setattr("d4s2.part_e_runner.sleep", lambda _: None)

    def rejected(messages, model, config):
        calls.append((json.loads(messages[1]["content"])["pack_id"], model["key"]))
        status = 503 if len(calls) == 1 else 401
        raise HTTPError("https://example.invalid/chat", status, "error", {}, None)

    monkeypatch.setattr("d4s2.part_e_runner._live_call", rejected)
    with pytest.raises(NonRetryableHTTPError):
        live(trial, "mixed_errors")
    assert calls == [("PK-1", "preparer_a")] * 2
    monkeypatch.setattr("d4s2.part_e_runner._live_call",
                        lambda *_: ('{"status":"ABSTAIN","value":null,"cited_records":[]}', {}))
    corrected = live(trial, "after_mixed_errors")
    assert corrected["completed_calls"] == 3
    assert not any(event["kind"] == "result" and event["trial_id"] == "T001"
                   and event["model_key"] == "preparer_a" for event in ledger(root))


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
    path = root / "test_ledger.jsonl"
    path.rename(path.with_suffix(".saved"))
    with pytest.raises(ValueError, match="ledger is missing"):
        live(trial, "lost_ledger")


def test_incomplete_ledger_writes_failure_summary(trial, monkeypatch):
    root, _, _ = trial
    monkeypatch.setattr("d4s2.part_e_runner._live_call",
                        lambda *_: ('{"status":"ABSTAIN","value":null,"cited_records":[]}', {}))
    live(trial, "corrupt_ledger")
    with (root / "test_ledger.jsonl").open("ab") as stream:
        stream.write(b"{")
    with pytest.raises(ValueError, match="incomplete ledger line"):
        live(trial, "corrupt_ledger")
    summary = json.loads((root / "corrupt_ledger/RUN_SUMMARY.json").read_text(encoding="utf-8"))
    assert summary["status"] == "LEDGER_NEEDS_RECONCILIATION"
