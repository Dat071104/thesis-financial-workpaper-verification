"""Part A: real-generator equivalence and seed repeatability checks."""

from __future__ import annotations

import json

import pytest
from financial_audit_bench.synthetic_binders.fsm import run_synthetic_binder
from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

from d4s2.gen_keep import run_synthetic_binder_keep
from d4s2.part_a import compare_delivered_binders, sha256_file


@pytest.mark.parametrize("industry", ["manufacturing", "staffing_services"])
@pytest.mark.parametrize("seed", [7_100_000, 7_100_001, 7_100_002])
def test_wrapper_matches_stock_and_world_is_repeatable(tmp_path, industry, seed):
    run_id = f"pgen1-check-{industry}-{seed}"
    stock = tmp_path / "stock"
    kept = tmp_path / "kept"
    private = tmp_path / "private"
    result_stock = run_synthetic_binder(
        SyntheticBinderConfig(industry, seed, stock, run_id=run_id)
    )
    result_kept = run_synthetic_binder_keep(
        SyntheticBinderConfig(industry, seed, kept, run_id=run_id), private
    )
    assert result_stock["status"] == result_kept["status"] == "package_ready"
    compare_delivered_binders(stock, kept)
    world = private / f"{industry}_{seed}" / "sampled_world" / "sampled_world.json"
    assert world.is_file()
    assert not (kept / "sampled_world").exists()
    assert not (kept / "validation").exists()
    assert not (kept / "planning" / "Financial Audit Planning Inputs.json").exists()
    assert json.loads(world.read_text())

    if seed == 7_100_000:
        second = tmp_path / "second"
        private_second = tmp_path / "private_second"
        run_synthetic_binder_keep(
            SyntheticBinderConfig(industry, seed, second, run_id=run_id),
            private_second,
        )
        second_world = (
            private_second / f"{industry}_{seed}" / "sampled_world" / "sampled_world.json"
        )
        assert sha256_file(world) == sha256_file(second_world)


def test_refuses_to_overwrite_existing_private_world(tmp_path):
    private = tmp_path / "private"
    (private / "manufacturing_7100000").mkdir(parents=True)
    with pytest.raises(FileExistsError):
        run_synthetic_binder_keep(
            SyntheticBinderConfig(
                "manufacturing", 7_100_000, tmp_path / "binder", run_id="no-run"
            ),
            private,
        )
    assert not (tmp_path / "binder").exists()
