"""Run the pinned FAB generator while retaining its private working files.

The six stages and manifest write mirror financial_audit_bench.synthetic_binders.fsm
at fc8a5cc76f71c399a93b91ac7d0290ee188a356c.  Only the successful-run
cleanup is replaced with a move to a separate private directory.
"""

from __future__ import annotations

import shutil
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from financial_audit_bench.synthetic_binders import fsm
from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig
from financial_audit_bench.synthetic_binders.utils import write_json

from d4s2.seeds import require_allowed_seed


def run_synthetic_binder_keep(
    config: SyntheticBinderConfig,
    private_root: Path,
    allowed_seed_ranges: tuple[str, ...] = ("dev",),
) -> dict[str, Any]:
    """Generate one binder and move the hidden world out of its delivered folder.

    Existing output and private directories are refused so a retry cannot silently
    overwrite an earlier world or binder.  The caller must supply separate paths.
    The seed must lie in ``allowed_seed_ranges`` (default: the DEV range only) and none
    of its FAB retry seeds may fall in another registered range; checked before any
    file is written (added by the builder, see build/spike/DEVIATIONS.md).
    """
    require_allowed_seed(config.seed, allowed_seed_ranges)
    run_dir = Path(config.output_dir)
    private_root = Path(private_root)
    private_dir = private_root / f"{config.business_type}_{config.seed}"
    resolved_run = run_dir.resolve()
    resolved_private = private_dir.resolve()
    if resolved_run == resolved_private or resolved_run in resolved_private.parents or resolved_private in resolved_run.parents:
        raise ValueError("output and private directories must be separate")
    if run_dir.is_symlink() or private_root.is_symlink() or private_dir.is_symlink():
        raise ValueError("symlinked output or private directory is not allowed")
    if run_dir.exists() or private_dir.exists():
        raise FileExistsError("refusing to overwrite an existing binder or private world")

    if not config.run_id:
        config.run_id = f"synthetic-{datetime.now(UTC):%y%m%d%H%M%S}"
    state_path = run_dir / "state.json"
    stages = (
        ("START", fsm.start_state.run),
        ("GENERATE_ENGAGEMENT_PROFILE", fsm.generate_engagement_profile_state.run),
        ("GENERATE_FINANCIAL_WORLD", fsm.generate_financial_world_state.run),
        ("GENERATE_AUDIT_PLAN", fsm.generate_audit_plan_state.run),
        ("PROJECT_BINDER", fsm.projection_state.run),
        ("VALIDATE_PBCS", fsm.validate_pbcs_state.run),
    )
    for stage_name, stage in stages:
        try:
            stage(run_dir, config)
        except Exception as error:
            if stage_name == "START":
                raise
            message = f"{stage_name}: {type(error).__name__}: {error}"
            write_json(
                state_path,
                {
                    "run_id": config.run_id,
                    "config": config.to_json(),
                    "current_state": stage_name,
                    "status": "error",
                    "error": message,
                },
            )
            raise

    result = {
        "run_id": config.run_id,
        "config": config.to_json(),
        "current_state": "DONE",
        "status": "package_ready",
        "error": None,
    }
    fsm._write_generation_manifest(run_dir, config)

    sources = (
        (run_dir / "sampled_world", private_dir / "sampled_world"),
        (run_dir / "validation", private_dir / "validation"),
        (
            run_dir / "planning" / "Financial Audit Planning Inputs.json",
            private_dir / "planning" / "Financial Audit Planning Inputs.json",
        ),
    )
    missing = [str(source) for source, _ in sources if not source.exists()]
    if missing:
        raise FileNotFoundError(f"expected private generator outputs missing: {missing}")
    private_dir.mkdir(parents=True, exist_ok=False)
    for source, destination in sources:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(source), str(destination))
    return result
