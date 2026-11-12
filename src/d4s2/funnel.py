"""Funnel (Part B kept -> packs built -> BUILDER_UNMAPPED) and CR-02 shortcut rates, counts only.

Reads the private gold and unmapped files written by ``d4s2.pack_run`` and the retained
Part B targets; writes ``build/spike/PACK_FUNNEL_DEV.json`` and ``PACK_FUNNEL_DEV.md``.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from d4s2.exact_answers import FAMILIES
from d4s2.fileutil import write_text
from d4s2.packs import REASONS
from d4s2.part_a import INDUSTRIES
from d4s2.shortcuts import BinderIndex


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def compute(repo_root: Path, label: str = "dev") -> dict[str, Any]:
    """Funnel for one pack label: ``dev`` (Part B's original selection), ``dev_cr06`` or ``confirm_cr06``."""
    private = repo_root / "private"
    suffix = label.upper()
    kept_rows = read_jsonl(private / ("PART_B_TARGETS_DEV.jsonl" if label == "dev" else f"KEPT_{suffix}.jsonl"))
    built = read_jsonl(private / f"PACK_GOLD_{suffix}.jsonl")
    unmapped = read_jsonl(private / f"PACK_UNMAPPED_{suffix}.jsonl")
    cells: dict[str, dict[str, Any]] = {}
    for industry in INDUSTRIES:
        for family in FAMILIES:
            cells[f"{industry}|{family}"] = {
                "kept": 0, "built": 0, "built_degenerate": 0, "counting_toward_bar": 0, "unmapped": 0,
                "unmapped_reasons": {reason: 0 for reason in REASONS},
                "formula_cells_shown": 0, "formula_operand_cells_shown": 0, "displayed_rounded": 0,
                "true_records": Counter(), "same_key_rows_gt1": 0,
                "scanned": 0, "shortcut_other": 0, "shortcut_other_document": 0, "shortcut_including_operand_records": 0,
                "shortcut_sources": Counter(),
            }
    for row in kept_rows:
        cells[f"{row['industry']}|{row['family']}"]["kept"] += 1
    for gold in built:
        c = cells[f"{gold['industry']}|{gold['family']}"]
        c["built"] += 1
        c["built_degenerate"] += gold["tag"] == "ARITHMETIC_DEGENERATE"
        c["counting_toward_bar"] += gold["tag"] != "ARITHMETIC_DEGENERATE"
        c["formula_cells_shown"] += gold["formula_cells_shown"]
        c["formula_operand_cells_shown"] += gold["formula_operand_cells_shown"]
        c["displayed_rounded"] += gold["displayed_rounded"]
        c["true_records"][len(gold["true_record_ids"])] += 1
        c["same_key_rows_gt1"] += bool(gold["same_key_rows"] and gold["same_key_rows"] > 1)
    for item in unmapped:
        c = cells[f"{item['industry']}|{item['family']}"]
        c["unmapped"] += 1
        c["unmapped_reasons"][item["reason"]] += 1
    for c in cells.values():
        assert c["kept"] == c["built"] + c["unmapped"], "funnel does not add up"

    # CR-02 shortcut scan over every kept cell (built or not), one binder index at a time
    by_binder: dict[tuple[str, int], list[tuple[dict[str, Any], dict[str, Any]]]] = defaultdict(list)
    for gold in built:
        by_binder[(gold["industry"], gold["seed"])].append((gold, gold))
    for item in unmapped:
        by_binder[(item["industry"], item["seed"])].append((item, item))
    unscannable = 0
    for (industry, seed), entries in sorted(by_binder.items()):
        index = BinderIndex(repo_root / "spike_out" / "dev" / f"{industry}_{seed}")
        for item, _ in entries:
            c = cells[f"{industry}|{item['family']}"]
            if item.get("key") is None or item.get("target") is None:
                unscannable += 1
                continue
            target = (item["target"]["document"], item["target"]["sheet"], item["target"]["row"])
            operand = {(r["document"], r["sheet"], r["row"]) for r in item.get("records", []) if r["role"] == "true"}
            found = index.hits(item["key"], item["gold_value"], target, operand)
            c["scanned"] += 1
            c["shortcut_other"] += bool(found["other"])
            sources = {(doc, sheet) for doc, sheet, _ in operand} | {target[:2]}
            c["shortcut_other_document"] += any(hit not in sources for hit in found["other"])
            c["shortcut_including_operand_records"] += bool(found["including_operand_records"])
            for source in {f"{doc} | {sheet}" for doc, sheet in found["other"]}:
                c["shortcut_sources"][source] += 1
        print(f"scanned {industry} {seed}", flush=True)
    out: dict[str, Any] = {"cells": {}, "unscannable_cells": unscannable}
    for key, c in cells.items():
        out["cells"][key] = {
            **{k: v for k, v in c.items() if k not in ("true_records", "shortcut_sources")},
            "true_records_per_pack": {str(k): v for k, v in sorted(c["true_records"].items())},
            "shortcut_sources": dict(c["shortcut_sources"].most_common()),
        }
    return out


def render_section(result: dict[str, Any], title: str, intro: str, kept_header: str) -> list[str]:
    lines = [f"## {title}", "", intro,
             "", "### Funnel", "",
             f"| Industry | Family | {kept_header} | Packs built | of which ARITHMETIC_DEGENERATE | Built and counting toward the bar | BUILDER_UNMAPPED | "
             "NO_OPERAND_RECORD | OPERAND_VALUE_MISMATCH | OPERAND_COUNT_MISMATCH | TARGET_ROW_UNREADABLE |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    totals = Counter()
    for key, c in result["cells"].items():
        industry, family = key.split("|")
        r = c["unmapped_reasons"]
        lines.append(f"| {industry} | {family} | {c['kept']} | {c['built']} | {c['built_degenerate']} | {c['counting_toward_bar']} | "
                     f"{c['unmapped']} | {r['NO_OPERAND_RECORD']} | {r['OPERAND_VALUE_MISMATCH']} | "
                     f"{r['OPERAND_COUNT_MISMATCH']} | {r['TARGET_ROW_UNREADABLE']} |")
        for name in ("kept", "built", "built_degenerate", "counting_toward_bar", "unmapped"):
            totals[name] += c[name]
    lines.append(f"| **all** | | {totals['kept']} | {totals['built']} | {totals['built_degenerate']} | "
                 f"{totals['counting_toward_bar']} | {totals['unmapped']} | | | | |")
    lines += ["", "### Shortcut rate (CR-02): another delivered record with the same key shows the gold value exactly", "",
              "Scanned: every worksheet of every `.xlsx` file in the delivered binder. A record is a worksheet row holding the key "
              "(invoice number or SKU) in a text cell and the gold value in a numeric cell (exact `Decimal` equality). "
              "\"Other\" excludes the target row and the declared operand records; \"incl. operand records\" excludes only the target row "
              "(so it also counts masked cells in operand records, for example Invoice Total in the revenue-detail row). "
              "\"Different document or sheet\" excludes sibling rows of the same operand document (for example other time rows of the same invoice). "
              "This is a finding about the redundancy of the delivered binder, not something the pack builder fixes.", "",
              "| Industry | Family | Kept cells scanned | Shortcut: other record | rate | of which in a different document or sheet | rate | Shortcut: incl. operand records | rate |",
              "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for key, c in result["cells"].items():
        industry, family = key.split("|")
        n = c["scanned"] or 1
        lines.append(f"| {industry} | {family} | {c['scanned']} | {c['shortcut_other']} | {100 * c['shortcut_other'] / n:.1f}% | "
                     f"{c['shortcut_other_document']} | {100 * c['shortcut_other_document'] / n:.1f}% | "
                     f"{c['shortcut_including_operand_records']} | {100 * c['shortcut_including_operand_records'] / n:.1f}% |")
    lines += ["", "Where the \"other record\" shortcuts are (document | sheet, number of kept cells with a hit there):", ""]
    for key, c in result["cells"].items():
        if c["shortcut_sources"]:
            industry, family = key.split("|")
            lines.append(f"- {industry} {family}: " + "; ".join(f"{src} ({n})" for src, n in c["shortcut_sources"].items()))
    lines += ["", f"Cells that could not be scanned (target row unreadable): {result['unscannable_cells']}.", "",
              "### Pack composition and caveats", "",
              "| Industry | Family | True records per pack (count of packs) | Packs with several same-key operand rows (COPY) | Formula cells shown | of which operand cells | Operands via rounded display |",
              "|---|---|---|---:|---:|---:|---:|"]
    for key, c in result["cells"].items():
        industry, family = key.split("|")
        composition = ", ".join(f"{k}: {v}" for k, v in c["true_records_per_pack"].items()) or "-"
        lines.append(f"| {industry} | {family} | {composition} | {c['same_key_rows_gt1']} | {c['formula_cells_shown']} | "
                     f"{c['formula_operand_cells_shown']} | {c['displayed_rounded']} |")
    lines.append("")
    return lines


def render_document(original: dict[str, Any], cr06: dict[str, Any]) -> str:
    head = ["# P-GEN-1 C1: pack funnels and shortcut rates (DEV, counts only)", "",
            "Two funnels are kept. **A** is the original selection (Part B's first six eligible cells per family per binder). "
            "**B** is the CR-06 selection (first six eligible cells whose invoice date, or for inventory SKUs the register period, lies inside "
            "the audited fiscal year stated in the register's period label). CR-06 is a value-blind scope rule; it was adopted on the DEV binders "
            "after funnel A had shown that the first six invoices by number are prior-year invoices with no displayed operand records. "
            "By the owner's decision, A is the PRIMARY analysis and alone determines the Phase C outcome label; B is a SECONDARY sensitivity analysis "
            "(what would move the label up), and any PASS/NARROW difference between A and B rests on CR-06. The confirmation of CR-06 on untouched "
            "binders is in `CONFIRM_POOL_CR06.md`. "
            "`BUILDER_UNMAPPED` cells are counted by reason and never dropped silently; `ARITHMETIC_DEGENERATE` packs (all non-gross components zero) "
            "are built but do not count toward the family bar.", ""]
    section_a = render_section(original, "A. Original selection (PRIMARY: alone determines the Phase C label)",
                               "Part B's kept cells, not widened, not replaced.", "Part B kept")
    section_b = render_section(cr06, "B. CR-06 selection (SECONDARY sensitivity analysis only)",
                               "Same builder, same rules; only the eligibility of a target changed (first six eligible inside the audited fiscal year).",
                               "CR-06 kept")
    return "\n".join(head + section_a + section_b)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    root = parser.parse_args().repo_root.resolve()
    original, cr06 = compute(root, "dev"), compute(root, "dev_cr06")
    spike = root / "build" / "spike"
    write_text(spike / "PACK_FUNNEL_DEV.json", json.dumps(original, indent=2, sort_keys=True) + "\n")
    write_text(spike / "PACK_FUNNEL_DEV_CR06.json", json.dumps(cr06, indent=2, sort_keys=True) + "\n")
    document = render_document(original, cr06)
    write_text(spike / "PACK_FUNNEL_DEV.md", document)
    print(document)


if __name__ == "__main__":
    main()
