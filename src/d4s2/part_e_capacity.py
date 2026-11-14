"""Part E: descriptive binder timing and usable-cell capacity from existing spike evidence.

Run ``python -m d4s2.part_e_capacity``. No binder generation or model call.
Primary selection determines the planning estimate; CR-06 is reported separately.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
import statistics
from collections import Counter
from pathlib import Path

from d4s2.fileutil import write_text
from d4s2.part_a import INDUSTRIES, sha256_file

FAMILIES = ("COPY", "AGGREGATE", "ARITHMETIC")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def _timing(rows: list[dict[str, str]]) -> dict:
    result = {}
    for industry in INDUSTRIES:
        seconds = sorted(float(r["seconds"]) for r in rows if r["industry"] == industry)
        if not seconds:
            raise AssertionError(f"no timing rows for {industry}")
        result[industry] = {"binders": len(seconds), "mean_seconds": round(statistics.mean(seconds), 3),
                            "median_seconds": round(statistics.median(seconds), 3),
                            "min_seconds": seconds[0], "max_seconds": seconds[-1],
                            "per_binder_seconds": seconds}
    return result


def _yield(rows: list[dict], manifest: list[dict[str, str]]) -> dict:
    counts = Counter((r["industry"], int(r["seed"]), r["family"]) for r in rows
                     if r["class"] == "SOLVED_MATCH" and r["tag"] is None)
    expected = {(r["industry"], int(r["seed"])) for r in manifest}
    if {(r["industry"], int(r["seed"])) for r in rows} != expected:
        raise AssertionError("audit results and DEV manifest cover different binders")
    per_binder = []
    for industry, seed in sorted(expected):
        family = {name: counts[(industry, seed, name)] for name in FAMILIES}
        per_binder.append({"industry": industry, "seed": seed, "family": family,
                           "usable_total": sum(family.values()), "has_six": sum(family.values()) >= 6})
    summary = {}
    for industry in INDUSTRIES:
        subset = [r for r in per_binder if r["industry"] == industry]
        summary[industry] = {"binders": len(subset), "six_cell_binders": sum(r["has_six"] for r in subset),
                             "total_usable": sum(r["usable_total"] for r in subset),
                             "mean_usable_per_binder": round(statistics.mean(r["usable_total"] for r in subset), 3),
                             "min_usable_per_binder": min(r["usable_total"] for r in subset),
                             "max_usable_per_binder": max(r["usable_total"] for r in subset),
                             "family": {name: {"total": sum(r["family"][name] for r in subset),
                                               "mean_per_binder": round(statistics.mean(r["family"][name] for r in subset), 3),
                                               "min": min(r["family"][name] for r in subset),
                                               "max": max(r["family"][name] for r in subset)} for name in FAMILIES}}
    return {"per_binder": per_binder, "summary": summary}


def _generation(rows: list[dict[str, str]]) -> dict:
    seen = set()
    summary = {}
    for industry in INDUSTRIES:
        subset = [r for r in rows if r["industry"] == industry]
        identifiers = [(r["industry"], int(r["seed"])) for r in subset]
        if len(identifiers) != len(set(identifiers)) or any(i in seen for i in identifiers):
            raise AssertionError("duplicate generation attempt")
        seen.update(identifiers)
        ok = sum(r["outcome"] == "ok" for r in subset)
        failed = sum(r["outcome"] == "failed" for r in subset)
        if ok + failed != len(subset):
            raise AssertionError("unknown generator outcome")
        summary[industry] = {"attempts": len(subset), "successes": ok, "failures": failed,
                             "observed_success_fraction": f"{ok}/{len(subset)}"}
    return summary


def calculate(root: Path) -> dict:
    spike = root / "build/spike"
    inputs = {"dev_manifest": spike / "WORLD_MANIFEST_DEV.csv",
              "warm_manifest": spike / "WORLD_MANIFEST_DEV_BUILDER_RERUN.csv",
              "primary_audit": root / "private/AUDIT_RESULTS_DEV.jsonl",
              "cr06_audit": root / "private/AUDIT_RESULTS_DEV_CR06.jsonl",
              "generation_log": spike / "GENERATION_LOG.csv",
              "heldout_generation_log": spike / "GENERATION_LOG_CHECKER_HELDOUT.csv"}
    dev = read_csv(inputs["dev_manifest"])
    warm = read_csv(inputs["warm_manifest"])
    if {(r["industry"], r["seed"]) for r in dev} != {(r["industry"], r["seed"]) for r in warm}:
        raise AssertionError("warm and original manifests cover different binders")
    primary = _yield(read_jsonl(inputs["primary_audit"]), dev)
    cr06 = _yield(read_jsonl(inputs["cr06_audit"]), dev)
    generation = _generation(read_csv(inputs["generation_log"]) + read_csv(inputs["heldout_generation_log"]))
    if sum(v["attempts"] for v in generation.values()) != 66:
        raise AssertionError("generation attempt log is incomplete")
    timing = {"original_first_run": _timing(dev), "warm_rerun": _timing(warm)}
    # The task specifies 60 TEST binders, each with at least six cells. Plan
    # 30 per industry; failed attempts are accounted for separately.
    test = {}
    training = {}
    for industry in INDUSTRIES:
        s = generation[industry]
        success_rate = s["successes"] / s["attempts"]
        p = primary["summary"][industry]
        if p["six_cell_binders"] != p["binders"]:
            raise AssertionError("not every observed primary binder has six usable cells")
        test[industry] = {"required_eligible_binders": 30,
                          "observed_six_cell_fraction": f"{p['six_cell_binders']}/{p['binders']}",
                          "estimated_generation_attempts": math.ceil(30 / success_rate)}
        needed = math.ceil(1000 / p["mean_usable_per_binder"])
        training[industry] = {"target_cells": 1000, "mean_usable_per_successful_binder": p["mean_usable_per_binder"],
                              "estimated_successful_binders": needed,
                              "estimated_generation_attempts": math.ceil(needed / success_rate)}
    result = {"method": "primary observed nondegenerate SOLVED_MATCH cells; equal industry allocation; mean-yield projection, not a guarantee",
              "input_sha256": {name: sha256_file(path) for name, path in inputs.items()},
              "timing": timing, "primary": primary, "secondary_cr06": cr06,
              "generation_outcomes": generation,
              "forecast": {"test_60_binders_six_cells_each": test, "training_2000_cells": training}}
    return result


def render(result: dict) -> str:
    lines = ["# Part E — binder time and capacity", "",
             "Planning basis: the PRIMARY original selection's nondegenerate `SOLVED_MATCH` cells. CR-06 is a secondary sensitivity only. This is a mean-yield estimate, not a guarantee of future sample size.", "",
             "## Seconds per successful binder", "",
             "| Timing run | Industry | n | Mean s | Median s | Min–max s |",
             "|---|---|---:|---:|---:|---:|"]
    for run, by_industry in result["timing"].items():
        for industry, r in by_industry.items():
            lines.append(f"| {run} | {industry} | {r['binders']} | {r['mean_seconds']:.1f} | {r['median_seconds']:.1f} | {r['min_seconds']:.1f}–{r['max_seconds']:.1f} |")
    lines += ["", "The original DEV manifest is the first-run timing record. The rerun used a warm local cache; its shorter times are shown separately. Failed attempts have no recorded duration, so timing cannot be multiplied into a complete wall-clock forecast.", "",
              "## Usable cells per successful binder", "",
              "Usable means a nondegenerate pack with a frozen-solver `SOLVED_MATCH` result. A selected cell with no pack or an ambiguous result is not counted.", "",
              "| Selection | Industry | Binders | COPY total / mean | AGGREGATE total / mean | ARITHMETIC total / mean | Total / mean | At least six |",
              "|---|---|---:|---:|---:|---:|---:|---:|"]
    for selection in ("primary", "secondary_cr06"):
        for industry, r in result[selection]["summary"].items():
            family = " | ".join(f"{r['family'][f]['total']} / {r['family'][f]['mean_per_binder']:.1f}" for f in FAMILIES)
            lines.append(f"| {selection} | {industry} | {r['binders']} | {family} | {r['total_usable']} / {r['mean_usable_per_binder']:.1f} | {r['six_cell_binders']} / {r['binders']} |")
    lines += ["", "Per-binder, per-family counts are in `PART_E_PER_BINDER.csv`; source hashes and exact inputs are in `PART_E_CAPACITY.json`.", "",
              "## Binder needs under the PRIMARY selection", "",
              "The planned 60 TEST binders are interpreted as 30 per industry, each with at least six usable cells. The 2,000 training cells are allocated 1,000 per industry. These allocations are explicit planning assumptions; the roadmap does not prescribe family quotas.", "",
              "| Purpose | Industry | Successful eligible binders needed | Estimated generation attempts |",
              "|---|---|---:|---:|"]
    for industry in INDUSTRIES:
        t = result["forecast"]["test_60_binders_six_cells_each"][industry]
        lines.append(f"| TEST | {industry} | {t['required_eligible_binders']} | {t['estimated_generation_attempts']} |")
    for industry in INDUSTRIES:
        t = result["forecast"]["training_2000_cells"][industry]
        lines.append(f"| TRAIN | {industry} | {t['estimated_successful_binders']} | {t['estimated_generation_attempts']} |")
    lines += ["", "Generator success fractions combine the existing 54-attempt log with the 12-attempt Part D held-out log; by industry each is 31 successes / 33 attempts. Both logs include stock PBC-validation failures. The projected counts use `ceil(target / observed yield)` and are uncertain with these small samples. The primary pool supports COPY and AGGREGATE; it has no counting ARITHMETIC cells and no staffing COPY cells. The secondary CR-06 numbers must not be used to raise the primary outcome label.", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    root = parser.parse_args().repo_root.resolve()
    result = calculate(root)
    write_text(root / "build/spike/PART_E_CAPACITY.json", json.dumps(result, indent=2, sort_keys=True) + "\n")
    write_text(root / "build/spike/PART_E_CAPACITY.md", render(result))
    original_times = {(r["industry"], int(r["seed"])): r["seconds"]
                      for r in read_csv(root / "build/spike/WORLD_MANIFEST_DEV.csv")}
    warm_times = {(r["industry"], int(r["seed"])): r["seconds"]
                  for r in read_csv(root / "build/spike/WORLD_MANIFEST_DEV_BUILDER_RERUN.csv")}
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=("selection", "industry", "seed", "original_seconds", "warm_seconds",
                                                *FAMILIES, "usable_total", "has_six"),
                            lineterminator="\n")
    writer.writeheader()
    for selection in ("primary", "secondary_cr06"):
        for row in result[selection]["per_binder"]:
            key = (row["industry"], row["seed"])
            writer.writerow({"selection": selection, "industry": row["industry"], "seed": row["seed"],
                             "original_seconds": original_times[key], "warm_seconds": warm_times[key],
                             **row["family"], "usable_total": row["usable_total"], "has_six": row["has_six"]})
    write_text(root / "build/spike/PART_E_PER_BINDER.csv", buffer.getvalue())
    print("Part E capacity: primary usable cells", {i: r["total_usable"] for i, r in result["primary"]["summary"].items()})


if __name__ == "__main__":
    main()
