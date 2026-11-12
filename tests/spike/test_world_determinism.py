"""World/file-map determinism beyond Part A's single ``sampled_world.json`` hash comparison."""

from __future__ import annotations

import json

import pytest
from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

from d4s2.gen_keep import run_synthetic_binder_keep
from d4s2.part_a import INDUSTRIES, sha256_file, sha256_tree
from d4s2.world_receipts import normalised_file_map_sha256


def test_normalised_file_map_hash_ignores_separators_indentation_and_key_order(tmp_path):
    windows = {"files": [{"path": "pbc_package\\revenue\\a.xlsx", "family": "revenue", "n": 1}]}
    posix = {"files": [{"n": 1, "family": "revenue", "path": "pbc_package/revenue/a.xlsx"}]}
    first, second, third = (tmp_path / name for name in ("a.json", "b.json", "c.json"))
    first.write_text(json.dumps(windows, indent=1), encoding="utf-8")
    second.write_text(json.dumps(posix), encoding="utf-8")
    third.write_text(json.dumps({"files": [{"path": "pbc_package/revenue/b.xlsx", "family": "revenue", "n": 1}]}), encoding="utf-8")
    assert sha256_file(first) != sha256_file(second)
    assert normalised_file_map_sha256(first) == normalised_file_map_sha256(second)
    assert normalised_file_map_sha256(first) != normalised_file_map_sha256(third)


@pytest.mark.parametrize("industry", INDUSTRIES)
def test_same_seed_gives_identical_retained_files_and_world_ignores_run_id(tmp_path, industry):
    seed = 7_100_003
    retained = {}
    for label, run_id in (("one", "pgen1-det-a"), ("two", "pgen1-det-a"), ("three", "pgen1-det-b")):
        run_synthetic_binder_keep(
            SyntheticBinderConfig(industry, seed, tmp_path / f"binder_{label}", run_id=run_id),
            tmp_path / f"private_{label}",
        )
        retained[label] = tmp_path / f"private_{label}" / f"{industry}_{seed}"

    world = {k: sha256_file(v / "sampled_world" / "sampled_world.json") for k, v in retained.items()}
    raw_map = {k: sha256_file(v / "sampled_world" / "pbc_file_map.json") for k, v in retained.items()}
    norm_map = {k: normalised_file_map_sha256(v / "sampled_world" / "pbc_file_map.json") for k, v in retained.items()}
    # same seed and run id, different output directories: every retained byte is identical
    assert sha256_tree(retained["one"]) == sha256_tree(retained["two"])
    assert raw_map["one"] == raw_map["two"]
    # a different run id (stock default is time-based) must not change the world or its link map
    assert world["one"] == world["two"] == world["three"]
    assert norm_map["one"] == norm_map["two"] == norm_map["three"]
