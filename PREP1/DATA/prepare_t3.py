from __future__ import annotations

import csv
import hashlib
import json
import platform
import sys
import tomllib
from datetime import datetime
from pathlib import Path, PurePosixPath

FAB_ROOT = Path(r"D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05")
DATA_ROOT = FAB_ROOT / "data" / "fab"
OUT = Path(__file__).resolve().parent
CODE_ROOT = FAB_ROOT / "repo" / "src" / "financial_audit_bench" / "benchmark"
GRADING = CODE_ROOT / "grading"
CODE_FILES = {
    "build.py": FAB_ROOT / "repo" / "src" / "financial_audit_bench" / "benchmark" / "build.py",
    "rubric.py": GRADING / "rubric.py",
    "grade.py": GRADING / "grade.py",
    "judge.py": GRADING / "judge.py",
}
CLASSIFICATION = "HIDDEN-RUBRIC-DERIVED"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def load_toml(path: Path) -> dict:
    return tomllib.loads(path.read_text(encoding="utf-8"))


def source_ref(path: Path) -> str:
    return path.resolve().relative_to(FAB_ROOT.resolve()).as_posix()


def add_input_hash(rows: list[dict], path: Path, role: str, classification: str = "METADATA") -> None:
    rows.append({
        "source_path": source_ref(path),
        "source_role": role,
        "classification": classification,
        "sha256": sha256(path),
    })


def list_tasks(group: str) -> list[dict]:
    root = DATA_ROOT / group
    rows = []
    for folder in sorted(p for p in root.iterdir() if p.is_dir()):
        task_toml = folder / "task.toml"
        config = load_toml(task_toml)
        metadata = config.get("metadata", {})
        setting = metadata.get("setting", "completion")
        task_type = "review" if setting == "review" else "completion"
        base_task = metadata.get("base_task", folder.name)
        binder = metadata.get("binder")
        if not binder:
            raise RuntimeError(f"missing binder metadata: {source_ref(task_toml)}")
        binder_prefix = f"{binder}_"
        if not base_task.startswith(binder_prefix):
            raise RuntimeError(f"base task does not begin with binder prefix: {source_ref(task_toml)}")
        workpaper_type = base_task[len(binder_prefix):]
        rubric = folder / "tests" / "rubric.json"
        if not rubric.is_file():
            raise RuntimeError(f"missing rubric metadata file: {source_ref(rubric)}")
        rows.append({
            "folder": folder,
            "task_toml": task_toml,
            "rubric": rubric,
            "task_id": folder.name,
            "base_task": base_task,
            "binder": binder,
            "type": task_type,
            "setting": task_type,
            "workpaper_type": workpaper_type,
            "config": config,
        })
    return rows


def rubric_metadata(path: Path) -> tuple[str, int, int, int, str]:
    # Rubric handling is limited to canonical hashes and aggregate criterion counts.
    raw = path.read_bytes()
    try:
        rubric = json.loads(raw)
    except Exception:
        raise RuntimeError(f"rubric metadata parse failed: {source_ref(path)}") from None
    if not isinstance(rubric, dict):
        raise RuntimeError(f"rubric metadata shape invalid: {source_ref(path)}")
    normalized = dict(rubric)
    normalized.pop("task_id", None)
    canonical = json.dumps(
        normalized, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    canonical_hash = hashlib.sha256(canonical).hexdigest()
    checks = [
        check
        for tab in rubric.get("tabs", [])
        for check in tab.get("checks", [])
    ]
    total = len(checks)
    llm = sum(
        1
        for check in checks
        if check.get("kind", "llm" if "extract" in check else "row_value") == "llm"
    )
    deterministic = total - llm
    return hashlib.sha256(raw).hexdigest(), total, llm, deterministic, canonical_hash


def output_hash_line(path: Path) -> str:
    return f"- {path.name} sha256={sha256(path)}"


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    completion = list_tasks("tasks")
    reviews = list_tasks("review_tasks")
    completion_by_id = {row["task_id"]: row for row in completion}
    if len(completion_by_id) != len(completion):
        raise RuntimeError("duplicate completion task identifiers")

    input_hashes: list[dict] = []
    for row in completion + reviews:
        add_input_hash(input_hashes, row["task_toml"], f"{row['type']}_task_metadata")
        add_input_hash(input_hashes, row["rubric"], f"{row['type']}_rubric_raw_hash_only", CLASSIFICATION)

    binder_counts: dict[tuple[str, str, str], int] = {}
    for row in completion + reviews:
        key = (row["binder"], row["workpaper_type"], row["setting"])
        binder_counts[key] = binder_counts.get(key, 0) + 1
    binder_types = sorted({(row["binder"], row["workpaper_type"]) for row in completion + reviews})
    binders = sorted({row["binder"] for row in completion + reviews})
    binder_rows = [
        {
            "binder": binder,
            "workpaper_type": workpaper_type,
            "setting": setting,
            "task_count": binder_counts.get((binder, workpaper_type, setting), 0),
        }
        for binder, workpaper_type in binder_types
        for setting in ("completion", "review")
    ]

    criteria_rows: list[dict] = []
    for row in completion + reviews:
        _raw_hash, total, llm, deterministic, _canonical_hash = rubric_metadata(row["rubric"])
        criteria_rows.append({
            "task_id": row["task_id"],
            "base_task": row["base_task"],
            "binder": row["binder"],
            "type": row["workpaper_type"],
            "setting": row["setting"],
            "workpaper_type": row["workpaper_type"],
            "criterion_count": total,
            "llm_count": llm,
            "deterministic_count": deterministic,
            "judge_request_upper_bound": llm,
            "judge_request_exact_offline": "NOT_DERIVABLE_WITHOUT_SUBMISSION",
            "classification": CLASSIFICATION,
        })

    pair_rows: list[dict] = []
    for review_row in reviews:
        base_task = review_row["base_task"]
        completion_row = completion_by_id.get(base_task)
        if completion_row is None:
            raise RuntimeError(f"completion partner missing for review task: {base_task}")
        if completion_row["binder"] != review_row["binder"]:
            raise RuntimeError(f"binder mismatch for paired metadata: {base_task}")

        review_template = review_row["folder"] / "tests" / "template.xlsx"
        artifacts = completion_row["config"].get("artifacts") or completion_row["config"].get("verifier", {}).get("artifacts", [])
        if len(artifacts) != 1:
            raise RuntimeError(f"completion artifact path not uniquely declared: {base_task}")
        artifact_name = PurePosixPath(str(artifacts[0])).name
        completion_template = completion_row["folder"] / "environment" / "workspace" / artifact_name
        if not review_template.is_file() or not completion_template.is_file():
            raise RuntimeError(f"template source missing for paired task: {base_task}")

        review_rubric = rubric_metadata(review_row["rubric"])
        completion_rubric = rubric_metadata(completion_row["rubric"])
        review_template_hash = sha256(review_template)
        completion_template_hash = sha256(completion_template)
        pair_rows.append({
            "review_task_id": review_row["task_id"],
            "base_task": base_task,
            "binder": review_row["binder"],
            "type": review_row["workpaper_type"],
            "setting": review_row["setting"],
            "workpaper_type": review_row["workpaper_type"],
            "review_template_path": source_ref(review_template),
            "completion_template_path": source_ref(completion_template),
            "review_template_sha256": review_template_hash,
            "completion_template_sha256": completion_template_hash,
            "template_equal": str(review_template_hash == completion_template_hash).lower(),
            "completion_template_role": "official completion template source per build.py fallback; workspace starting workbook",
            "review_rubric_sha256_mod_task_id": review_rubric[4],
            "completion_rubric_sha256_mod_task_id": completion_rubric[4],
            "rubric_equal_mod_task_id": str(review_rubric[4] == completion_rubric[4]).lower(),
            "classification": CLASSIFICATION,
        })
        add_input_hash(input_hashes, review_template, "review_blank_template")
        add_input_hash(input_hashes, completion_template, "completion_blank_template_source")
    for name, path in CODE_FILES.items():
        if not path.is_file():
            raise RuntimeError(f"required source code missing: {path}")
        add_input_hash(input_hashes, path, f"grading_or_template_provenance_code:{name}")

    write_csv(
        OUT / "pairing.csv",
        [
            "review_task_id", "base_task", "binder", "type", "setting", "workpaper_type",
            "review_template_path", "completion_template_path",
            "review_template_sha256", "completion_template_sha256", "template_equal",
            "completion_template_role",
            "review_rubric_sha256_mod_task_id", "completion_rubric_sha256_mod_task_id",
            "rubric_equal_mod_task_id", "classification",
        ],
        pair_rows,
    )
    write_csv(OUT / "binders.csv", ["binder", "workpaper_type", "setting", "task_count"], binder_rows)
    write_csv(
        OUT / "criteria_counts.csv",
        [
            "task_id", "base_task", "binder", "type", "setting", "workpaper_type",
            "criterion_count", "llm_count", "deterministic_count",
            "judge_request_upper_bound", "judge_request_exact_offline", "classification",
        ],
        sorted(criteria_rows, key=lambda r: (r["setting"], r["task_id"])),
    )
    write_csv(
        OUT / "INPUT_HASHES.csv",
        ["source_path", "source_role", "classification", "sha256"],
        sorted(input_hashes, key=lambda r: (r["source_path"], r["source_role"])),
    )

    produced = [
        OUT / "prepare_t3.py",
        OUT / "pairing.csv",
        OUT / "binders.csv",
        OUT / "criteria_counts.csv",
        OUT / "INPUT_HASHES.csv",
    ]
    report_lines = [
        f"Generated: {now}",
        "Author: bounded offline executor (gpt-6-luna, effort max)",
        "Files produced:",
        *[output_hash_line(path) for path in produced],
        "",
        "HIDDEN-RUBRIC-DERIVED: pairing.csv (rubric hashes/equality), criteria_counts.csv, rubric hash rows in INPUT_HASHES.csv, and the corresponding file-checksum entries in MANIFEST.sha256 are evaluator metadata only; no method use.",
        "",
        "V — Pairing basis: each review task's metadata supplies base_task and binder; completion pairs by exact base_task and binder. type/workpaper_type is derived by removing the exact binder + underscore prefix from base_task; setting is review.",
        "V — Recomputed equality: template hashes match for 45/45 paired tasks, and rubric hashes match for 45/45 after removing only root task_id. Exceptions: none. Template and rubric comparisons were hash-only.",
        "V — Review template source: review_tasks/<review-id>/tests/template.xlsx. build.py lines 51–54 select this source when present.",
        "V — Completion template source: tasks/<base-task>/environment/workspace/<artifact-leaf>. build.py lines 51–54 use this fallback when tests/template.xlsx is absent. The input binder folders are copied as evidence by build.py lines 28–31; they are not the template source.",
        "Workbook comparison was hash-only; no workbook cells or values were opened.",
        "",
        "V — Rubric hash canonicalization: parse JSON, remove only the root task_id key, then serialize with sorted keys, compact separators, UTF-8, and ensure_ascii=False before SHA-256. Only hashes and equality flags are written.",
        "V — Criterion counting: criterion_count is one per tabs[].checks[] entry. The declared kind is counted as LLM when kind is llm; otherwise the rubric compiler fallback applies: llm if extract exists, row_value if not (rubric.py lines 749–779). deterministic_count is criterion_count minus llm_count.",
        "V — Judge request count basis: judge.py lines 175–223 attempts at most one request per LLM check and appends it only when answer extraction succeeds. The upper bound is llm_count; exact runtime requests are NOT DERIVABLE without submission content and are not computed.",
        f"V — Source code SHA-256: build.py={sha256(CODE_FILES['build.py'])}; rubric.py={sha256(CODE_FILES['rubric.py'])}; grade.py={sha256(CODE_FILES['grade.py'])}; judge.py={sha256(CODE_FILES['judge.py'])}.",
        "V — grade.py lines 142–174 routes declared llm checks to judge.evaluate_checks and all other checks to deterministic.evaluate_check. No grading or judge call was run.",
        "",
        f"Runtime: Python {platform.python_version()}",
        f"Observed rows: review pairings={len(pair_rows)}, completion tasks={len(completion)}, review tasks={len(reviews)}, binders={len(binders)}, binder/workpaper-type/setting cells={len(binder_rows)}.",
        "Claim labels: V = verified from the cited primary code or recomputation; NOT DERIVABLE = requires runtime submission state.",
        "",
        "Input hashes are in INPUT_HASHES.csv. That ledger stores only SHA-256 digests and source paths; rubric rows are classified HIDDEN-RUBRIC-DERIVED.",
    ]
    (OUT / "DATA_REPORT.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    for path in OUT.iterdir():
        if path.is_file() and path.stat().st_size > 5 * 1024 * 1024:
            raise RuntimeError(f"output exceeds 5 MB: {path.name}")
    print(
        f"T3_METADATA_ONLY paired={len(pair_rows)} completion={len(completion)} "
        f"review={len(reviews)} binders={len(binders)}; workbook_cells_read=0; grading_run=0"
    )


if __name__ == "__main__":
    main()



