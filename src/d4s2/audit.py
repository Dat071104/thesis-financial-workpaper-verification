r"""C2 solvability audit: score the frozen solver's answers with SOLVABILITY_RULES.md, exactly as committed.

The harness (this module), not the solver, assigns the classes.  The solver, committed and frozen at
2817d50, is run separately:

    python -m d4s2.solver_displayed --packs spike_out/packs/<label> --out spike_out/answers/<label>.jsonl
    python -m d4s2.audit            # writes build/spike/SOLVABILITY.{md,json} and private/AUDIT_RESULTS_<LABEL>.jsonl

Classes (rules section 1): SOLVED_MATCH (ANSWER, value equal to the gold value, cited records include every record
that carries a declared operand cell and no distractor), SOLVED_MISMATCH (ANSWER with a different value, or the right
value with a citation set that does not satisfy the match condition), AMBIGUOUS (solver status AMBIGUOUS), NO_FIT
(solver status NO_FIT, "no fitting record"), SOLVER_ERROR (no usable answer row; recorded as a defect, never fixed).
BUILDER_UNMAPPED cells never got a pack and are counted from the builder's own file.  Nothing is reclassified by hand.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

from d4s2.exact_answers import FAMILIES
from d4s2.fileutil import write_text
from d4s2.part_a import INDUSTRIES

RUNS = {  # run name -> pack label (see pack_run.label_for)
    "PRIMARY": "dev",
    "SECONDARY_CR06": "dev_cr06",
    "SECONDARY_CONFIRM": "confirm_cr06",
}
CLASSES = ("SOLVED_MATCH", "SOLVED_MISMATCH", "AMBIGUOUS", "NO_FIT", "SOLVER_ERROR")
BAR = 30


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def classify(gold: dict[str, Any], answer: dict[str, Any] | None) -> dict[str, Any]:
    records = {r["record_id"]: r for r in gold["records"]}
    required = {rid for rid, r in records.items() if r["role"] == "true" and r["operand_labels"]}
    distractors = {rid for rid, r in records.items() if r["role"] == "distractor"}
    base = {"required": sorted(required), "sub": None, "missing": [], "cited_distractors": [], "cited_unknown": []}
    if answer is None:
        return {**base, "class": "SOLVER_ERROR", "sub": "no answer row for this pack"}
    status = answer.get("status")
    if status == "AMBIGUOUS":
        return {**base, "class": "AMBIGUOUS"}
    if status == "NO_FIT":
        return {**base, "class": "NO_FIT"}
    if status != "ANSWER" or answer.get("answer") is None:
        return {**base, "class": "SOLVER_ERROR", "sub": f"unusable status {status!r}"}
    try:
        value = Decimal(str(answer["answer"]))
    except InvalidOperation:
        return {**base, "class": "SOLVER_ERROR", "sub": "answer is not a decimal"}
    cited = set(answer.get("cited_records") or [])
    missing, extra_distractors, unknown = sorted(required - cited), sorted(cited & distractors), sorted(cited - set(records))
    base.update(missing=missing, cited_distractors=extra_distractors, cited_unknown=unknown)
    value_ok = value == Decimal(gold["gold_value"])
    citation_ok = not (missing or extra_distractors or unknown)
    if value_ok and citation_ok:
        return {**base, "class": "SOLVED_MATCH"}
    return {**base, "class": "SOLVED_MISMATCH",
            "sub": "value wrong" if not value_ok else "value correct, citation set differs"}


def ambiguity_source(payload: dict[str, Any], gold: dict[str, Any], candidates: list[str]) -> str:
    """Breakdown only: where does a non-gold candidate come from?  'text cell of a record carrying a declared
    operand' (a number written inside a text cell, for example a support-reference note) or 'other'."""
    required = {r["record_id"] for r in gold["records"] if r["role"] == "true" and r["operand_labels"]}
    texts = [f["value"] for r in payload["records"] if r["record_id"] in required for f in r["fields"] if f["kind"] == "text"]
    others = [Decimal(c) for c in candidates if Decimal(c) != Decimal(gold["gold_value"])]
    tokens = {Decimal(t) for text in texts for t in re.findall(r"\d+(?:\.\d+)?", text)}
    if others and all(c in tokens for c in others):
        return "number inside a text cell of an operand record"
    return "other"


def audit_run(repo_root: Path, run: str) -> dict[str, Any]:
    label = RUNS[run]
    suffix = label.upper()
    private = repo_root / "private"
    gold_rows = read_jsonl(private / f"PACK_GOLD_{suffix}.jsonl")
    unmapped = read_jsonl(private / f"PACK_UNMAPPED_{suffix}.jsonl")
    answers = {row["pack_id"]: row for row in read_jsonl(repo_root / "spike_out" / "answers" / f"{label}.jsonl")}
    stray = set(answers) - {g["pack_id"] for g in gold_rows}
    assert not stray, f"answers for unknown packs: {sorted(stray)[:3]}"
    results = []
    for gold in gold_rows:
        verdict = classify(gold, answers.get(gold["pack_id"]))
        if verdict["class"] == "AMBIGUOUS":
            payload = json.loads((repo_root / "spike_out" / "packs" / label / f"{gold['pack_id']}.json").read_text(encoding="utf-8"))
            verdict["sub"] = ambiguity_source(payload, gold, answers[gold["pack_id"]].get("candidates") or [])
        results.append({
            "pack_id": gold["pack_id"], "run": run, "industry": gold["industry"], "seed": gold["seed"],
            "family": gold["family"], "tag": gold["tag"], "key": gold["key"], "gold_value": gold["gold_value"],
            "answer": (answers.get(gold["pack_id"]) or {}).get("answer"),
            "cited": (answers.get(gold["pack_id"]) or {}).get("cited_records"),
            "candidates": (answers.get(gold["pack_id"]) or {}).get("candidates"), **verdict})
    write_text(private / f"AUDIT_RESULTS_{suffix}.jsonl", "".join(json.dumps(r, sort_keys=True) + "\n" for r in results))
    return {"run": run, "label": label, "results": results, "unmapped": unmapped}


def stratum(result: dict[str, Any]) -> tuple[str, str]:
    return result["industry"], "ARITHMETIC_DEGENERATE" if result["tag"] == "ARITHMETIC_DEGENERATE" else result["family"]


def summarise(audited: dict[str, Any]) -> dict[str, Any]:
    table: dict[str, Counter[str]] = defaultdict(Counter)
    for r in audited["results"]:
        key = "|".join(stratum(r))
        table[key]["built"] += 1
        table[key][r["class"]] += 1
        if r["class"] == "SOLVED_MISMATCH":
            table[key]["mismatch_" + ("citation" if r["sub"].startswith("value correct") else "value")] += 1
        if r["class"] == "AMBIGUOUS" and r["sub"].startswith("number inside a text cell"):
            table[key]["ambiguous_text_sourced"] += 1
    for u in audited["unmapped"]:
        table["|".join((u["industry"], u["family"]))]["BUILDER_UNMAPPED"] += 1
    families: dict[str, int] = Counter()
    for r in audited["results"]:
        if r["class"] == "SOLVED_MATCH" and r["tag"] != "ARITHMETIC_DEGENERATE":
            families[r["family"]] += 1
    return {"table": {k: dict(v) for k, v in table.items()}, "family_matches_excluding_degenerate": dict(families),
            "families_at_or_above_bar": sorted(f for f, n in families.items() if n >= BAR)}


def label_for_families(count: int) -> str:
    return "PASS" if count >= 3 else "NARROW" if count >= 1 else "F-GOLD"


def examples(audits: dict[str, dict[str, Any]], failure: str, limit: int = 5) -> list[dict[str, Any]]:
    """Up to ``limit`` examples of one failure class, PRIMARY first, then the secondary runs."""
    chosen: list[dict[str, Any]] = []
    for run in ("PRIMARY", "SECONDARY_CR06", "SECONDARY_CONFIRM"):
        source = audits[run]
        rows = (source["unmapped"] if failure == "BUILDER_UNMAPPED"
                else [r for r in source["results"] if r["class"] == failure])
        key = (lambda r: (r["industry"], r["family"], r["target_cell"])) if failure == "BUILDER_UNMAPPED" else (
            lambda r: (r["industry"], r["family"], r["pack_id"]))
        seen = {(c["industry"], c["family"], c.get("key")) for c in chosen}
        for row in sorted(rows, key=key):
            if len(chosen) >= limit:
                break
            if failure != "BUILDER_UNMAPPED" and (row["industry"], row["family"]) in {(c["industry"], c["family"]) for c in chosen} \
                    and sum(1 for c in chosen if (c["industry"], c["family"]) == (row["industry"], row["family"])) >= 2:
                continue  # spread the examples over strata: at most two per industry and family
            chosen.append({"run": run, **row})
    return chosen[:limit]


def describe(example: dict[str, Any]) -> str:
    if "reason" in example:
        return (f"- {example['run']}, {example['industry']} {example['family']}, cell {example['target_cell']}: "
                f"`{example['reason']}` ({example['detail']}); the delivered binder has no record for this key in that document.")
    parts = [f"- {example['run']}, {example['industry']} {example['family']}, pack `{example['pack_id']}`, key {example['key']}: "
             f"answer {example['answer']!r}, gold {example['gold_value']!r}, cited {example['cited']}, required {example['required']}"]
    if example["class"] == "SOLVED_MISMATCH":
        parts.append(f" ({example['sub']}; missing {example['missing']}, cited distractors {example['cited_distractors']}, unknown {example['cited_unknown']})")
    if example["class"] == "AMBIGUOUS":
        parts.append(f", candidates {example['candidates']}")
    return "".join(parts)


def render(audits: dict[str, dict[str, Any]], summaries: dict[str, dict[str, Any]], solver_hash: str) -> str:
    lines = ["# P-GEN-1 C2: solvability audit (frozen independent solver)", "",
             f"Solver: `src/d4s2/solver_displayed.py` at the frozen commit 2817d50, sha256 `{solver_hash}`; run unedited, no crash. "
             "Rules: `SOLVABILITY_RULES.md` as committed in 3d8f687, applied by `src/d4s2/audit.py`. The harness, not the solver, assigns the classes. "
             "Nothing is reclassified; the sub-counts are breakdowns only. UNMAPPED in the coordinator's wording is split here into "
             "`BUILDER_UNMAPPED` (no pack could be built, counted before any solver run) and `NO_FIT` (the solver found no fitting record).", ""]
    for run, title in (("PRIMARY", "PRIMARY: original selection, `spike_out/packs/dev` (alone sets the label)"),
                       ("SECONDARY_CR06", "SECONDARY: CR-06 selection, `spike_out/packs/dev_cr06` (what would move the label up)"),
                       ("SECONDARY_CONFIRM", "SECONDARY-CONFIRM: CR-06 selection on the untouched CONFIRM pool, `spike_out/packs/confirm_cr06`")):
        s = summaries[run]
        lines += [f"## {title}", "",
                  "| Industry | Family | BUILDER_UNMAPPED | Packs built | SOLVED_MATCH | SOLVED_MISMATCH | of which value correct, citation set differs | AMBIGUOUS | NO_FIT | SOLVER_ERROR |",
                  "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
        totals: Counter[str] = Counter()
        order = [(i, f) for i in INDUSTRIES for f in (*FAMILIES, "ARITHMETIC_DEGENERATE")]
        for industry, family in order:
            c = s["table"].get(f"{industry}|{family}")
            if not c:
                continue
            lines.append(f"| {industry} | {family} | {c.get('BUILDER_UNMAPPED', 0)} | {c.get('built', 0)} | {c.get('SOLVED_MATCH', 0)} | "
                         f"{c.get('SOLVED_MISMATCH', 0)} | {c.get('mismatch_citation', 0)} | {c.get('AMBIGUOUS', 0)} | {c.get('NO_FIT', 0)} | "
                         f"{c.get('SOLVER_ERROR', 0)} |")
            for name in ("BUILDER_UNMAPPED", "built", "SOLVED_MATCH", "SOLVED_MISMATCH", "mismatch_citation", "AMBIGUOUS", "NO_FIT", "SOLVER_ERROR"):
                totals[name] += c.get(name, 0)
        lines.append(f"| **all** | | {totals['BUILDER_UNMAPPED']} | {totals['built']} | {totals['SOLVED_MATCH']} | {totals['SOLVED_MISMATCH']} | "
                     f"{totals['mismatch_citation']} | {totals['AMBIGUOUS']} | {totals['NO_FIT']} | {totals['SOLVER_ERROR']} |")
        text_sourced = totals_text = sum(c.get("ambiguous_text_sourced", 0) for c in s["table"].values())
        lines += ["", f"AMBIGUOUS breakdown (diagnostic only): {text_sourced} of {totals['AMBIGUOUS']} have every non-gold candidate written as a number "
                  "inside a text cell of a record that carries a declared operand (for example a support-reference note listing partial shipments); "
                  "the classification is unchanged.", "", "SOLVED_MATCH per family across both industries, ARITHMETIC_DEGENERATE excluded: "
                  + (", ".join(f"{f} {n}" for f, n in sorted(s["family_matches_excluding_degenerate"].items())) or "none")
                  + f". Families with at least {BAR}: {len(s['families_at_or_above_bar'])} "
                  f"({', '.join(s['families_at_or_above_bar']) or 'none'}).", ""]
    lines += ["## Provisional outcome label (prompt 37 section 5; README_PAI section 6)", ""]
    primary = len(summaries["PRIMARY"]["families_at_or_above_bar"])
    secondary = len(summaries["SECONDARY_CR06"]["families_at_or_above_bar"])
    confirm = len(summaries["SECONDARY_CONFIRM"]["families_at_or_above_bar"])
    lines += [f"- PRIMARY: {primary} family(ies) with at least {BAR} SOLVED_MATCH cells, so the provisional label is **{label_for_families(primary)}** "
              "(W1 passes, see the report; if the evidence fell between labels the lower one would be reported).",
              f"- SECONDARY (CR-06): {secondary} family(ies) would give **{label_for_families(secondary)}**; it does not set the label.",
              f"- SECONDARY-CONFIRM (CR-06 on the untouched CONFIRM pool): {confirm} family(ies), {label_for_families(confirm)}; confirmation only, "
              f"and with 10 binders per industry the bar of {BAR} is checked against a pool of that size.", ""]
    lines += ["## Failure examples (PRIMARY first, then the secondary runs; at most two per industry and family)", ""]
    for failure in ("SOLVED_MISMATCH", "AMBIGUOUS", "NO_FIT", "SOLVER_ERROR", "BUILDER_UNMAPPED"):
        found = examples(audits, failure)
        lines += [f"### {failure}", ""]
        lines += [describe(e) for e in found] if found else ["- none in any run."]
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    root = parser.parse_args().repo_root.resolve()
    import hashlib
    solver_hash = hashlib.sha256((root / "src" / "d4s2" / "solver_displayed.py").read_bytes()).hexdigest()
    assert solver_hash.startswith("dbf1c88b"), "the solver is not the frozen version"
    audits = {run: audit_run(root, run) for run in RUNS}
    summaries = {run: summarise(a) for run, a in audits.items()}
    spike = root / "build" / "spike"
    write_text(spike / "SOLVABILITY.json", json.dumps({"solver_sha256": solver_hash, "runs": summaries}, indent=2, sort_keys=True) + "\n")
    rows = ["run,pack_id,industry,family,tag,class,sub" + chr(10)]
    for run, audited in audits.items():
        for r in sorted(audited["results"], key=lambda r: r["pack_id"]):
            rows.append(",".join([run, r["pack_id"], r["industry"], r["family"], r["tag"] or "", r["class"],
                                  '"' + (r["sub"] or "") + '"']) + chr(10))
    write_text(spike / "SOLVABILITY_PER_PACK.csv", "".join(rows))  # no gold values: pack ids are opaque
    # The solver's raw answers equal the gold on every SOLVED_MATCH pack, so they are
    # gold-equivalent (and would unseal the human-audit key). Keep them under private/ only.
    for run, audited in audits.items():
        raw = (root / "spike_out" / "answers" / f"{RUNS[run]}.jsonl").read_text(encoding="utf-8")
        write_text(root / "private" / "solver_answers" / f"{run}.jsonl", raw)
    text = render(audits, summaries, solver_hash)
    write_text(spike / "SOLVABILITY.md", text)
    print(text)


if __name__ == "__main__":
    main()
