r"""CR-06 capacity for Study 2: uncapped SOLVED_MATCH yield on the 20 DEV binders and forecasts.

    set PYTHONUTF8=1 && set PYTHONPATH=src
    python -m d4s2.part_e_capacity_r2

Every structurally eligible cell of each DEV binder (no first-six cap) is built, mask-checked, solved
and classified with the frozen audit (``solve_pack`` + ``audit.classify``, as in ``audited_cases``).  CR-06 scope is primary and
the original scope is the sensitivity.  Generation success comes from the DEV log and the held-out
run-2 log.  Writes ``build/spike/CAPACITY_CR06.md`` and ``.json``.  Forecasts are mean-yield
projections, not guarantees.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from collections import Counter
from pathlib import Path

from d4s2.audit import classify
from d4s2.fileutil import write_text
from d4s2.mappable_pool import full_pool_candidates
from d4s2.pack_checks import verify_pack
from d4s2.pack_run import payload_text
from d4s2.packs import BinderContext, build_one
from d4s2.part_a import INDUSTRIES, sha256_file
from d4s2.selection import in_scope, manifest_binders
from d4s2.solver_displayed import solve_pack

FAMILIES = ("COPY", "AGGREGATE", "ARITHMETIC")
SCOPES = ("cr06", "original")
TEST_BINDERS_PER_INDUSTRY, TEST_MIN_CELLS, TRAIN_CELLS = 30, 6, 2000


def classify_binder(root: Path, industry: str, seed: int) -> list[dict]:
    ctx = BinderContext(root, industry, seed)
    rows = []
    for candidate in full_pool_candidates(root, industry, seed):
        row = {"industry": industry, "seed": seed, "family": candidate["family"],
               "cr06": in_scope(ctx, candidate), "status": None, "tag": "", "class": ""}
        try:
            result = build_one(ctx, candidate)
        except Exception as error:  # noqa: BLE001 - counted, not fatal
            rows.append({**row, "status": f"BUILDER_EXCLUDED:{type(error).__name__}"})
            continue
        if result["status"] != "BUILT":
            rows.append({**row, "status": f"UNMAPPED:{result['reason']}"})
            continue
        if verify_pack(ctx.tables, result["payload"], result["gold"]):
            rows.append({**row, "status": "MASKING_EXCLUDED"})
            continue
        category = classify(result["gold"], solve_pack(json.loads(payload_text(result["payload"]))))["class"]
        rows.append({**row, "status": "BUILT", "tag": result["gold"].get("tag") or "", "class": category})
    return rows


def _usable(row: dict) -> bool:
    return row["status"] == "BUILT" and row["class"] == "SOLVED_MATCH" and row["tag"] != "ARITHMETIC_DEGENERATE"


def _generation(root: Path) -> dict:
    out = {}
    with (root / "build/spike/GENERATION_LOG.csv").open(encoding="utf-8", newline="") as stream:
        dev = list(csv.DictReader(stream))
    with (root / "build/spike/part_d_heldout_r2/generation_log.csv").open(encoding="utf-8", newline="") as stream:
        held = [r for r in csv.DictReader(stream) if r["status"] in ("GENERATED", "GENERATION_FAILED")]
    for industry in INDUSTRIES:
        ok = sum(r["industry"] == industry and r["outcome"] == "ok" for r in dev)
        ok += sum(r["industry"] == industry and r["status"] == "GENERATED" for r in held)
        attempts = sum(r["industry"] == industry for r in dev) + sum(r["industry"] == industry for r in held)
        out[industry] = {"attempts": attempts, "successes": ok, "success_rate": round(ok / attempts, 4)}
    return out


def calculate(root: Path, rows: list[dict]) -> dict:
    generation = _generation(root)
    binders = sorted({(r["industry"], r["seed"]) for r in rows})
    result = {"method": "uncapped: every structurally eligible DEV cell built, mask-checked, solved and audited; "
                        "usable = SOLVED_MATCH and not ARITHMETIC_DEGENERATE; mean-yield projection, not a guarantee",
              "binders": len(binders), "generation": generation, "scopes": {}}
    for scope in SCOPES:
        subset = [r for r in rows if scope == "original" or r["cr06"]]
        table = []
        for industry in INDUSTRIES:
            for family in FAMILIES:
                part = [r for r in subset if (r["industry"], r["family"]) == (industry, family)]
                n = sum(1 for b in binders if b[0] == industry)
                table.append({"industry": industry, "family": family, "eligible": len(part),
                              "built": sum(r["status"] == "BUILT" for r in part),
                              "solved_match": sum(r["class"] == "SOLVED_MATCH" for r in part),
                              "usable": sum(_usable(r) for r in part),
                              "usable_per_binder": round(sum(_usable(r) for r in part) / n, 2),
                              "not_built": dict(Counter(r["status"] for r in part if r["status"] != "BUILT")),
                              "other_classes": dict(Counter(r["class"] for r in part if r["status"] == "BUILT" and r["class"] != "SOLVED_MATCH"))})
        result["scopes"][scope] = {"table": table}
        for view in ("uncapped", "capped"):
            result["scopes"][scope][f"forecast_{view}"] = _forecast(subset, binders, generation, view == "capped")
    result["input_sha256"] = {"dev_manifest": sha256_file(root / "build/spike/WORLD_MANIFEST_DEV.csv"),
                              "generation_log": sha256_file(root / "build/spike/GENERATION_LOG.csv"),
                              "heldout_r2_generation_log": sha256_file(root / "build/spike/part_d_heldout_r2/generation_log.csv")}
    return result


def _per_binder(subset: list[dict], binder: tuple, capped: bool) -> int:
    """Usable cells of one binder; capped = Study 2 rule, first six eligible per family, no replacement."""
    total = 0
    for family in FAMILIES:
        cells = [r for r in subset if (r["industry"], r["seed"], r["family"]) == (*binder, family)]
        total += sum(_usable(r) for r in (cells[:6] if capped else cells))
    return total


def _forecast(subset: list[dict], binders: list[tuple], generation: dict, capped: bool) -> dict:
    forecast = {}
    for industry in INDUSTRIES:
        per = [_per_binder(subset, b, capped) for b in binders if b[0] == industry]
        rate = generation[industry]["success_rate"]
        six = sum(v >= TEST_MIN_CELLS for v in per) / len(per)
        mean = statistics.mean(per)
        train_binders = math.ceil(TRAIN_CELLS / 2 / mean) if mean else None
        forecast[industry] = {
            "usable_per_binder": {"mean": round(mean, 2), "min": min(per), "max": max(per)},
            "binders_with_6_usable": f"{sum(v >= TEST_MIN_CELLS for v in per)}/{len(per)}",
            "test_attempts_for_30_binders": math.ceil(TEST_BINDERS_PER_INDUSTRY / (rate * six)) if six else None,
            "train_binders_for_1000_cells": train_binders,
            "train_attempts_for_1000_cells": math.ceil(train_binders / rate) if train_binders else None,
        }
    return forecast


def render(r: dict) -> str:
    lines = ["# Study 2 capacity under CR-06", "",
             f"Generated by `src/d4s2/part_e_capacity_r2.py` on the {r['binders']} DEV binders. {r['method']}.", "",
             "## Generation success", "", "| Industry | Attempts | Successes | Rate |", "|---|---:|---:|---:|"]
    lines += [f"| {i} | {g['attempts']} | {g['successes']} | {g['success_rate']:.1%} |" for i, g in r["generation"].items()]
    lines += ["", "Sources: `GENERATION_LOG.csv` (DEV) and `part_d_heldout_r2/generation_log.csv` (held-out run 2).", ""]
    for scope, label in (("cr06", "CR-06 (primary)"), ("original", "Original scope (sensitivity)")):
        s = r["scopes"][scope]
        lines += [f"## {label}", "", "| Industry | Family | Eligible | Built | SOLVED_MATCH | Usable | Usable / binder | Not built | Other solver classes |",
                  "|---|---|---:|---:|---:|---:|---:|---|---|"]
        for t in s["table"]:
            lines.append(f"| {t['industry']} | {t['family']} | {t['eligible']} | {t['built']} | {t['solved_match']} | {t['usable']} | "
                         f"{t['usable_per_binder']} | {', '.join(f'{k} {v}' for k, v in t['not_built'].items()) or '—'} | "
                         f"{', '.join(f'{k} {v}' for k, v in t['other_classes'].items()) or '—'} |")
        for view, title in (("capped", "Study 2 rule: first six eligible per family, no replacement"), ("uncapped", "Uncapped: every eligible cell")):
            lines += ["", f"**Forecast, {title}**", "",
                      "| Industry | Usable per binder (mean, min–max) | Binders with ≥ 6 | TEST: attempts for 30 binders | TRAIN: binders / attempts for 1,000 cells |",
                      "|---|---|---:|---:|---:|"]
            for i, f in s[f"forecast_{view}"].items():
                u = f["usable_per_binder"]
                lines.append(f"| {i} | {u['mean']} ({u['min']}–{u['max']}) | {f['binders_with_6_usable']} | {f['test_attempts_for_30_binders']} | "
                             f"{f['train_binders_for_1000_cells']} / {f['train_attempts_for_1000_cells']} |")
        lines.append("")
    lines += [("TEST = 60 binders (30 per industry), each with at least 6 usable cells. TRAIN = 2,000 cells split equally by industry. "
              "Attempts divide by the observed generation success rate (and, for TEST, the fraction of binders reaching 6 cells). "
              "These are mean-yield projections, not guarantees; ARITHMETIC_DEGENERATE packs are not usable."), ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    root = args.repo_root.resolve()
    rows = []
    for industry, seed in sorted(manifest_binders(root, "WORLD_MANIFEST_DEV.csv")):
        rows += classify_binder(root, industry, seed)
        print(f"{industry} {seed}: {len(rows)} cells so far", flush=True)
    result = calculate(root, rows)
    write_text(root / "build/spike/CAPACITY_CR06.json", json.dumps(result, indent=2) + "\n")
    write_text(root / "build/spike/CAPACITY_CR06.md", render(result))
    print(render(result))


if __name__ == "__main__":
    main()
