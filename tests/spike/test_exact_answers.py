"""Part B integration check over every retained DEV binder."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from d4s2.exact_answers import FAMILIES, build_binder


def test_all_20_dev_binders_have_exact_mapped_targets():
    root = Path(__file__).resolve().parents[2]
    with (root / "build" / "spike" / "WORLD_MANIFEST_DEV.csv").open(
        "r", encoding="utf-8", newline=""
    ) as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 20
    family_counts: Counter[str] = Counter()
    industries: Counter[str] = Counter()
    seen = set()
    for row in rows:
        industry, seed = row["industry"], int(row["seed"])
        assert 7_100_000 <= seed <= 7_100_199
        candidates, _, _ = build_binder(
            root, industry, seed, row["world_sha256"], row["pbc_file_map_sha256"]
        )
        industries[industry] += 1
        for candidate in candidates:
            assert 1 <= len(candidate["operands"]) <= 6
            key = (
                industry, seed, candidate["target_path"],
                candidate["target_sheet"], candidate["target_cell"],
            )
            assert key not in seen
            seen.add(key)
            family_counts[candidate["family"]] += 1
    assert industries == {"manufacturing": 10, "staffing_services": 10}
    assert all(family_counts[family] >= 30 for family in FAMILIES)
