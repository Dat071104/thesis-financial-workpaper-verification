"""Run the Part E trial with a durable shared spend ledger.

Fake mode makes no network request. Paid mode requires gate R2, Dat's written
GO (acknowledged by --paid-go), and a completed local config. Every attempt is
reserved and fsynced before transport. An uncertain attempt is never retried.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import uuid
from contextlib import contextmanager
from decimal import Decimal, InvalidOperation
from pathlib import Path
from time import sleep
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from d4s2.fileutil import write_text
from d4s2.part_a import sha256_file

FAKE_RESPONSE = '{"status":"ABSTAIN","value":null,"cited_records":[]}'
RETRY_DELAY_SECONDS = 20


class NonRetryableHTTPError(RuntimeError):
    """A rejected request stopped the run without completing its trial pair."""


def _money(value: object) -> Decimal:
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError) as error:
        raise ValueError(f"invalid price or cap: {value!r}") from error
    if not amount.is_finite() or amount < 0:
        raise ValueError("price and cap must be finite nonnegative numbers")
    return amount


def _gate_passed(root: Path) -> bool:
    path = root / "build/spike/GATES.md"
    return path.is_file() and bool(re.search(r"(?m)^GATE R2 PASSED\b", path.read_text(encoding="utf-8")))


def _config(root: Path, live: bool, config_path: Path | None = None) -> dict:
    path = config_path or root / "build/spike/trial/TRIAL_CONFIG.template.json"
    config = json.loads(path.read_text(encoding="utf-8"))
    models = config["models"]
    if config["trial_size"] != 100 or len(models) != 2 or len({m["key"] for m in models}) != 2:
        raise ValueError("trial requires 100 packs and two distinct preparers")
    if not 1 <= config["max_output_tokens"] <= 1024 or config["input_token_overhead_reserve"] < 1024:
        raise ValueError("invalid token ceiling")
    if _money(config["spend_cap_usd"]) <= 0:
        raise ValueError("spend cap must be positive")
    if live:
        if len({m["family"] for m in models}) != 2 or models[0].get("reasoning") != models[1].get("reasoning"):
            raise ValueError("distinct model families and identical reasoning settings required")
        for model in models:
            if any("REPLACE" in str(model[field]) for field in ("family", "model_id")):
                raise ValueError("Dat must finish model configuration before paid mode")
            for field in ("input_usd_per_million", "output_usd_per_million"):
                if _money(model[field]) <= 0:
                    raise ValueError(f"verified positive {field} required")
            provider = model.get("provider")
            if (not isinstance(provider, dict) or provider.get("allow_fallbacks") is not False
                    or not isinstance(provider.get("order"), list) or not provider["order"]
                    or any(not isinstance(p, str) or not p or "REPLACE" in p for p in provider["order"])):
                raise ValueError("first-party provider order with fallbacks disabled required")
            if not isinstance(model.get("reasoning"), dict):
                raise TypeError("fixed reasoning object required")
            endpoint = os.environ.get(model["endpoint_env"]) or model.get("endpoint_url", "")
            if not endpoint.startswith("https://") or not os.environ.get(model["api_key_env"]):
                raise ValueError("HTTPS endpoint and API key environment variables are required")
    return config


def _public(root: Path) -> list[dict]:
    path = root / "spike_out/part_e/public_packs.jsonl"
    manifest = json.loads((root / "build/spike/trial/TRIAL_MANIFEST.json").read_text(encoding="utf-8"))
    if sha256_file(path) != manifest["public_packs_sha256"]:
        raise AssertionError("trial payload differs from frozen selection manifest")
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    if len(rows) != 100 or len({row["trial_id"] for row in rows}) != 100:
        raise AssertionError("trial package needs 100 distinct items")
    if [(row["trial_id"], row["pack"]["pack_id"]) for row in rows] != [
            (item["trial_id"], item["pack_id"]) for item in manifest["items"]]:
        raise AssertionError("public pack order differs from manifest")
    return rows


def _reserve(prompt_bytes: bytes, model: dict, config: dict) -> Decimal:
    input_ceiling = len(prompt_bytes) + config["input_token_overhead_reserve"]
    return ((Decimal(input_ceiling) * _money(model["input_usd_per_million"]) +
             Decimal(config["max_output_tokens"]) * _money(model["output_usd_per_million"])) / 1_000_000)


def _live_call(messages: list[dict], model: dict, config: dict) -> tuple[str | None, dict]:
    endpoint = os.environ.get(model["endpoint_env"]) or model["endpoint_url"]
    key = os.environ[model["api_key_env"]]
    request_body = {"model": model["model_id"], "messages": messages,
                    "max_completion_tokens": config["max_output_tokens"], "temperature": 0,
                    "provider": model["provider"], "reasoning": model["reasoning"]}
    request = Request(endpoint, data=json.dumps(request_body, ensure_ascii=False).encode("utf-8"),
                      headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                      method="POST")
    with urlopen(request, timeout=120) as response:
        raw = response.read()
    try:
        body = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None, {}
    if not isinstance(body, dict):
        return None, {}
    choices = body.get("choices")
    message = choices[0].get("message") if isinstance(choices, list) and choices and isinstance(choices[0], dict) else None
    content = message.get("content") if isinstance(message, dict) else None
    usage = body.get("usage")
    return content if isinstance(content, str) else None, usage if isinstance(usage, dict) else {}


@contextmanager
def _ledger_lock(path: Path):
    """One active run per shared ledger; the OS releases this lock after a crash."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.with_name(path.name + ".lock").open("a+b") as stream:
        stream.seek(0, os.SEEK_END)
        if stream.tell() == 0:
            stream.write(b"\0")
            stream.flush()
        stream.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(stream.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        try:
            yield
        finally:
            stream.seek(0)
            if os.name == "nt":
                msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(stream.fileno(), fcntl.LOCK_UN)


def _read_ledger(path: Path) -> list[dict]:
    if not path.exists():
        return []
    events = []
    with path.open("rb") as stream:
        for number, line in enumerate(stream, 1):
            if not line.endswith(b"\n"):
                raise ValueError(f"incomplete ledger line {number}; reconcile before resuming")
            events.append(json.loads(line))
    return events


def _append_event(path: Path, events: list[dict], event: dict) -> None:
    encoded = (json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    with path.open("ab") as stream:
        stream.write(encoded)
        stream.flush()
        os.fsync(stream.fileno())
    events.append(event)


def _pair_events(events: list[dict], run_id: str, trial_id: str, model_key: str) -> list[dict]:
    return [e for e in events if e.get("run_id") == run_id and e.get("trial_id") == trial_id
            and e.get("model_key") == model_key]


def _retryable_http(status: object) -> bool:
    return isinstance(status, int) and (status in (408, 429) or 500 <= status <= 599)


def _rejected_without_call(pair: list[dict]) -> bool:
    """Only pairs whose every reservation got a non-retryable HTTP reply are reusable."""
    reservations = [e for e in pair if e["kind"] == "reserve"]
    return bool(reservations) and all(
        any(e["kind"] == "http_error" and e.get("attempt") == reservation["attempt"]
            and not _retryable_http(e.get("http_status")) for e in pair)
        for reservation in reservations
    )


def _pair_state(pair: list[dict]) -> tuple[str, int]:
    if any(e["kind"] == "result" for e in pair):
        return "done", 0
    reservations = [e for e in pair if e["kind"] == "reserve"]
    if not reservations:
        return "new", 1
    attempt = reservations[-1]["attempt"]
    error = next((e for e in reversed(pair) if e["kind"] == "http_error" and e["attempt"] == attempt), None)
    if error is not None:
        if _retryable_http(error.get("http_status")):
            return ("retry", 2) if attempt == 1 else ("exhausted", 0)
        return ("not_called" if _rejected_without_call(pair) else "rejected_after_retry"), 0
    return "uncertain", 0


def _prior_live_reservation_blocks(events: list[dict], run_id: str, trial_id: str,
                                   model_key: str, public_hash: str) -> bool:
    prior_ids = {e["run_id"] for e in events if e["kind"] == "reserve" and e.get("mode") == "live"
                 and e.get("run_id") != run_id and e.get("public_packs_sha256") == public_hash
                 and e.get("trial_id") == trial_id and e.get("model_key") == model_key}
    return any(_pair_state(_pair_events(events, prior_id, trial_id, model_key))[0] != "not_called"
               for prior_id in prior_ids)


def _http_error_body(error: HTTPError, model: dict) -> str:
    try:
        raw = error.read(2048)
    except (AttributeError, OSError, TypeError, ValueError):
        raw = b""
    body = raw.decode("utf-8", errors="replace") if isinstance(raw, bytes) else str(raw)
    key = os.environ.get(model.get("api_key_env", ""), "")
    if key:
        body = body.replace(key, "[REDACTED]")
    return body[:512]


def _response_rows(events: list[dict], run_id: str) -> list[dict]:
    rows = []
    seen = set()
    for event in events:
        if event.get("run_id") != run_id or event["kind"] != "result":
            continue
        pair = (event["trial_id"], event["model_key"])
        if pair in seen:
            raise AssertionError("duplicate result in ledger")
        seen.add(pair)
        rows.append({field: event[field] for field in ("trial_id", "pack_id", "model_key", "mode",
                                                      "response_text", "usage", "reserved_usd")})
    return rows


def _sync_responses(out_dir: Path, events: list[dict], run_id: str) -> list[dict]:
    rows = _response_rows(events, run_id)
    write_text(out_dir / "responses.jsonl", "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows))
    return rows


def run(root: Path, out_dir: Path, live: bool = False, paid_go: bool = False,
        config_path: Path | None = None, ledger_path: Path | None = None,
        max_new_calls: int | None = None) -> dict:
    if max_new_calls is not None and (type(max_new_calls) is not int or max_new_calls < 1):
        raise ValueError("--max-new-calls requires a positive integer")
    if live and not paid_go:
        raise ValueError("paid mode requires Dat's separate GO and --paid-go")
    if live and not _gate_passed(root):
        raise ValueError("paid mode requires GATE R2 PASSED")
    default_ledger = root / "spike_out/part_e/ledger.jsonl"
    ledger = ledger_path or default_ledger
    if not ledger.is_absolute():
        ledger = root / ledger
    if not live and ledger.resolve() == default_ledger.resolve():
        raise ValueError("fake mode requires a separate ledger, not the pilot ledger")
    config = _config(root, live, config_path)
    public = _public(root)
    prompt_path = root / "build/spike/trial/PREPARER_PROMPT.md"
    prompt = prompt_path.read_text(encoding="utf-8")
    config_file = config_path or root / "build/spike/trial/TRIAL_CONFIG.template.json"
    provenance = {"public_packs_sha256": sha256_file(root / "spike_out/part_e/public_packs.jsonl"),
                  "prompt_sha256": sha256_file(prompt_path), "config_sha256": sha256_file(config_file),
                  "model_keys": [m["key"] for m in config["models"]]}
    mode = "live" if live else "fake"
    if out_dir.exists():
        started_path = out_dir / "STARTED.json"
        if not started_path.is_file():
            raise FileExistsError(f"existing directory has no STARTED.json: {out_dir}")
        if not ledger.is_file():
            raise ValueError("shared ledger is missing; reconcile before resuming to avoid duplicate paid calls")
        started = json.loads(started_path.read_text(encoding="utf-8"))
        if any(started.get(k) != v for k, v in {"mode": mode, **provenance, "ledger_path": str(ledger.resolve())}.items()):
            raise ValueError("run inputs or ledger changed; refusing unsafe resume")
    else:
        out_dir.mkdir(parents=True, exist_ok=False)
        started = {"run_id": uuid.uuid4().hex, "mode": mode, **provenance,
                   "spend_cap_usd": config["spend_cap_usd"], "ledger_path": str(ledger.resolve())}
        write_text(out_dir / "STARTED.json", json.dumps(started, indent=2, sort_keys=True) + "\n")
    run_id = started["run_id"]
    cap = _money(config["spend_cap_usd"])
    cap_stopped = False
    call_limit_stopped = False
    new_reservations = 0
    failure_type = None
    with _ledger_lock(ledger):
        try:
            events = _read_ledger(ledger)
        except BaseException as error:
            response_path = out_dir / "responses.jsonl"
            write_text(out_dir / "RUN_SUMMARY.json", json.dumps({
                "mode": mode, **provenance, "run_id": run_id,
                "planned_calls": len(public) * len(config["models"]),
                "completed_calls": None, "failure_type": type(error).__name__,
                "status": "LEDGER_NEEDS_RECONCILIATION",
                "responses_sha256": sha256_file(response_path) if response_path.is_file() else None,
            }, indent=2, sort_keys=True) + "\n")
            raise
        existing_run_reservations = sum(e["kind"] == "reserve" and e.get("run_id") == run_id for e in events)
        try:
            for item in public:
                messages = [{"role": "system", "content": prompt},
                            {"role": "user", "content": json.dumps(item["pack"], ensure_ascii=False, sort_keys=True)}]
                payload_bytes = json.dumps(messages, ensure_ascii=False).encode("utf-8")
                for model in config["models"]:
                    trial_id, model_key = item["trial_id"], model["key"]
                    pair = _pair_events(events, run_id, trial_id, model_key)
                    state, attempt = _pair_state(pair)
                    if state in ("done", "uncertain"):
                        continue
                    if state in ("not_called", "rejected_after_retry"):
                        raise NonRetryableHTTPError("non-retryable HTTP response in this run; start a corrected new run")
                    if state == "new" and live and _prior_live_reservation_blocks(
                            events, run_id, trial_id, model_key, provenance["public_packs_sha256"]):
                        continue
                    if state == "exhausted":
                        last_reservation = next(e for e in reversed(pair) if e["kind"] == "reserve")
                        result = {**{k: last_reservation[k] for k in ("run_id", "trial_id", "pack_id", "model_key",
                                                                       "mode", "public_packs_sha256", "reserved_usd")},
                                  "kind": "result", "response_text": None, "usage": {}}
                        _append_event(ledger, events, result)
                        _sync_responses(out_dir, events, run_id)
                        continue
                    for current_attempt in range(attempt, 3):
                        if max_new_calls is not None and existing_run_reservations + new_reservations >= max_new_calls:
                            call_limit_stopped = True
                            break
                        estimate = _reserve(payload_bytes, model, config) if live else Decimal(0)
                        cumulative = sum((_money(e["reserved_usd"]) for e in events if e["kind"] == "reserve"), Decimal(0))
                        if live and cumulative + estimate > cap:
                            cap_stopped = True
                            break
                        if current_attempt > 1:
                            sleep(RETRY_DELAY_SECONDS)
                        base = {"run_id": run_id, "trial_id": trial_id, "pack_id": item["pack"]["pack_id"],
                                "model_key": model_key, "mode": mode,
                                "public_packs_sha256": provenance["public_packs_sha256"],
                                "attempt": current_attempt, "reserved_usd": str(estimate)}
                        _append_event(ledger, events, {**base, "kind": "reserve"})
                        new_reservations += 1
                        try:
                            content, usage = _live_call(messages, model, config) if live else (FAKE_RESPONSE, {})
                        except HTTPError as error:
                            _append_event(ledger, events, {**base, "kind": "http_error", "http_status": error.code,
                                                           "response_body": _http_error_body(error, model)})
                            if not _retryable_http(error.code):
                                raise NonRetryableHTTPError(
                                    f"non-retryable HTTP {error.code}; see ledger for the response") from None
                            if current_attempt == 1:
                                continue
                            content, usage = None, {}
                        except Exception as error:
                            _append_event(ledger, events, {**base, "kind": "transport_error",
                                                           "error_type": type(error).__name__})
                            raise
                        _append_event(ledger, events, {**base, "kind": "result", "response_text": content,
                                                       "usage": usage})
                        _sync_responses(out_dir, events, run_id)
                        break
                    if cap_stopped or call_limit_stopped:
                        break
                if cap_stopped or call_limit_stopped:
                    break
        except BaseException as error:
            failure_type = type(error).__name__
            raise
        finally:
            rows = _sync_responses(out_dir, events, run_id)
            reservations = [e for e in events if e["kind"] == "reserve"]
            run_reservations = [e for e in reservations if e["run_id"] == run_id]
            uncertain = sum(_pair_state(_pair_events(events, run_id, item["trial_id"], model["key"]))[0] == "uncertain"
                            for item in public for model in config["models"])
            summary = {"mode": mode, **provenance, "run_id": run_id, "completed_calls": len(rows),
                       "planned_calls": len(public) * len(config["models"]), "cap_stopped": cap_stopped,
                       "call_limit_stopped": call_limit_stopped, "max_new_calls": max_new_calls,
                       "new_reservations": new_reservations,
                       "pending_uncertain_calls": uncertain, "failure_type": failure_type,
                       "reserved_usd": str(sum((_money(e["reserved_usd"]) for e in run_reservations), Decimal(0))),
                       "cumulative_reserved_usd": str(sum((_money(e["reserved_usd"]) for e in reservations), Decimal(0))),
                       "spend_cap_usd": str(cap), "responses_sha256": sha256_file(out_dir / "responses.jsonl")}
            write_text(out_dir / "RUN_SUMMARY.json", json.dumps(summary, indent=2, sort_keys=True) + "\n")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--out-dir", type=Path, default=Path("spike_out/part_e/fake_run_ready"))
    parser.add_argument("--config", type=Path, default=Path("build/spike/trial/TRIAL_CONFIG.template.json"))
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--paid-go", action="store_true")
    parser.add_argument("--ledger-path", type=Path, help="separate ledger required for fake mode")
    parser.add_argument("--max-new-calls", type=int, help="stop after N reservations in this run")
    args = parser.parse_args()
    root = args.repo_root.resolve()
    out_dir = args.out_dir if args.out_dir.is_absolute() else root / args.out_dir
    config_path = args.config if args.config.is_absolute() else root / args.config
    ledger_path = None if args.ledger_path is None else (
        args.ledger_path if args.ledger_path.is_absolute() else root / args.ledger_path)
    print(run(root, out_dir, live=args.live, paid_go=args.paid_go, config_path=config_path,
              ledger_path=ledger_path, max_new_calls=args.max_new_calls))


if __name__ == "__main__":
    main()
