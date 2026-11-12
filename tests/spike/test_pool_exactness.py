"""Full-pool exactness (builder addition): templates must hold on EVERY eligible cell, not only the kept six."""

from __future__ import annotations

import csv
import re
from pathlib import Path

from d4s2.exact_answers import FAMILIES, build_binder
from d4s2.pool_exactness import BEGIN, END, pool_for_binder, run_pool

ROOT = Path(__file__).resolve().parents[2]


def _manifest():
    with (ROOT / "build" / "spike" / "WORLD_MANIFEST_DEV.csv").open("r", encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def _part_b_table():
    """Eligible and kept counts from Part B's own table in COVERAGE.md (text before the builder block)."""
    text = (ROOT / "build" / "spike" / "COVERAGE.md").read_text(encoding="utf-8").split(BEGIN)[0]
    table = {}
    for line in text.splitlines():
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) == 5 and parts[1] in FAMILIES:
            table[(parts[0], parts[1])] = (int(parts[2]), int(parts[3]), int(parts[4]))
    assert len(table) == 6
    return table


def test_every_eligible_cell_is_exact_on_all_three_sources_and_counts_match_part_b():
    result = run_pool(ROOT)
    table = _part_b_table()
    for key, stats in result["stats"].items():
        industry, family = key.split("|")
        eligible, kept, mismatches = table[(industry, family)]
        assert stats["eligible"] == eligible
        assert stats["kept"] == kept
        assert mismatches == 0
        # formula, generator cell_map and delivered workbook value all equal the world value, cell by cell
        assert stats["formula_ne_world"] == 0
        assert stats["cellmap_ne_world"] == 0
        assert stats["displayed_ne_world"] == 0
        assert stats["displayed_missing"] == 0
        assert stats["any_check_failed"] == 0
        assert 1 <= stats["operands_per_eligible_cell"]["min"] and stats["operands_per_eligible_cell"]["max"] <= 6
    assert result["mismatch_examples"] == []


def test_pool_first_six_selection_equals_part_b_selection_on_two_binders():
    by_industry = {}
    for row in _manifest():
        by_industry.setdefault(row["industry"], row)
    for industry, row in by_industry.items():
        seed = int(row["seed"])
        pool = pool_for_binder(ROOT, industry, seed, row["world_sha256"], row["pbc_file_map_sha256"])
        selected = {(c["family"], c["cell"]) for c in pool["cells"] if c["selected"]}
        candidates, _, _ = build_binder(ROOT, industry, seed, row["world_sha256"], row["pbc_file_map_sha256"])
        assert selected == {(c["family"], c["target_cell"]) for c in candidates}


def test_coverage_md_keeps_part_b_text_and_marks_builder_block():
    text = (ROOT / "build" / "spike" / "COVERAGE.md").read_text(encoding="utf-8")
    assert text.count(BEGIN) == 1 and text.count(END) == 1
    assert re.search(r"Everything below was added by the builder", text)
    assert text.index("## Fixed selection rule") < text.index(BEGIN)
