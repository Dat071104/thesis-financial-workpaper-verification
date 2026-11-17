"""Part D DEV and one-shot held-out checker comparison.

Run ``python -m d4s2.checker_assay dev`` before the checker freeze, then
``python -m d4s2.checker_assay heldout`` after CHECKER_FREEZE.json is committed.
Only aggregate reports leave the ignored local case and decision directory.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import UTC, datetime
import json
from pathlib import Path
import subprocess
import time

from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

from d4s2.checker_cases import cases_from_pack, load_dev_cases
from d4s2.checker_part_d import check_v1_adapter, check_v15, check_v2
from d4s2.fileutil import write_text
from d4s2.gen_keep import run_synthetic_binder_keep
from d4s2.pack_checks import verify_pack
from d4s2.packs import BinderContext, build_one
from d4s2.part_a import INDUSTRIES, _manifest_row, _write_manifest, sha256_file
from d4s2.selection import select

CHECKERS = {"v1": check_v1_adapter, "v1.5": check_v15, "v2": check_v2}
FREEZE_PATHS = {
    "v1": "src/d4/evidence/checker.py",
    "v1.5": "src/d4s2/checker_part_d.py",
    "v2": "src/d4s2/checker_part_d.py",
    "case_builder": "src/d4s2/checker_cases.py",
    "assay": "src/d4s2/checker_assay.py",
}


def _git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()


def verify_freeze(root: Path) -> dict:
    receipt_path = root / "build/spike/CHECKER_FREEZE.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    if receipt["files"].keys() != FREEZE_PATHS.keys():
        raise AssertionError("freeze receipt file set differs from assay")
    for name, path in FREEZE_PATHS.items():
        entry = receipt["files"][name]
        if entry["path"] != path or entry["sha256"] != sha256_file(root / path):
            raise AssertionError(f"frozen {name} file has changed")
    _git(root, "merge-base", "--is-ancestor", receipt["code_commit"], "HEAD")
    if _git(root, "status", "--porcelain", "--", *set(FREEZE_PATHS.values())):
        raise AssertionError("frozen assay files have uncommitted changes")
    if _git(root, "ls-files", "--error-unmatch", "build/spike/CHECKER_FREEZE.json") != "build/spike/CHECKER_FREEZE.json":
        raise AssertionError("freeze receipt is not committed")
    if _git(root, "status", "--porcelain", "--", "build/spike/CHECKER_FREEZE.json"):
        raise AssertionError("freeze receipt has uncommitted changes")
    return receipt


def score(cases: list[dict], local: Path, label: str) -> dict:
    if len(cases) < 200 or len({c["case_id"] for c in cases}) != len(cases):
        raise AssertionError("assay needs at least 200 distinct cases")
    local.mkdir(parents=True, exist_ok=False)
    decisions = []
    for case in cases:
        decisions.append({"case_id": case["case_id"], "case_type": case["case_type"],
                          "family": case["family"], "industry": case["industry"],
                          "truth": case["truth"],
                          "accepted": {name: checker(case) for name, checker in CHECKERS.items()}})
    write_text(local / "cases.jsonl", "".join(json.dumps(c, sort_keys=True) + "\n" for c in cases))
    write_text(local / "decisions.jsonl", "".join(json.dumps(d, sort_keys=True) + "\n" for d in decisions))
    table: dict[str, dict[str, dict]] = {}
    for name in CHECKERS:
        groups = defaultdict(list)
        for row in decisions:
            groups[row["case_type"]].append(row)
        table[name] = {}
        for kind, rows in sorted(groups.items()):
            false_support = sum(not r["truth"] and r["accepted"][name] for r in rows)
            false_reject = sum(r["truth"] and not r["accepted"][name] for r in rows)
            table[name][kind] = {"cases": len(rows), "truth": rows[0]["truth"],
                                 "false_support": false_support, "false_reject": false_reject,
                                 "error_rate": round((false_reject if rows[0]["truth"] else false_support) / len(rows), 6)}
    summary = {}
    for name in CHECKERS:
        wrong = [r for r in decisions if not r["truth"]]
        genuine = [r for r in decisions if r["truth"]]
        summary[name] = {"wrong_cases": len(wrong),
                         "false_support": sum(r["accepted"][name] for r in wrong),
                         "false_support_rate": round(sum(r["accepted"][name] for r in wrong) / len(wrong), 6),
                         "genuine_cases": len(genuine),
                         "false_reject": sum(not r["accepted"][name] for r in genuine),
                         "false_reject_rate": round(sum(not r["accepted"][name] for r in genuine) / len(genuine), 6)}
    return {"label": label, "case_count": len(cases), "case_types": dict(Counter(c["case_type"] for c in cases)),
            "summary": summary, "by_case_type": table,
            "local_cases_sha256": sha256_file(local / "cases.jsonl"),
            "local_decisions_sha256": sha256_file(local / "decisions.jsonl")}


def render(result: dict) -> str:
    lines = [f"# Part D checker assay: {result['label']}", "",
             f"Cases: {result['case_count']}. False support means a wrong claim was accepted; false reject means a genuine cited value was rejected.",
             "", "| Checker | Wrong accepted / wrong cases | Rate | Genuine rejected / genuine cases | Rate |",
             "|---|---:|---:|---:|---:|"]
    for name, row in result["summary"].items():
        lines.append(f"| {name} | {row['false_support']} / {row['wrong_cases']} | {row['false_support_rate']:.1%} | {row['false_reject']} / {row['genuine_cases']} | {row['false_reject_rate']:.1%} |")
    lines += ["", "| Checker | Case type | Truth | Errors / cases | Rate |", "|---|---|---|---:|---:|"]
    for name, groups in result["by_case_type"].items():
        for kind, row in groups.items():
            errors = row["false_reject"] if row["truth"] else row["false_support"]
            lines.append(f"| {name} | {kind} | {'genuine' if row['truth'] else 'wrong'} | {errors} / {row['cases']} | {row['error_rate']:.1%} |")
    lines += ["", "Cases are deterministic constructions from displayed eight-record packs. `real_operand` is a genuine cited operand value, not the target aggregate. `wrong_column` changes the requested column; `nearby_number` adds an adjacent decoy field with the same number; `wrong_account` and `wrong_period` alter the claim, while source period context stays fixed. `far_label` supplies the target key in distant title context around a distractor row. This measures the stated failure modes on synthetic FAB packs, not a population rate for live audit work.",
              "", "v1.5 supports VALUE only; rejection of genuine COMPUTED results is counted as false rejection. v2 supports both VALUE and COMPUTED. Full cases and decisions are local under `spike_out/checker/` and are not committed.", ""]
    return "\n".join(lines)


def heldout_cases(root: Path) -> tuple[list[dict], list[dict]]:
    cases, manifest_rows = [], []
    next_seed = 7_100_200
    for industry in INDUSTRIES:
        done = 0
        while done < 5:
            seed = next_seed
            next_seed += 1
            if seed > 7_100_299:
                raise AssertionError("held-out seed range exhausted")
            binder = root / "spike_out/dev" / f"{industry}_{seed}"
            started = time.perf_counter()
            try:
                run_synthetic_binder_keep(
                    SyntheticBinderConfig(industry, seed, binder, run_id=f"pgen1-heldout-{industry}-{seed}"),
                    root / "private", allowed_seed_ranges=("held_out",))
            except Exception as error:
                print(f"held-out generation failed {industry} {seed}: {type(error).__name__}: {error}", flush=True)
                continue
            manifest_rows.append(_manifest_row(root, industry, seed, time.perf_counter() - started))
            ctx = BinderContext(root, industry, seed)
            for candidate in select(root, ctx, scoped=True):
                result = build_one(ctx, candidate)
                if result["status"] != "BUILT":
                    continue
                problems = verify_pack(ctx.tables, result["payload"], result["gold"])
                if problems:
                    raise AssertionError(f"{result['pack_id']} masking violation: {problems}")
                cases.extend(cases_from_pack(result["payload"], result["gold"]))
            done += 1
            print(f"held-out binder {industry} {seed}: {len(cases)} cumulative cases", flush=True)
    if len(manifest_rows) != 10 or len(cases) < 200:
        raise AssertionError(f"held-out insufficient: {len(manifest_rows)} binders, {len(cases)} cases")
    _write_manifest(root / "build/spike/WORLD_MANIFEST_CHECKER_HELDOUT.csv", manifest_rows)
    return cases, manifest_rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("phase", choices=("dev", "heldout"))
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    root = args.repo_root.resolve()
    local = root / "spike_out/checker" / args.phase
    if local.exists():
        raise FileExistsError(f"assay already run: {local}")
    if args.phase == "dev":
        cases = load_dev_cases(root)
        result = score(cases, local, "DEV CR-06")
    else:
        receipt = verify_freeze(root)
        # Write an early marker so an interrupted held-out run cannot be mistaken for unused data.
        local.mkdir(parents=True, exist_ok=False)
        write_text(local / "STARTED.json", json.dumps({"time_utc": datetime.now(UTC).isoformat(),
                  "freeze_code_commit": receipt["code_commit"]}, indent=2) + "\n")
        cases, binders = heldout_cases(root)
        # score needs an absent destination; retain the STARTED marker in the parent.
        result = score(cases, local / "scored", "HELD-OUT CR-06")
        result["binder_count"] = len(binders)
        result["seeds"] = [{"industry": r["industry"], "seed": int(r["seed"])} for r in binders]
        result["freeze_code_commit"] = receipt["code_commit"]
    name = "CHECKER_DEV" if args.phase == "dev" else "CHECKER_HELDOUT"
    write_text(root / "build/spike" / f"{name}.json", json.dumps(result, indent=2, sort_keys=True) + "\n")
    write_text(root / "build/spike" / f"{name}.md", render(result))
    print(f"{name}: {result['case_count']} cases; {result['summary']}", flush=True)


if __name__ == "__main__":
    main()
