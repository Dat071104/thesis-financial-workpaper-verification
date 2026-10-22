from __future__ import annotations

import hashlib
import json
import platform
import runpy
import tomllib
from datetime import datetime
from pathlib import Path

FAB_DATA = Path(r"D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab")
OUT = Path(__file__).resolve().parent
STATUS = "DRAFT — requires Claude + Sol signatures"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_rows(group: str, task_type: str) -> list[dict]:
    rows = []
    for folder in sorted(p for p in (FAB_DATA / group).iterdir() if p.is_dir()):
        config = tomllib.loads((folder / "task.toml").read_text(encoding="utf-8"))
        metadata = config.get("metadata", {})
        rows.append({
            "binder": metadata.get("binder"),
            "type": task_type,
            "task_id": folder.name,
            "base_task": metadata.get("base_task", folder.name),
        })
    return rows


def main() -> None:
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    rows = read_rows("tasks", "completion") + read_rows("review_tasks", "review")
    all_binders = {row["binder"] for row in rows}
    expected_binders = {
        "manufacturing_v1_01", "manufacturing_v1_02", "manufacturing_v1_03",
        "staffing_v1_01", "staffing_v1_02", "staffing_v1_03",
    }
    if all_binders != expected_binders:
        raise RuntimeError("observed binder inventory does not match the requested six binders")
    if len(rows) != 90:
        raise RuntimeError("observed task inventory is not 90 task records")
    completion_binders = {row["task_id"]: row["binder"] for row in rows if row["type"] == "completion"}
    review_pairs = {row["base_task"]: row["binder"] for row in rows if row["type"] == "review"}
    if set(completion_binders) != set(review_pairs):
        raise RuntimeError("review base_task inventory does not pair one-to-one with completion tasks")
    if any(completion_binders[base_task] != binder for base_task, binder in review_pairs.items()):
        raise RuntimeError("review and completion binder metadata disagree")

    draw_path = OUT / "SPLIT_DRAW.py"
    draw = runpy.run_path(str(draw_path))
    dev, pilot, final = draw["dev"], draw["pilot"], draw["final"]
    assignments = {
        "development": [dev],
        "pilot": list(pilot),
        "final": list(final),
    }
    taskids = {}
    counts = {}
    for phase, binders in assignments.items():
        taskids[phase] = {}
        counts[phase] = {}
        for binder in binders:
            selected = [row for row in rows if row["binder"] == binder]
            completion_ids = sorted(row["task_id"] for row in selected if row["type"] == "completion")
            review_ids = sorted(row["task_id"] for row in selected if row["type"] == "review")
            taskids[phase][binder] = {
                "completion": completion_ids,
                "review": review_ids,
            }
            counts[phase][binder] = {
                "completion_setting_tasks": len(completion_ids),
                "review_setting_tasks": len(review_ids),
                "task_records_across_settings": len(completion_ids) + len(review_ids),
            }
        counts[phase]["phase_total"] = {
            "binders": len(binders),
            "completion_setting_tasks": sum(counts[phase][b]["completion_setting_tasks"] for b in binders),
            "review_setting_tasks": sum(counts[phase][b]["review_setting_tasks"] for b in binders),
            "task_records_across_settings": sum(counts[phase][b]["task_records_across_settings"] for b in binders),
            "review_pairs": sum(counts[phase][b]["review_setting_tasks"] for b in binders),
        }

    manifest = {
        "generated_at": now,
        "python_version": platform.python_version(),
        "seed": 20261007,
        "split_draw_code_sha256": sha256(draw_path),
        "manifest_builder_sha256": sha256(Path(__file__).resolve()),
        "binders": assignments,
        "taskids": taskids,
        "counts": counts,
        "population_counts": {
            "completion_setting_task_records": sum(row["type"] == "completion" for row in rows),
            "review_setting_task_records": sum(row["type"] == "review" for row in rows),
            "review_pairs": len(review_pairs),
            "phase_count_basis": "task records per setting; review_pairs are review-setting task IDs paired by base_task",
        },
        "status": STATUS,
        "scope": "offline draft assignment from binder and task metadata; no outcomes computed or displayed",
    }
    target = OUT / "SPLIT_MANIFEST_DRAFT.json"
    target.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if target.stat().st_size > 5 * 1024 * 1024:
        raise RuntimeError("split manifest exceeds 5 MB")
    print(
        f"T4_DRAFT_METADATA_ONLY python={platform.python_version()} "
        f"binders={len(all_binders)} task_records={len(rows)} review_pairs={manifest['population_counts']['review_pairs']}"
    )


if __name__ == "__main__":
    main()

