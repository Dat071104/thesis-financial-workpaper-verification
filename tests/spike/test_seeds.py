"""Seed ranges, retry arithmetic, the generator guard, and the seed-range checker script."""

from __future__ import annotations

import importlib.util
import inspect
import json
from pathlib import Path

import pytest

from d4s2 import seeds
from d4s2.gen_keep import run_synthetic_binder_keep
from d4s2.seeds import (
    FAB_MAX_ATTEMPTS,
    FORBIDDEN_RANGES,
    RANGES,
    SeedGuardError,
    classify_seed,
    range_collisions,
    require_allowed_seed,
    retry_seed,
    retry_seeds,
)

ROOT = Path(__file__).resolve().parents[2]


def _load_checker():
    spec = importlib.util.spec_from_file_location(
        "check_fab_seeds", ROOT / "build" / "spike" / "check_fab_seeds.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_registered_ranges_match_prompt_37_table():
    assert RANGES == {
        "dev": (7_100_000, 7_100_199),
        "held_out": (7_100_200, 7_100_299),
        "study2_test": (7_230_017, 7_230_216),
        "study3_train_val": (7_360_034, 7_369_999),
        "study3_test": (7_480_051, 7_480_250),
    }
    spans = sorted(RANGES.values())
    for (_, high), (low, _) in zip(spans, spans[1:]):
        assert high < low, "registered ranges overlap"


def test_no_retry_seed_of_any_range_enters_another_range():
    assert range_collisions() == []


def test_retry_rule_is_pinned_to_the_running_fab_code():
    from financial_audit_bench.synthetic_binders.priors.graph import construct

    assert construct.DEFAULT_MAX_ATTEMPTS == FAB_MAX_ATTEMPTS
    source = inspect.getsource(construct.construct_binder_world)
    assert "draw_seed = seed if attempts == 1 else seed + 100_000 * attempts" in source
    assert retry_seed(7_100_005, 1) == 7_100_005
    assert retry_seed(7_100_005, 2) == 7_300_005
    assert retry_seed(7_100_005, 5) == 7_600_005
    assert len(retry_seeds(7_100_005)) == FAB_MAX_ATTEMPTS


@pytest.mark.parametrize("seed", [7_100_000, 7_100_010, 7_100_199])
def test_dev_seeds_are_allowed(seed):
    assert require_allowed_seed(seed) == "dev"


@pytest.mark.parametrize("seed", [7_230_017, 7_230_216, 7_360_034, 7_369_999, 7_480_051, 7_480_250])
def test_forbidden_ranges_are_rejected_even_if_requested(seed):
    with pytest.raises(SeedGuardError):
        require_allowed_seed(seed)
    forbidden = classify_seed(seed)
    assert forbidden in FORBIDDEN_RANGES
    with pytest.raises(SeedGuardError):
        require_allowed_seed(seed, (forbidden,))


def test_held_out_needs_explicit_permission_and_unregistered_seeds_fail():
    with pytest.raises(SeedGuardError):
        require_allowed_seed(7_100_200)
    assert require_allowed_seed(7_100_250, ("held_out",)) == "held_out"
    with pytest.raises(SeedGuardError):
        require_allowed_seed(7_100_250, ("dev",))
    for bad in (0, 7_099_999, 7_100_300, 7_230_016, 7_999_999):
        with pytest.raises(SeedGuardError):
            require_allowed_seed(bad, ("dev", "held_out"))
    with pytest.raises(SeedGuardError):
        classify_seed(True)  # bool is not a seed


def test_generator_refuses_forbidden_seed_before_writing_anything(tmp_path):
    from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

    for seed in (7_230_017, 7_360_034, 7_480_051, 7_100_200):
        binder = tmp_path / f"binder_{seed}"
        with pytest.raises(SeedGuardError):
            run_synthetic_binder_keep(
                SyntheticBinderConfig("manufacturing", seed, binder, run_id="guard"),
                tmp_path / "private",
            )
        assert not binder.exists()
    assert not (tmp_path / "private").exists()
    assert seeds.SPIKE_RANGES == ("dev", "held_out")


def _write_manifest(path: Path, seed: int) -> None:
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps({"seed": seed, "run_id": "x", "artifacts": []}), encoding="utf-8")


def test_check_fab_seeds_script_flags_forbidden_and_held_out(tmp_path):
    checker = _load_checker()
    _write_manifest(tmp_path / "a" / "generation_manifest.json", 7_100_010)
    _write_manifest(tmp_path / "b" / "generation_manifest.json", 7_100_011)
    assert checker.main([str(tmp_path)]) == 0
    _write_manifest(tmp_path / "c" / "generation_manifest.json", 7_100_250)
    assert checker.main([str(tmp_path)]) == 1  # held-out not allowed by default
    assert checker.main([str(tmp_path), "--allow-held-out"]) == 0
    _write_manifest(tmp_path / "d" / "generation_manifest.json", 7_230_100)
    assert checker.main([str(tmp_path), "--allow-held-out"]) == 1
    result = checker.check([tmp_path], allow_held_out=True)
    assert [v["range"] for v in result["violations"]] == ["study2_test"]
    assert result["violations"][0]["forbidden"] is True
    assert checker.main([str(tmp_path / "nothing_here")]) == 2


def test_check_fab_seeds_reads_only_the_seed_field(tmp_path):
    checker = _load_checker()
    _write_manifest(tmp_path / "a" / "generation_manifest.json", 7_100_001)
    found = checker.find_manifest_seeds([tmp_path])
    assert [seed for _, seed in found] == [7_100_001]
    assert set(checker.check([tmp_path])) == {
        "manifests_found", "counts_by_range", "allowed", "violations",
        "registered_range_retry_collisions",
    }
