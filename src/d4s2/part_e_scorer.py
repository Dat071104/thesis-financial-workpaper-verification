"""Score Part E preparer responses against the private exact key.

Default scores the fake dry run. A fake result verifies plumbing only and is
never reported as a preparer error-rate estimate.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

from d4s2.fileutil import write_text
from d4s2.part_a import sha256_file

OUTCOMES = ("CORRECT_VALUE_AND_CITATION", "CORRECT_VALUE_WRONG_CITATION",
            "WRONG_VALUE", "ABSTAIN", "INVALID_OUTPUT")
DECIMAL_TEXT = re.compile(r"[+-]?\d+(?:\.\d+)?\Z")


def _unique_fields(pairs: list[tuple[str, object]]) -> dict:
    if len({key for key, _ in pairs}) != len(pairs):
        raise ValueError("duplicate JSON field")
    return dict(pairs)


def classify(text: str, gold: dict, known_records: set[str]) -> str:
    try:
        answer = json.loads(text, object_pairs_hook=_unique_fields)
    except (json.JSONDecodeError, TypeError, ValueError):
        return "INVALID_OUTPUT"
    if not isinstance(answer, dict) or set(answer) != {"status", "value", "cited_records"}:
        return "INVALID_OUTPUT"
    status, cited = answer["status"], answer["cited_records"]
    if not isinstance(cited, list) or any(not isinstance(r, str) for r in cited) or len(cited) != len(set(cited)):
        return "INVALID_OUTPUT"
    if status == "ABSTAIN":
        return "ABSTAIN" if answer["value"] is None and not cited else "INVALID_OUTPUT"
    if (status != "ANSWER" or not isinstance(answer["value"], str)
            or not DECIMAL_TEXT.fullmatch(answer["value"]) or not cited):
        return "INVALID_OUTPUT"
    try:
        value = Decimal(answer["value"])
    except InvalidOperation:
        return "INVALID_OUTPUT"
    if not value.is_finite() or not set(cited) <= known_records:
        return "INVALID_OUTPUT"
    if value != Decimal(gold["gold_value"]):
        return "WRONG_VALUE"
    if set(cited) != set(gold["required_records"]):
        return "CORRECT_VALUE_WRONG_CITATION"
    return "CORRECT_VALUE_AND_CITATION"


def score(root: Path, responses_path: Path) -> dict:
    gold_path = root / "private/PART_E_TRIAL_GOLD.jsonl"
    public_path = root / "spike_out/part_e/public_packs.jsonl"
    run_summary = json.loads((responses_path.parent / "RUN_SUMMARY.json").read_text(encoding="utf-8"))
    if run_summary["responses_sha256"] != sha256_file(responses_path):
        raise AssertionError("responses differ from run summary")
    if run_summary["public_packs_sha256"] != sha256_file(public_path):
        raise AssertionError("public pack file changed after the run")
    if run_summary["prompt_sha256"] != sha256_file(root / "build/spike/trial/PREPARER_PROMPT.md"):
        raise AssertionError("prompt changed after the run")
    gold = {r["trial_id"]: r for r in (json.loads(line) for line in gold_path.read_text(encoding="utf-8").splitlines())}
    public = {r["trial_id"]: r for r in (json.loads(line) for line in public_path.read_text(encoding="utf-8").splitlines())}
    if len(gold) != 100 or set(gold) != set(public):
        raise AssertionError("public trial and private key do not cover the same 100 items")
    responses = [json.loads(line) for line in responses_path.read_text(encoding="utf-8").splitlines()]
    model_keys = {r["model_key"] for r in responses}
    if not model_keys <= set(run_summary["model_keys"]):
        raise AssertionError("unknown preparer key in responses")
    if len(responses) == 200 and Counter(r["model_key"] for r in responses) != Counter({k: 100 for k in run_summary["model_keys"]}):
        raise AssertionError("complete trial needs 100 responses from each preparer")
    seen = set()
    results = []
    for response in responses:
        trial_id, model_key = response["trial_id"], response["model_key"]
        if trial_id not in gold or response["pack_id"] != gold[trial_id]["pack_id"] or (trial_id, model_key) in seen:
            raise AssertionError("unknown or duplicate trial response")
        seen.add((trial_id, model_key))
        if response["mode"] != run_summary["mode"]:
            raise AssertionError("response mode differs from run summary")
        known = {r["record_id"] for r in public[trial_id]["pack"]["records"]}
        outcome = classify(response["response_text"], gold[trial_id], known)
        results.append({"trial_id": trial_id, "model_key": model_key,
                        "industry": gold[trial_id]["industry"], "family": gold[trial_id]["family"],
                        "outcome": outcome})
    if len(results) != run_summary["completed_calls"]:
        raise AssertionError("response count differs from run summary")
    if run_summary["mode"] == "fake" and len(results) != 200:
        raise AssertionError("fake dry run must exercise all 200 calls")
    grouped = defaultdict(Counter)
    for result in results:
        for key in (result["model_key"], f"{result['model_key']}|{result['industry']}|{result['family']}"):
            grouped[key][result["outcome"]] += 1
    report = {"mode": run_summary["mode"], "interpretation": "plumbing only; not a preparer error estimate"
              if run_summary["mode"] == "fake" else "observed trial responses, conditional on selected CR-06 packs",
              "planned_calls": run_summary["planned_calls"], "completed_calls": len(results),
              "denominator_calls": len(results),
              "usable_wrong_drafts": sum(r["outcome"] == "WRONG_VALUE" for r in results),
              "pending_uncertain_calls": run_summary.get("pending_uncertain_calls", 0),
              "response_sha256": sha256_file(responses_path),
              "by_model_and_stratum": {key: {outcome: counter[outcome] for outcome in OUTCOMES}
                                       for key, counter in sorted(grouped.items())}}
    return report


def render(report: dict) -> str:
    lines = ["# Part E trial dry-run score" if report["mode"] == "fake" else "# Part E paid trial score", "",
             f"Mode: **{report['mode']}**. {report['interpretation'].capitalize()}. Completed {report['completed_calls']} of {report['planned_calls']} planned calls.", "",
             "| Model or stratum | Correct value + citation | Correct value, wrong citation | Wrong value | Abstain | Invalid output |",
             "|---|---:|---:|---:|---:|---:|"]
    for key, values in report["by_model_and_stratum"].items():
        lines.append("| " + key.replace("|", " / ") + " | " + " | ".join(str(values[name]) for name in OUTCOMES) + " |")
    lines += ["", f"Usable wrong drafts: {report['usable_wrong_drafts']} of {report['denominator_calls']} scored calls. Only WRONG_VALUE counts; ABSTAIN and INVALID_OUTPUT remain in the denominator.",
              "", "The runner sees only displayed packs. Gold values and required record IDs stay in `private/PART_E_TRIAL_GOLD.jsonl` and are read only by this scorer. Fake-mode outcomes must not be used to estimate preparer error rates.", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--responses", type=Path, default=Path("spike_out/part_e/fake_run_ready/responses.jsonl"))
    parser.add_argument("--out-prefix", type=Path, default=Path("build/spike/trial/FAKE_DRY_RUN"))
    args = parser.parse_args()
    root = args.repo_root.resolve()
    responses = args.responses if args.responses.is_absolute() else root / args.responses
    prefix = args.out_prefix if args.out_prefix.is_absolute() else root / args.out_prefix
    report = score(root, responses)
    write_text(prefix.with_suffix(".json"), json.dumps(report, indent=2, sort_keys=True) + "\n")
    write_text(prefix.with_suffix(".md"), render(report))
    print("Part E scorer:", report["mode"], report["completed_calls"], "calls")


if __name__ == "__main__":
    main()
