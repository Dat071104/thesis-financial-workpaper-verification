r"""Pack size statistics per family: characters and whitespace tokens per payload (mean, p50, p95, max).

Three sizes per payload: characters of the payload file as written (indent 2), characters of its compact JSON form, and
whitespace-separated tokens of the file text.  p95 is the nearest-rank value (the ceil(0.95 n)-th smallest); p50 is the median.
Runs: PRIMARY (`spike_out/packs/dev`) and CR-06 (`spike_out/packs/dev_cr06`).  The family of a pack is read from the private gold
file; only counts and sizes are written to ``build/spike/PACK_STATS.{md,json}``.
"""

from __future__ import annotations

import argparse
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Any

from d4s2.audit import read_jsonl
from d4s2.fileutil import write_text

RUNS = {"PRIMARY (original selection)": "dev", "CR-06 selection": "dev_cr06"}
MEASURES = (("characters_file", "Characters (file as written)"), ("characters_compact", "Characters (compact JSON)"),
            ("tokens", "Whitespace tokens (file text)"))


def summary(values: list[int]) -> dict[str, float]:
    ordered = sorted(values)
    return {"n": len(ordered), "mean": round(statistics.mean(ordered), 1), "p50": statistics.median(ordered),
            "p95": ordered[math.ceil(0.95 * len(ordered)) - 1], "max": ordered[-1]}


def stats_for(repo_root: Path, label: str) -> dict[str, dict[str, dict[str, float]]]:
    gold = {g["pack_id"]: g for g in read_jsonl(repo_root / "private" / f"PACK_GOLD_{label.upper()}.jsonl")}
    sizes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for pack_id, record in gold.items():
        text = (repo_root / "spike_out" / "packs" / label / f"{pack_id}.json").read_text(encoding="utf-8")
        compact = json.dumps(json.loads(text), ensure_ascii=False, separators=(",", ":"))
        for family in (record["family"], "ALL"):
            sizes[family]["characters_file"].append(len(text))
            sizes[family]["characters_compact"].append(len(compact))
            sizes[family]["tokens"].append(len(text.split()))
    return {family: {m: summary(v) for m, v in measures.items()} for family, measures in sizes.items()}


def render(all_stats: dict[str, dict[str, Any]]) -> str:
    lines = ["# P-GEN-1 C2: pack size (characters and whitespace tokens per payload)", "",
             "One row per family (both industries together) and one for all packs. p95 is the nearest-rank value; p50 is the median. "
             "Study 3 needs these numbers to plan prompt length; the compact column is closest to what a model API would count. "
             "In the PRIMARY run the ARITHMETIC row is the 60 staffing ARITHMETIC_DEGENERATE packs only (manufacturing ARITHMETIC has no pack there).", ""]
    for run, stats in all_stats.items():
        lines += [f"## {run}", "", "| Family | Packs | Measure | mean | p50 | p95 | max |", "|---|---:|---|---:|---:|---:|---:|"]
        for family in ("COPY", "AGGREGATE", "ARITHMETIC", "ALL"):
            if family not in stats:
                continue
            for key, title in MEASURES:
                s = stats[family][key]
                lines.append(f"| {family} | {s['n']} | {title} | {s['mean']} | {s['p50']} | {s['p95']} | {s['max']} |")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    root = parser.parse_args().repo_root.resolve()
    all_stats = {run: stats_for(root, label) for run, label in RUNS.items()}
    write_text(root / "build" / "spike" / "PACK_STATS.json", json.dumps(all_stats, indent=2, sort_keys=True) + "\n")
    text = render(all_stats)
    write_text(root / "build" / "spike" / "PACK_STATS.md", text)
    print(text)


if __name__ == "__main__":
    main()
