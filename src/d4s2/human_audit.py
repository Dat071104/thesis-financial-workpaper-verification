r"""HUMAN_AUDIT_150: 150 SOLVED_MATCH cells for a later human check, with a sealed key.

Strata are the five non-degenerate family x industry combinations (30 cells each); ARITHMETIC_DEGENERATE cells are
not audited.  Cells come from the PRIMARY run first; a stratum with fewer than 30 PRIMARY matches is topped up from cells
that exist only in the CR-06 selection (tag CR06_ONLY, sealed key only).  Order inside a stratum and the order of the items
follow SHA-256 with a fixed seed.  ITEMS.html shows task text and pack only: no gold, no tag, no family name, no pack id.

    python -m d4s2.human_audit
        -> spike_out/HUMAN_AUDIT_150/ITEMS.html     (what the human sees)
        -> private/HUMAN_AUDIT_150_KEY.csv          (sealed: gold, run tag, solver answer, operand records)
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import io
import json
from pathlib import Path
from typing import Any

from d4s2.audit import read_jsonl
from d4s2.fileutil import write_text

SEED = 20261112
PER_STRATUM = 30
STRATA = (("manufacturing", "COPY"), ("manufacturing", "AGGREGATE"), ("manufacturing", "ARITHMETIC"),
          ("staffing_services", "COPY"), ("staffing_services", "AGGREGATE"))
KEY_FIELDS = ("item", "pack_id", "run_tag", "industry", "family", "seed", "key", "gold_value", "solver_answer",
              "true_record_ids", "required_record_ids")


def rank(*parts: Any) -> int:
    return int(hashlib.sha256("|".join(str(p) for p in (SEED, *parts)).encode("utf-8")).hexdigest(), 16)


def choose(repo_root: Path) -> list[dict[str, Any]]:
    private = repo_root / "private"
    primary = {(r["industry"], r["family"], r["pack_id"]): r for r in read_jsonl(private / "AUDIT_RESULTS_DEV.jsonl")}
    primary_cells = {(r["industry"], r["seed"], r["family"], r["key"]) for r in primary.values()}
    cr06 = [r for r in read_jsonl(private / "AUDIT_RESULTS_DEV_CR06.jsonl")
            if (r["industry"], r["seed"], r["family"], r["key"]) not in primary_cells]
    gold = {g["pack_id"]: g for g in read_jsonl(private / "PACK_GOLD_DEV.jsonl") + read_jsonl(private / "PACK_GOLD_DEV_CR06.jsonl")}
    chosen: list[dict[str, Any]] = []
    for industry, family in STRATA:
        def usable(rows):
            return sorted((r for r in rows if r["industry"] == industry and r["family"] == family
                           and r["class"] == "SOLVED_MATCH" and r["tag"] is None), key=lambda r: rank("stratum", r["pack_id"]))
        picked = [{**r, "run_tag": "PRIMARY"} for r in usable(primary.values())[:PER_STRATUM]]
        if len(picked) < PER_STRATUM:
            picked += [{**r, "run_tag": "CR06_ONLY"} for r in usable(cr06)[:PER_STRATUM - len(picked)]]
        if len(picked) < PER_STRATUM:
            raise AssertionError(f"stratum {industry} {family} has only {len(picked)} SOLVED_MATCH cells")
        chosen += picked
    for r in chosen:
        r["gold_record"] = gold[r["pack_id"]]
    chosen.sort(key=lambda r: rank("order", r["pack_id"]))
    for number, r in enumerate(chosen, 1):
        r["item"] = number
    return chosen


def payload_for(repo_root: Path, row: dict[str, Any]) -> dict[str, Any]:
    label = "dev" if row["run_tag"] == "PRIMARY" else "dev_cr06"
    return json.loads((repo_root / "spike_out" / "packs" / label / f"{row['pack_id']}.json").read_text(encoding="utf-8"))


def render_item(number: int, payload: dict[str, Any]) -> str:
    parts = [f'<section class="item" id="item-{number}">', f"<h2>Item {number}</h2>",
             f'<p class="task">{html.escape(payload["task_text"])}</p>']
    for record in payload["records"]:
        parts.append(f'<table><caption>Record {html.escape(record["record_id"])}: {html.escape(record["document"])}'
                     f' / {html.escape(record["sheet"])}</caption>')
        for item in record["fields"]:
            parts.append(f"<tr><th>{html.escape(item['label'])}</th><td>{html.escape(item['value'])}</td></tr>")
        parts.append("</table>")
    parts.append('<p class="answer">Your answer: ______________ &nbsp; Records you used: ______________</p></section>')
    return "\n".join(parts)


STYLE = """body{font-family:Arial,Helvetica,sans-serif;max-width:60rem;margin:1rem auto;padding:0 1rem;color:#111}
section.item{border-top:2px solid #444;margin-top:2rem;padding-top:.5rem}
p.task{font-weight:bold}
table{border-collapse:collapse;margin:.6rem 0;font-size:.85rem;width:100%}
caption{text-align:left;font-weight:bold;padding:.2rem 0}
th,td{border:1px solid #bbb;padding:.15rem .4rem;text-align:left;vertical-align:top}
th{width:30%;background:#f3f3f3;font-weight:normal}
p.answer{margin-top:1rem}"""


def build(repo_root: Path) -> list[dict[str, Any]]:
    rows = choose(repo_root)
    sections = [render_item(r["item"], payload_for(repo_root, r)) for r in rows]
    intro = ("<p>For each item, read the task and the eight records below it, work out the requested figure using only those records, "
             "and write your answer and the records you used. Answers are compared with a sealed key later, after grading.</p>")
    document = ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\"><title>Evidence audit items</title>"
                f"<style>{STYLE}</style></head><body>\n<h1>Evidence audit items</h1>\n{intro}\n" + "\n".join(sections) + "\n</body></html>\n")
    write_text(repo_root / "spike_out" / "HUMAN_AUDIT_150" / "ITEMS.html", document)
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=KEY_FIELDS, lineterminator="\n")
    writer.writeheader()
    for r in sorted(rows, key=lambda r: r["item"]):
        writer.writerow({
            "item": r["item"], "pack_id": r["pack_id"], "run_tag": r["run_tag"], "industry": r["industry"],
            "family": r["family"], "seed": r["seed"], "key": r["key"], "gold_value": r["gold_value"],
            "solver_answer": r["answer"], "true_record_ids": " ".join(r["gold_record"]["true_record_ids"]),
            "required_record_ids": " ".join(r["required"])})
    write_text(repo_root / "private" / "HUMAN_AUDIT_150_KEY.csv", buffer.getvalue())
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    rows = build(parser.parse_args().repo_root.resolve())
    from collections import Counter
    print(len(rows), Counter((r["industry"], r["family"], r["run_tag"]) for r in rows))


if __name__ == "__main__":
    main()
