"""Run the offline Part D run-2 assay on the registered DEV pool."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

from d4s2.case_builder_r2 import CASE_TYPES
from d4s2.case_dev_inputs_r2 import SELECTION_RUNS, load_dev_cases
from d4s2.case_score_r2 import CHECKERS, score_cases
from d4s2.fileutil import write_text

EVIDENCE_TYPES = ("VALUE", "COMPUTED")


def _csv(path: Path, rows: list[dict]) -> None:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    write_text(path, stream.getvalue())


def _group_report(scored: list[dict], split_family: bool = False) -> list[dict]:
    dimensions = ("selection", "evidence_type", "case_type", "checker")
    levels = (SELECTION_RUNS, EVIDENCE_TYPES, CASE_TYPES, CHECKERS)
    if split_family:
        dimensions += ("family",)
        levels += (("COPY", "AGGREGATE", "ARITHMETIC"),)
    grouped: dict[tuple, list[dict]] = defaultdict(list)
    for row in scored:
        grouped[tuple(row[field] for field in dimensions)].append(row)
    report = []
    for group in product(*levels):
        metadata = dict(zip(dimensions, group, strict=True))
        rows = grouped[group]
        supported = metadata["checker"] != "v1.5" or metadata["evidence_type"] != "COMPUTED"
        record = {
            **metadata, "status": "scored" if rows else "no cases",
            "cases": len(rows), "accepted": "", "rejected": "", "errors": "", "error_rate_pct": "",
        }
        if not supported:
            record["status"] = "not supported"
        elif rows:
            accepted, errors = sum(row["accepted"] for row in rows), sum(row["error"] for row in rows)
            record.update(accepted=accepted, rejected=len(rows) - accepted, errors=errors,
                          error_rate_pct=f"{100 * errors / len(rows):.2f}")
        report.append(record)
    return report


def _counterexamples(scored: list[dict], cases_by_id: dict) -> list[dict]:
    examples = []
    for checker in CHECKERS:
        errors = [row for row in scored if row["checker"] == checker and row["error"]]
        first_by_group = {}
        for row in errors:
            first_by_group.setdefault((row["case_type"], row["selection"], row["family"]), row)
        first_ids = {row["case_id"] for row in first_by_group.values()}
        ordered = list(first_by_group.values()) + [row for row in errors if row["case_id"] not in first_ids]
        for row in ordered[:10]:
            case = cases_by_id[row["case_id"]]
            examples.append({
                **row, "requested_field": case["requested_field"], "claim_value": case["claim_value"],
                "citations": json.dumps(case["citations"], ensure_ascii=False, separators=(",", ":")),
            })
    return examples


def _case_evidence(local: Path, cases: list[dict], scored: list[dict]) -> list[dict]:
    def dump(name: str, rows: list[dict]) -> dict:
        data = "".join(json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
                       for row in rows)
        encoded = data.encode("utf-8")
        if len(encoded) >= 5_000_000:
            raise ValueError(f"DEV evidence shard too large: {name}")
        write_text(local / name, data)
        return {"file": name, "rows": len(rows), "sha256": hashlib.sha256(encoded).hexdigest()}

    index = [
        dump(f"cases_{offset // 100 + 1:02d}.jsonl", cases[offset:offset + 100])
        for offset in range(0, len(cases), 100)
    ]
    index.append(dump("decisions.jsonl", scored))
    return index


def run(root: Path, local_output: Path | None = None) -> dict:
    report = root / "build" / "spike" / "part_d_dev_r2"
    local = local_output or root / "spike_out" / "checker_r2" / "dev"
    local.mkdir(parents=True, exist_ok=True)
    cases, funnel = load_dev_cases(root)
    cases_by_id = {case["case_id"]: case for case in cases}
    if len(cases_by_id) != len(cases):
        raise ValueError("Duplicate DEV case ID")
    scored = score_cases(cases)
    case_evidence = _case_evidence(local, cases, scored)
    _csv(report / "pack_funnel.csv", funnel)
    _csv(report / "checker_table.csv", _group_report(scored))
    _csv(report / "checker_table_by_family.csv", _group_report(scored, split_family=True))
    _csv(report / "counterexamples.csv", _counterexamples(scored, cases_by_id))
    _csv(report / "dev_case_receipts.csv", case_evidence)
    totals = []
    for checker, selection, evidence_type in product(CHECKERS, SELECTION_RUNS, EVIDENCE_TYPES):
        rows = [row for row in scored if (row["checker"], row["selection"], row["evidence_type"])
                == (checker, selection, evidence_type)]
        positives, negatives = ([row for row in rows if row["truth"] == truth] for truth in (True, False))
        supported = checker != "v1.5" or evidence_type != "COMPUTED"
        totals.append({
            "checker": checker, "selection": selection, "evidence_type": evidence_type,
            "true_cases": len(positives), "false_cases": len(negatives),
            "false_rejects": sum(row["error"] for row in positives) if supported else None,
            "false_accepts": sum(row["error"] for row in negatives) if supported else None,
            "status": "scored" if supported else "not supported",
        })
    summary = {
        "cases": len(cases), "scored": sum(row["accepted"] is not None for row in scored),
        "counterexamples_available": dict(Counter(row["checker"] for row in scored if row["error"])),
        "column_origins": dict(Counter(case["column_origin"] for case in cases if case["case_type"] == "wrong_column")),
        "totals": totals,
    }
    write_text(report / "summary.json", json.dumps(summary, indent=2) + "\n")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--local-output", type=Path, help="directory for the full DEV cases and decisions")
    args = parser.parse_args()
    print(json.dumps(run(args.repo_root.resolve(), args.local_output), indent=2))


if __name__ == "__main__":
    main()
