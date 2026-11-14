"""Run the prepared Part E trial offline, or later with separately authorized paid models.

Default is a fake abstaining model and makes no network request. Live mode
requires --live --paid-go, completed model/pricing configuration, HTTPS API
endpoints in environment variables, and a code-side reservation cap. The
provider account should also have its own spending limit before a paid run.

    python -m d4s2.part_e_runner --out-dir spike_out/part_e/fake_run_ready
"""

from __future__ import annotations

import argparse
import json
import os
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.request import Request, urlopen

from d4s2.fileutil import write_text
from d4s2.part_a import sha256_file

FAKE_RESPONSE = '{"status":"ABSTAIN","value":null,"cited_records":[]}'


def _money(value: object) -> Decimal:
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError) as error:
        raise ValueError(f"invalid price or cap: {value!r}") from error
    if not amount.is_finite() or amount < 0:
        raise ValueError("price and cap must be finite nonnegative numbers")
    return amount


def _config(root: Path, live: bool, config_path: Path | None = None) -> dict:
    path = config_path or root / "build/spike/trial/TRIAL_CONFIG.template.json"
    config = json.loads(path.read_text(encoding="utf-8"))
    if config["trial_size"] != 100 or len(config["models"]) != 2:
        raise ValueError("trial requires 100 packs and exactly two preparers")
    keys = [model["key"] for model in config["models"]]
    if len(set(keys)) != 2:
        raise ValueError("preparer keys must differ")
    if not 1 <= config["max_output_tokens"] <= 1024 or config["input_token_overhead_reserve"] < 1024:
        raise ValueError("invalid token ceiling")
    if _money(config["spend_cap_usd"]) <= 0:
        raise ValueError("spend cap must be positive")
    if live:
        families = [model["family"] for model in config["models"]]
        if len(set(families)) != 2 or any("REPLACE" in value for value in families):
            raise ValueError("select two actual model families before paid mode")
        for model in config["models"]:
            if "REPLACE" in model["model_id"]:
                raise ValueError("select actual model IDs before paid mode")
            for key in ("input_usd_per_million", "output_usd_per_million"):
                if _money(model[key]) <= 0:
                    raise ValueError(f"verified positive {key} required")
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
    # One UTF-8 byte per possible input token, plus a fixed chat-wrapper margin.
    # This is a conservative code-side exposure estimate, not provider billing.
    input_ceiling = len(prompt_bytes) + config["input_token_overhead_reserve"]
    return ((Decimal(input_ceiling) * _money(model["input_usd_per_million"]) +
             Decimal(config["max_output_tokens"]) * _money(model["output_usd_per_million"])) / 1_000_000)


def _live_call(messages: list[dict], model: dict, config: dict) -> tuple[str, dict]:
    endpoint = os.environ.get(model["endpoint_env"]) or model["endpoint_url"]
    key = os.environ[model["api_key_env"]]
    request_body = {"model": model["model_id"], "messages": messages,
                    "max_completion_tokens": config["max_output_tokens"], "temperature": 0}
    request = Request(endpoint, data=json.dumps(request_body, ensure_ascii=False).encode("utf-8"),
                      headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                      method="POST")
    with urlopen(request, timeout=120) as response:
        body = json.loads(response.read().decode("utf-8"))
    content = body["choices"][0]["message"]["content"]
    if not isinstance(content, str):
        raise TypeError("provider returned non-text content")
    return content, body.get("usage") or {}


def run(root: Path, out_dir: Path, live: bool = False, paid_go: bool = False,
        config_path: Path | None = None) -> dict:
    if live and not paid_go:
        raise ValueError("paid mode requires the owner's separate GO and --paid-go")
    config = _config(root, live, config_path)
    public = _public(root)
    prompt_path = root / "build/spike/trial/PREPARER_PROMPT.md"
    prompt = prompt_path.read_text(encoding="utf-8")
    config_file = config_path or root / "build/spike/trial/TRIAL_CONFIG.template.json"
    provenance = {"public_packs_sha256": sha256_file(root / "spike_out/part_e/public_packs.jsonl"),
                  "prompt_sha256": sha256_file(prompt_path), "config_sha256": sha256_file(config_file),
                  "model_keys": [model["key"] for model in config["models"]]}
    if out_dir.exists():
        raise FileExistsError(f"refusing to overwrite or repeat a trial run: {out_dir}")
    out_dir.mkdir(parents=True, exist_ok=False)
    write_text(out_dir / "STARTED.json", json.dumps({"mode": "live" if live else "fake",
               **provenance, "spend_cap_usd": config["spend_cap_usd"]}, indent=2) + "\n")
    rows = []
    reserved = Decimal(0)
    cap = _money(config["spend_cap_usd"])
    cap_stopped = False
    for item in public:
        messages = [{"role": "system", "content": prompt},
                    {"role": "user", "content": json.dumps(item["pack"], ensure_ascii=False, sort_keys=True)}]
        payload_bytes = json.dumps(messages, ensure_ascii=False).encode("utf-8")
        for model in config["models"]:
            estimate = _reserve(payload_bytes, model, config) if live else Decimal(0)
            if live and reserved + estimate > cap:
                cap_stopped = True
                break
            reserved += estimate
            if live:
                content, usage = _live_call(messages, model, config)
            else:
                content, usage = FAKE_RESPONSE, {}
            rows.append({"trial_id": item["trial_id"], "pack_id": item["pack"]["pack_id"],
                         "model_key": model["key"], "mode": "live" if live else "fake",
                         "response_text": content, "usage": usage, "reserved_usd": str(estimate)})
            write_text(out_dir / "responses.jsonl", "".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
        if cap_stopped:
            break
    summary = {"mode": "live" if live else "fake", **provenance, "completed_calls": len(rows),
               "planned_calls": len(public) * len(config["models"]), "cap_stopped": cap_stopped,
               "reserved_usd": str(reserved), "spend_cap_usd": str(cap),
               "responses_sha256": sha256_file(out_dir / "responses.jsonl") if rows else None}
    write_text(out_dir / "RUN_SUMMARY.json", json.dumps(summary, indent=2) + "\n")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--out-dir", type=Path, default=Path("spike_out/part_e/fake_run_ready"))
    parser.add_argument("--config", type=Path, default=Path("build/spike/trial/TRIAL_CONFIG.template.json"))
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--paid-go", action="store_true")
    args = parser.parse_args()
    root = args.repo_root.resolve()
    out_dir = args.out_dir if args.out_dir.is_absolute() else root / args.out_dir
    config_path = args.config if args.config.is_absolute() else root / args.config
    print(run(root, out_dir, live=args.live, paid_go=args.paid_go, config_path=config_path))


if __name__ == "__main__":
    main()
