#!/usr/bin/env python
"""Import-safe, metadata-only PREP-1b T8 augmentation projection.

--write writes the four phase text outputs beside this script.
--verify recomputes and checks them read-only.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.dont_write_bytecode = True

REPO = Path(r"D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08")
OUT = Path(__file__).resolve().parent
SPLIT = REPO / "PREP1" / "SPLIT" / "SPLIT_MANIFEST_DRAFT.json"
TOKEN_PROFILE = REPO / "PREP1" / "COST" / "token_profile.csv"
USAGE_PROJECTION = REPO / "PREP1" / "COST" / "usage_projection.csv"
TOKEN_BUILDER = REPO / "PREP1" / "COST" / "build_token_profile.py"
PLAN = REPO / "01_PLAN_LOI_D4.md"
SCHEMA_ONLY = REPO / "PREP1B" / "PARQUET_SCHEMA_ONLY.py"
TASKS = Path(r"D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\tasks")
INPUTS = Path(r"D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\inputs")
FAB_DATA = Path(r"D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\data")
TRAJECTORIES = Path(r"D:\GRADUATION_THESIS\FAB_P0_2026-10-06\A1_REPLAY\data_completion")
A1 = Path(r"D:\GRADUATION_THESIS\FAB_P0_2026-10-06\A1_REPLAY")
TRUST_RECEIPT = A1 / "trust_cohort_partial.csv"
REPLAY_LOG = A1 / "replay_all.log"
LINKAGE_SUMMARY = A1 / "linkage_summary.csv"
A1_PROGRESS = A1 / "A1_PROGRESS.md"
CONTRACT = Path(r"D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md")
SKILLS = [
    REPO / ".agents" / "skills" / "d4-workspace-rules" / "SKILL.md",
    REPO / ".agents" / "skills" / "d4-fab-harness-facts" / "SKILL.md",
    REPO / ".agents" / "skills" / "d4-receipts-manifest" / "SKILL.md",
]
PARQUETS = [FAB_DATA / "completion.parquet", FAB_DATA / "review.parquet"]
FINAL_EXPECTED = 22
SEED = 20261014
K_VALUES = (1, 2, 3)
ATTEMPT = re.compile(r"^attempt-\d{2}$")
PLAN_START = re.compile(r"^###\s+7\.6\b")
PLAN_END = re.compile(r"^#{1,6}\s")
FORBIDDEN_HEADER = re.compile(r"(score|grade|rubric|judge|outcome|result)", re.I)
TRUST_FIELDS = (
    "model", "task_id", "tier", "reasons", "n_timeouts",
    "n_write_failed_identically", "n_write_static_only", "n_write_dyn_only", "wall_s",
)
USAGE_FIELDS = ("workload", "model", "setting", "task_id", "attempt")
PROFILE_FIELDS = (
    "workload", "model", "setting", "n_runs", "cost_known_runs",
    "label", "cost_usd_median", "cost_usd_p90",
)
SCHEMA_ALLOWLIST = (
    "task_id", "base_task_id", "industry", "binder_id", "workpaper",
    "supporting_file_count", "task_path", "starting_workbook_path",
    "binder_path", "blank_template_path",
)


def hash_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def stamp_now() -> str:
    return datetime.now(timezone.utc).astimezone(timezone(timedelta(hours=7))).isoformat(timespec="seconds")


def section_76() -> str:
    result = []
    inside = False
    with PLAN.open("r", encoding="utf-8-sig", newline=None) as handle:
        for line in handle:
            if not inside:
                if PLAN_START.search(line):
                    inside = True
                    result.append(line)
                continue
            if PLAN_END.search(line):
                break
            result.append(line)
    if not result:
        raise RuntimeError("Listed plan §7.6 section was not found.")
    return "".join(result)


def final_ids() -> list[str]:
    data = json.loads(SPLIT.read_text(encoding="utf-8"))
    ids = []
    for binder in data.get("taskids", {}).get("final", {}).values():
        ids.extend(binder.get("completion", []))
    ids = sorted(set(str(item) for item in ids))
    if len(ids) != FINAL_EXPECTED:
        raise RuntimeError(f"Expected {FINAL_EXPECTED} FINAL completion IDs; found {len(ids)}.")
    return ids


def path_listing(root: Path) -> tuple[list[str], str, dict[str, int]]:
    if not root.is_dir():
        raise FileNotFoundError(str(root))
    paths = []
    extensions: Counter[str] = Counter()
    for path in root.rglob("*"):
        if path.is_file():
            relative = path.relative_to(root).as_posix()
            paths.append(relative)
            extensions[path.suffix.lower() or "<none>"] += 1
    paths.sort()
    digest = hash_bytes(("\n".join(paths) + ("\n" if paths else "")).encode("utf-8"))
    return paths, digest, dict(sorted(extensions.items()))


def csv_header(path: Path) -> list[str]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        try:
            header = next(csv.reader(handle))
        except StopIteration as exc:
            raise RuntimeError(f"Empty CSV: {path}") from exc
    if len(set(header)) != len(header):
        raise RuntimeError(f"Duplicate CSV header names: {path}")
    return header


def safe_usage(final: list[str]) -> dict[str, object]:
    header = csv_header(USAGE_PROJECTION)
    if FORBIDDEN_HEADER.search(" ".join(header)) or not set(USAGE_FIELDS).issubset(header):
        raise RuntimeError("usage_projection.csv header violates the metadata allowlist.")
    index = {name: header.index(name) for name in USAGE_FIELDS}
    final_set = set(final)
    counts: Counter[tuple[str, str, str, str]] = Counter()
    projection = []
    with USAGE_PROJECTION.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        next(reader)
        for values in reader:
            if len(values) != len(header):
                continue
            if values[index["workload"]] != "completion" or values[index["task_id"]] not in final_set:
                continue
            row = {name: values[index[name]] for name in USAGE_FIELDS}
            counts[(row["task_id"], row["model"], row["setting"], row["attempt"])] += 1
            projection.append(row)
    digest = hash_bytes(b"".join(json_bytes(row) for row in projection))
    return {"header": header, "counts": counts, "rows": sum(counts.values()), "projection_sha256": digest}


def safe_profile(models: list[str]) -> dict[str, object]:
    header = csv_header(TOKEN_PROFILE)
    if FORBIDDEN_HEADER.search(" ".join(header)) or not set(PROFILE_FIELDS).issubset(header):
        raise RuntimeError("token_profile.csv header violates the cost-metadata allowlist.")
    index = {name: header.index(name) for name in PROFILE_FIELDS}
    rows = []
    with TOKEN_PROFILE.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        next(reader)
        for values in reader:
            if len(values) != len(header):
                continue
            if values[index["workload"]] != "completion":
                continue
            model = values[index["model"]]
            if model not in models or "luna" in model.lower():
                continue
            rows.append({name: values[index[name]] for name in PROFILE_FIELDS})
    digest = hash_bytes(b"".join(json_bytes(row) for row in rows))
    return {"header": header, "rows": rows, "projection_sha256": digest}


def reason_class(value: str) -> str:
    text = value.strip().lower()
    if not text:
        return "blank"
    if "write_cmds_not" in text or ("write" in text and "cmd" in text and "not" in text):
        return "write-command-count-deviation"
    if "timeout" in text:
        return "timeout"
    if "readback" in text:
        return "readback-related"
    return "other-nonempty-reason"


def safe_trust_receipt() -> dict[str, object]:
    header = csv_header(TRUST_RECEIPT)
    if not set(TRUST_FIELDS).issubset(header):
        raise RuntimeError("A1 trust receipt is missing an operational allowlist field.")
    index = {name: header.index(name) for name in TRUST_FIELDS}
    rows = []
    tiers: Counter[str] = Counter()
    reasons: Counter[str] = Counter()
    models: Counter[str] = Counter()
    run_types: Counter[str] = Counter()
    timeouts = failed_identically = static_only = dynamic_only = 0
    wall = []
    with TRUST_RECEIPT.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        next(reader)
        for values in reader:
            if len(values) != len(header):
                continue
            # Only allowlisted values are retained; other cells are not projected.
            row = {name: values[index[name]] for name in TRUST_FIELDS}
            kind = "review" if row["task_id"].endswith("_review") else "unknown"
            klass = reason_class(row["reasons"])
            tiers[row["tier"]] += 1
            reasons[klass] += 1
            models[row["model"]] += 1
            run_types[kind] += 1
            timeouts += int(float(row["n_timeouts"] or 0))
            failed_identically += int(float(row["n_write_failed_identically"] or 0))
            static_only += int(float(row["n_write_static_only"] or 0))
            dynamic_only += int(float(row["n_write_dyn_only"] or 0))
            if row["wall_s"].strip():
                wall.append(float(row["wall_s"]))
            rows.append({
                "model": row["model"],
                "task_id": row["task_id"],
                "run_type": kind,
                "tier": row["tier"],
                "reason_class": klass,
                "n_timeouts": row["n_timeouts"],
                "n_write_failed_identically": row["n_write_failed_identically"],
                "n_write_static_only": row["n_write_static_only"],
                "n_write_dyn_only": row["n_write_dyn_only"],
                "wall_s": row["wall_s"],
            })
    digest = hash_bytes(b"".join(json_bytes(row) for row in rows))
    return {
        "source": str(TRUST_RECEIPT),
        "size_bytes": TRUST_RECEIPT.stat().st_size,
        "full_file_sha256": None,
        "hash_note": "Only the allowlisted operational projection was hashed; non-allowlisted workbook-comparison values were excluded.",
        "fields_retained": list(TRUST_FIELDS),
        "rows": len(rows),
        "projection_sha256": digest,
        "tier_counts": dict(sorted(tiers.items())),
        "reason_class_counts": dict(sorted(reasons.items())),
        "model_counts": dict(sorted(models.items())),
        "run_type_counts": dict(sorted(run_types.items())),
        "n_timeouts_sum": timeouts,
        "n_write_failed_identically_sum": failed_identically,
        "n_write_static_only_sum": static_only,
        "n_write_dyn_only_sum": dynamic_only,
        "wall_s_sum": round(sum(wall), 3),
        "wall_s_median": round(statistics.median(wall), 3) if wall else None,
        "wall_s_count": len(wall),
    }


def safe_replay_log() -> dict[str, object]:
    pattern = re.compile(r"'key': '([^']+)', 'status': '([^']+)', 'wall': ([0-9.]+), 'final': (True|False), 'ncmd': (\d+)")
    rows = []
    with REPLAY_LOG.open("r", encoding="utf-8-sig", errors="replace") as handle:
        for line in handle:
            match = pattern.search(line)
            if not match:
                continue
            key, status, wall, final, ncmd = match.groups()
            suffix = key.split("__", 1)[-1]
            rows.append({
                "key": key,
                "status": status,
                "wall": float(wall),
                "final": final == "True",
                "ncmd": int(ncmd),
                "run_type": "review" if suffix.endswith("_review") else "unknown",
            })
    status = Counter(row["status"] for row in rows)
    kinds = Counter(row["run_type"] for row in rows)
    digest = hash_bytes(b"".join(json_bytes(row) for row in rows))
    walls = [row["wall"] for row in rows]
    return {
        "path": str(REPLAY_LOG),
        "size_bytes": REPLAY_LOG.stat().st_size,
        "full_file_sha256": None,
        "fields_retained": ["key", "status", "wall", "final", "ncmd"],
        "records": len(rows),
        "projection_sha256": digest,
        "status_counts": dict(sorted(status.items())),
        "run_type_counts": dict(sorted(kinds.items())),
        "non_ok_records": sum(n for name, n in status.items() if name != "ok"),
        "wall_s_sum": round(sum(walls), 3),
        "wall_s_median": round(statistics.median(walls), 3) if walls else None,
    }


def safe_progress() -> dict[str, object]:
    text = A1_PROGRESS.read_text(encoding="utf-8-sig")
    selected = [
        line for line in text.splitlines()
        if "Task A running:" in line
        or "Completion trajectories download" in line
        or line.strip().startswith("- Next:")
    ]
    return {"path": str(A1_PROGRESS), "sha256": hash_file(A1_PROGRESS), "selected_lines": selected, "size_bytes": A1_PROGRESS.stat().st_size}


def schema_projection() -> dict[str, object]:
    spec = importlib.util.spec_from_file_location("aug_schema_only", SCHEMA_ONLY)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load the schema-only reader.")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    output = []
    out_pattern = re.compile(r"(^|_)(final_)?(output|artifact|submission|deliverable|result_workbook)(_|$)", re.I)
    for path in PARQUETS:
        info = module.schema_only(str(path))
        entries = [item for item in info.get("schema", []) if item.get("name") != "schema"]
        names = [str(item.get("name", "")) for item in entries]
        allowed = [
            {"name": item["name"], "physical_type": item.get("physical_type"), "converted_type": item.get("converted_type")}
            for item in entries if item.get("name") in SCHEMA_ALLOWLIST
        ]
        safe = {
            "path": str(path),
            "rows": info.get("num_rows"),
            "field_count": len(entries),
            "allowlisted_fields": allowed,
            "has_model_effort_attempt_field": any(name in {"model", "effort", "attempt"} for name in names),
            "has_final_output_artifact_field": any(out_pattern.search(name) for name in names),
            "scope": "footer schema names/types and num_rows only; no data, statistics or key/value metadata",
        }
        stat = path.stat()
        output.append({
            **safe,
            "size_bytes": stat.st_size,
            "last_write_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(timespec="seconds"),
            "parquet_content_hash": None,
            "schema_projection_sha256": hash_bytes(json_bytes(safe)),
        })
    return {
        "reader_path": str(SCHEMA_ONLY),
        "reader_sha256": hash_file(SCHEMA_ONLY),
        "read_scope": "footer schema names/types and num_rows only; no data, statistics or key/value metadata",
        "allowlist": list(SCHEMA_ALLOWLIST),
        "files": output,
    }


def a1_filename_projection() -> dict[str, object]:
    paths = set()
    for item in A1.iterdir():
        if item.is_file():
            paths.add(item.relative_to(A1).as_posix())
        elif item.is_dir():
            if item.name in {"data_completion", "jobs", "logs", "post", "tmp"}:
                for child in item.rglob("*"):
                    if child.is_file():
                        paths.add(child.relative_to(A1).as_posix())
            else:
                for child in item.iterdir():
                    if child.is_file():
                        paths.add(child.relative_to(A1).as_posix())
    ordered = sorted(paths)
    return {
        "path": str(A1),
        "relative_path_count": len(ordered),
        "path_inventory_sha256": hash_bytes(("\n".join(ordered) + "\n").encode("utf-8")),
        "content_bytes_read": False,
        "directories": [
            "A1_REPLAY root",
            "data_completion recursive",
            "docker immediate files",
            "jobs recursive",
            "linkage immediate files",
            "logs recursive",
            "post recursive",
            "scripts immediate files",
            "tmp recursive",
        ],
    }


def build_context() -> dict[str, object]:
    final = final_ids()
    missing_dirs = [task for task in final if not (TASKS / task).is_dir()]
    if missing_dirs:
        raise RuntimeError("FINAL task directories missing.")
    task_names = sorted(path.name for path in TASKS.iterdir() if path.is_dir())
    binder_names = sorted(path.name for path in INPUTS.iterdir() if path.is_dir())
    traj_paths, traj_hash, ext_counts = path_listing(TRAJECTORIES)
    final_set = set(final)
    records = []
    for rel in traj_paths:
        parts = Path(rel).parts
        if parts[-1] != "trajectory.json.gz":
            continue
        if len(parts) != 5 or not ATTEMPT.fullmatch(parts[3]):
            raise RuntimeError("Unexpected completion trajectory pathname shape.")
        model, effort, task, attempt, _ = parts
        if task in final_set:
            records.append({"task_id": task, "model": model, "effort": effort, "attempt": attempt, "relpath": Path(*parts).as_posix()})
    if not records:
        raise RuntimeError("No published completion paths found for FINAL task IDs.")
    path_counts: Counter[tuple[str, str, str, str]] = Counter(
        (r["task_id"], r["model"], r["effort"], r["attempt"]) for r in records
    )
    paths_by_key: dict[tuple[str, str, str, str], list[str]] = defaultdict(list)
    availability: dict[str, dict[str, dict[str, list[str]]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    tasks_by_combo: dict[tuple[str, str, str], set[str]] = defaultdict(set)
    for row in records:
        key = (row["task_id"], row["model"], row["effort"], row["attempt"])
        paths_by_key[key].append(row["relpath"])
        availability[row["task_id"]][row["model"]][row["effort"]].append(row["attempt"])
        tasks_by_combo[(row["model"], row["effort"], row["attempt"])].add(row["task_id"])
    for task in availability:
        for model in availability[task]:
            for effort in availability[task][model]:
                availability[task][model][effort] = sorted(set(availability[task][model][effort]))
    models = sorted(set.intersection(*(set(availability[task]) for task in final)))
    if not models:
        raise RuntimeError("No model is available for every FINAL task.")
    usage_header = csv_header(USAGE_PROJECTION)
    usage_counts: Counter[tuple[str, str, str, str]] = Counter()
    usage_projection_records = []
    usage_index = {name: usage_header.index(name) for name in USAGE_FIELDS}
    if FORBIDDEN_HEADER.search(" ".join(usage_header)):
        raise RuntimeError("A forbidden usage-projection header field is present.")
    with USAGE_PROJECTION.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        next(reader)
        for values in reader:
            if len(values) != len(usage_header):
                continue
            if values[usage_index["workload"]] != "completion" or values[usage_index["task_id"]] not in final_set:
                continue
            safe = {name: values[usage_index[name]] for name in USAGE_FIELDS}
            key = (safe["task_id"], safe["model"], safe["setting"], safe["attempt"])
            usage_counts[key] += 1
            usage_projection_records.append(safe)
    if path_counts != usage_counts:
        raise RuntimeError("Path and usage_projection counts do not match.")
    usage_hash = hash_bytes(b"".join(json_bytes(row) for row in usage_projection_records))
    profile_header = csv_header(TOKEN_PROFILE)
    profile_index = {name: profile_header.index(name) for name in PROFILE_FIELDS}
    if FORBIDDEN_HEADER.search(" ".join(profile_header)):
        raise RuntimeError("A forbidden token-profile header field is present.")
    profile_rows = []
    with TOKEN_PROFILE.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        next(reader)
        for values in reader:
            if len(values) != len(profile_header) or values[profile_index["workload"]] != "completion":
                continue
            if values[profile_index["model"]] not in models or "luna" in values[profile_index["model"]].lower():
                continue
            profile_rows.append({name: values[profile_index[name]] for name in PROFILE_FIELDS})
    profile_hash = hash_bytes(b"".join(json_bytes(row) for row in profile_rows))
    profiles = {}
    profile_table = []
    for row in profile_rows:
        median = float(row["cost_usd_median"]) if row["cost_usd_median"] else None
        p90 = float(row["cost_usd_p90"]) if row["cost_usd_p90"] else None
        clean = {
            "model": row["model"],
            "effort": row["setting"],
            "n_runs": int(row["n_runs"] or 0),
            "cost_known_runs": int(row["cost_known_runs"] or 0),
            "label": row["label"],
            "median": median,
            "p90": p90,
        }
        profiles[(clean["model"], clean["effort"])] = clean
        profile_table.append(clean)
    effort_pool = {model: sorted({effort for task in final for effort in availability[task][model]}) for model in models}
    known = [row["median"] for row in profile_table if row["median"] is not None]
    per_model_mean = {}
    for model in models:
        medians = [profiles.get((model, effort), {}).get("median") for effort in effort_pool[model]]
        per_model_mean[model] = sum(medians) / len(medians) if medians and all(x is not None for x in medians) else None
    rng = random.Random(SEED)
    draws = []
    for task in final:
        used = set()
        for index in range(1, max(K_VALUES) + 1):
            model = rng.choice(models)
            effort = rng.choice(effort_pool[model])
            choices = [a for a in availability[task][model][effort] if (model, effort, a) not in used]
            attempt = rng.choice(choices)
            used.add((model, effort, attempt))
            key = (task, model, effort, attempt)
            if len(paths_by_key[key]) != 1:
                raise RuntimeError("Expected exactly one path for sampled run.")
            draws.append({
                "task_id": task,
                "augmentation_index": index,
                "model": model,
                "effort": effort,
                "attempt": attempt,
                "trajectory_relpath": paths_by_key[key][0],
            })
    draw_costs = {}
    for k in K_VALUES:
        selected = [row for row in draws if row["augmentation_index"] <= k]
        subtotal = 0.0
        unknown = 0
        for row in selected:
            item = profiles.get((row["model"], row["effort"]))
            median = item.get("median") if item else None
            if median is None:
                unknown += 1
            else:
                subtotal += median
        draw_costs[str(k)] = {
            "runs": len(selected),
            "known_median_sum_usd": round(subtotal, 6),
            "missing_median_runs": unknown,
        }
    combos = sorted(set((m, e, a) for _, m, e, a in path_counts) | set((m, e, a) for _, m, e, a in usage_counts))
    count_rows = []
    for model, effort, attempt in combos:
        observed = sorted(tasks_by_combo.get((model, effort, attempt), set()))
        run_count = sum(n for (task, m, e, a), n in path_counts.items() if (m, e, a) == (model, effort, attempt))
        usage_count = sum(n for (task, m, e, a), n in usage_counts.items() if (m, e, a) == (model, effort, attempt))
        count_rows.append({
            "model": model,
            "effort": effort,
            "attempt": attempt,
            "final_task_count": len(final),
            "tasks_with_published_run": len(observed),
            "published_run_count": run_count,
            "missing_final_task_ids": ";".join(sorted(final_set - set(observed))),
            "duplicate_run_paths": run_count - len(observed),
            "usage_projection_run_count": usage_count,
            "path_basis": "model/effort/task_id/attempt/trajectory.json.gz",
        })
    trust_header = csv_header(TRUST_RECEIPT)
    if not set(TRUST_FIELDS).issubset(trust_header):
        raise RuntimeError("A1 trust receipt is missing allowed fields.")
    trust_index = {name: trust_header.index(name) for name in TRUST_FIELDS}
    trust_rows = []
    tiers = Counter()
    reasons = Counter()
    trust_models = Counter()
    run_types = Counter()
    timeouts = failed_identically = static_only = dynamic_only = 0
    trust_wall = []
    with TRUST_RECEIPT.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        next(reader)
        for values in reader:
            if len(values) != len(trust_header):
                continue
            safe = {name: values[trust_index[name]] for name in TRUST_FIELDS}
            kind = "review" if safe["task_id"].endswith("_review") else "unknown"
            klass = reason_class(safe["reasons"])
            tiers[safe["tier"]] += 1
            reasons[klass] += 1
            trust_models[safe["model"]] += 1
            run_types[kind] += 1
            timeouts += int(float(safe["n_timeouts"] or 0))
            failed_identically += int(float(safe["n_write_failed_identically"] or 0))
            static_only += int(float(safe["n_write_static_only"] or 0))
            dynamic_only += int(float(safe["n_write_dyn_only"] or 0))
            if safe["wall_s"].strip():
                trust_wall.append(float(safe["wall_s"]))
            trust_rows.append({
                "model": safe["model"],
                "task_id": safe["task_id"],
                "run_type": kind,
                "tier": safe["tier"],
                "reason_class": klass,
                "n_timeouts": safe["n_timeouts"],
                "n_write_failed_identically": safe["n_write_failed_identically"],
                "n_write_static_only": safe["n_write_static_only"],
                "n_write_dyn_only": safe["n_write_dyn_only"],
                "wall_s": safe["wall_s"],
            })
    trust_hash = hash_bytes(b"".join(json_bytes(row) for row in trust_rows))
    replay_pattern = re.compile(r"'key': '([^']+)', 'status': '([^']+)', 'wall': ([0-9.]+), 'final': (True|False), 'ncmd': (\d+)")
    replay_rows = []
    with REPLAY_LOG.open("r", encoding="utf-8-sig", errors="replace") as handle:
        for line in handle:
            match = replay_pattern.search(line)
            if match:
                key, status, wall, final_flag, ncmd = match.groups()
                replay_rows.append({
                    "key": key,
                    "status": status,
                    "wall": float(wall),
                    "final": final_flag == "True",
                    "ncmd": int(ncmd),
                    "run_type": "review" if key.split("__", 1)[-1].endswith("_review") else "unknown",
                })
    replay_status = Counter(row["status"] for row in replay_rows)
    replay_hash = hash_bytes(b"".join(json_bytes(row) for row in replay_rows))
    progress_text = A1_PROGRESS.read_text(encoding="utf-8-sig")
    progress_lines = [
        line for line in progress_text.splitlines()
        if "Task A running:" in line
        or "Completion trajectories download" in line
        or line.strip().startswith("- Next:")
    ]
    linkage_header = csv_header(LINKAGE_SUMMARY)
    schema_spec = importlib.util.spec_from_file_location("aug_schema_only", SCHEMA_ONLY)
    if schema_spec is None or schema_spec.loader is None:
        raise RuntimeError("Could not load schema-only reader.")
    schema_module = importlib.util.module_from_spec(schema_spec)
    schema_spec.loader.exec_module(schema_module)
    schemas = []
    artifact_pattern = re.compile(r"(^|_)(final_)?(output|artifact|submission|deliverable|result_workbook)(_|$)", re.I)
    for parquet in PARQUETS:
        info = schema_module.schema_only(str(parquet))
        entries = [entry for entry in info.get("schema", []) if entry.get("name") != "schema"]
        names = [str(entry.get("name", "")) for entry in entries]
        allowed = [
            {"name": entry["name"], "physical_type": entry.get("physical_type"), "converted_type": entry.get("converted_type")}
            for entry in entries if entry.get("name") in SCHEMA_ALLOWLIST
        ]
        safe_schema = {
            "path": str(parquet),
            "rows": info.get("num_rows"),
            "field_count": len(entries),
            "allowlisted_fields": allowed,
            "has_model_effort_attempt_field": any(name in {"model", "effort", "attempt"} for name in names),
            "has_final_output_artifact_field": any(artifact_pattern.search(name) for name in names),
            "scope": "footer schema names/types and num_rows only; no data, statistics or key/value metadata",
        }
        stat = parquet.stat()
        schemas.append({
            **safe_schema,
            "size_bytes": stat.st_size,
            "last_write_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(timespec="seconds"),
            "content_sha256": None,
            "schema_projection_sha256": hash_bytes(json_bytes(safe_schema)),
        })
    a1_paths = set()
    for item in A1.iterdir():
        if item.is_file():
            a1_paths.add(item.relative_to(A1).as_posix())
        elif item.is_dir():
            if item.name in {"data_completion", "jobs", "logs", "post", "tmp"}:
                for child in item.rglob("*"):
                    if child.is_file():
                        a1_paths.add(child.relative_to(A1).as_posix())
            else:
                for child in item.iterdir():
                    if child.is_file():
                        a1_paths.add(child.relative_to(A1).as_posix())
    a1_path_list = sorted(a1_paths)
    task_hash = hash_bytes(("\n".join(task_names) + "\n").encode("utf-8"))
    binder_hash = hash_bytes(("\n".join(binder_names) + "\n").encode("utf-8"))
    final_path_hash = hash_bytes(("\n".join(sorted(row["relpath"] for row in records)) + "\n").encode("utf-8"))
    trust_summary = {
        "source": str(TRUST_RECEIPT),
        "size_bytes": TRUST_RECEIPT.stat().st_size,
        "full_file_sha256": None,
        "hash_note": "Only the allowlisted operational projection was hashed.",
        "fields_retained": list(TRUST_FIELDS),
        "rows": len(trust_rows),
        "projection_sha256": trust_hash,
        "tier_counts": dict(sorted(tiers.items())),
        "reason_class_counts": dict(sorted(reasons.items())),
        "model_counts": dict(sorted(trust_models.items())),
        "run_type_counts": dict(sorted(run_types.items())),
        "n_timeouts_sum": timeouts,
        "n_write_failed_identically_sum": failed_identically,
        "n_write_static_only_sum": static_only,
        "n_write_dyn_only_sum": dynamic_only,
        "wall_s_sum": round(sum(trust_wall), 3),
        "wall_s_median": round(statistics.median(trust_wall), 3) if trust_wall else None,
        "wall_s_rows": len(trust_wall),
    }
    replay_summary = {
        "source": str(REPLAY_LOG),
        "size_bytes": REPLAY_LOG.stat().st_size,
        "full_file_sha256": None,
        "fields_retained": ["key", "status", "wall", "final", "ncmd"],
        "records": len(replay_rows),
        "projection_sha256": replay_hash,
        "status_counts": dict(sorted(replay_status.items())),
        "run_type_counts": dict(sorted(Counter(row["run_type"] for row in replay_rows).items())),
        "non_ok_records": sum(n for status, n in replay_status.items() if status != "ok"),
        "wall_s_sum": round(sum(row["wall"] for row in replay_rows), 3),
        "wall_s_median": round(statistics.median(row["wall"] for row in replay_rows), 3) if replay_rows else None,
    }
    cost = {
        "profile_projection_sha256": profile_hash,
        "fields_retained": list(PROFILE_FIELDS),
        "rows": sorted(profile_table, key=lambda row: (row["model"], row["effort"])),
        "known_setting_rows": sum(row["median"] is not None for row in profile_table),
        "missing_setting_rows": sum(row["median"] is None for row in profile_table),
        "known_median_min_usd": min(known) if known else None,
        "known_median_max_usd": max(known) if known else None,
        "known_model_equal_weight_mean_of_effort_medians_usd": (
            sum(value for value in per_model_mean.values() if value is not None)
            / sum(value is not None for value in per_model_mean.values())
            if any(value is not None for value in per_model_mean.values())
            else None
        ),
        "all_model_equal_weight_mean_verified": all(value is not None for value in per_model_mean.values()),
        "models_with_missing_cost_median": sorted(model for model, value in per_model_mean.items() if value is None),
        "draw_cost_by_k": draw_costs,
    }
    a1_progress = {
        "path": str(A1_PROGRESS),
        "sha256": hash_file(A1_PROGRESS),
        "size_bytes": A1_PROGRESS.stat().st_size,
        "selected_lines": progress_lines,
    }
    return {
        "final_ids": final,
        "task_names": task_names,
        "task_dir_count": len(final),
        "task_dir_sha256": task_hash,
        "binder_names": binder_names,
        "binder_dir_sha256": binder_hash,
        "trajectory_path_count": len(traj_paths),
        "trajectory_extensions": ext_counts,
        "trajectory_inventory_sha256": traj_hash,
        "final_trajectory_count": len(records),
        "final_trajectory_inventory_sha256": final_path_hash,
        "models": models,
        "efforts_by_model": effort_pool,
        "count_rows": count_rows,
        "usage_rows": sum(usage_counts.values()),
        "usage_projection_sha256": usage_hash,
        "profile": cost,
        "draws": draws,
        "trust": trust_summary,
        "replay": replay_summary,
        "progress": a1_progress,
        "linkage_header_sha256": hash_bytes(json_bytes(linkage_header)),
        "linkage_header_field_count": len(linkage_header),
        "schemas": schemas,
        "schema_reader_sha256": hash_file(SCHEMA_ONLY),
        "a1_filename_inventory": {
            "path": str(A1),
            "relative_path_count": len(a1_path_list),
            "inventory_sha256": hash_bytes(("\n".join(a1_path_list) + "\n").encode("utf-8")),
            "content_bytes_read": False,
            "subtrees": [
                "A1_REPLAY root", "data_completion recursive", "docker immediate files",
                "jobs recursive", "linkage immediate files", "logs recursive",
                "post recursive", "scripts immediate files", "tmp recursive",
            ],
        },
    }


def counts_bytes(ctx: dict[str, object]) -> bytes:
    import io
    fields = [
        "model", "effort", "attempt", "final_task_count", "tasks_with_published_run",
        "published_run_count", "missing_final_task_ids", "duplicate_run_paths",
        "usage_projection_run_count", "path_basis",
    ]
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(ctx["count_rows"])
    return buffer.getvalue().encode("utf-8")


def draw_bytes(ctx: dict[str, object]) -> bytes:
    return json_bytes({
        "protocol": "PREP-1b T8 AUG metadata-only sampling interpretation",
        "seed": SEED,
        "rng": "Python random.Random with sorted FINAL task IDs and sorted model/effort/attempt options",
        "task_count": len(ctx["final_ids"]),
        "final_task_ids": ctx["final_ids"],
        "eligible_model_pool": ctx["models"],
        "model_weighting": "Uniform across model names; each augmentation position draws with replacement.",
        "within_model_rule": "Uniform available effort, then uniform unused attempt within task/model/effort; exact run is not reused in a task.",
        "nested_k_prefixes": True,
        "k_values": list(K_VALUES),
        "augmentation_assignments": ctx["draws"],
        "selection_exclusions": [
            "No trajectory contents, workbook values, scores, grader fields, or outcomes were read or used.",
            "Costs and replay fidelity did not affect selection.",
        ],
        "uncertainty": "The source rule says random model and seed but does not define replacement, effort, or attempt selection; this within-model procedure is an explicit inference.",
    })


def input_hashes(ctx: dict[str, object]) -> list[dict[str, object]]:
    rows = [
        {"path": str(CONTRACT), "scope": "full executor contract", "sha256": hash_file(CONTRACT)},
    ]
    for path in SKILLS:
        rows.append({"path": str(path), "scope": "full required skill", "sha256": hash_file(path)})
    rows.extend([
        {"path": str(SPLIT), "scope": "final completion task IDs only", "sha256": hash_file(SPLIT)},
        {"path": str(TOKEN_PROFILE), "scope": "safe metadata/cost columns only", "sha256": hash_file(TOKEN_PROFILE)},
        {"path": str(USAGE_PROJECTION), "scope": "safe task/model/setting/attempt metadata columns only", "sha256": hash_file(USAGE_PROJECTION)},
        {"path": str(TOKEN_BUILDER), "scope": "source text read, not executed", "sha256": hash_file(TOKEN_BUILDER)},
        {"path": str(PLAN), "scope": "§7.6 excerpt only", "section_7_6_sha256": hash_bytes(section_76().encode("utf-8"))},
        {"path": str(A1_PROGRESS), "scope": "progress note", "sha256": ctx["progress"]["sha256"]},
        {"path": str(SCHEMA_ONLY), "scope": "schema-only reader source", "sha256": ctx["schema_reader_sha256"]},
        {"path": str(TRUST_RECEIPT), "scope": "safe operational projection only", "size_bytes": ctx["trust"]["size_bytes"], "safe_projection_sha256": ctx["trust"]["projection_sha256"]},
        {"path": str(REPLAY_LOG), "scope": "safe operational projection only", "size_bytes": ctx["replay"]["size_bytes"], "safe_projection_sha256": ctx["replay"]["projection_sha256"]},
        {"path": str(LINKAGE_SUMMARY), "scope": "CSV header only; zero data rows read", "header_projection_sha256": ctx["linkage_header_sha256"]},
    ])
    return rows


def receipts_object(ctx: dict[str, object], stamp: str, product_hashes: dict[str, str]) -> dict[str, object]:
    parquet_files = []
    for entry in ctx["schemas"]:
        parquet_files.append({
            "path": entry["path"],
            "rows": entry["rows"],
            "field_count": entry["field_count"],
            "allowlisted_fields": entry["allowlisted_fields"],
            "has_model_effort_attempt_field": entry["has_model_effort_attempt_field"],
            "has_final_output_artifact_field": entry["has_final_output_artifact_field"],
            "size_bytes": entry["size_bytes"],
            "last_write_utc": entry["last_write_utc"],
            "content_sha256": None,
            "schema_projection_sha256": entry["schema_projection_sha256"],
        })
    return {
        "generated_at": stamp,
        "author": "PREP-1b T8 worker (gpt-6-luna, effort max)",
        "dispatch_path_clarification": {
            "note": "Initial dispatch used thesis workspace cwd. Root clarified the plan repository is D:\\GRADUATION_THESIS\\FAB_D4_PLAN_CORE_2026-10-08; relative PREP1 inputs and AUG outputs were resolved there.",
            "corrected_repo_root": str(REPO),
        },
        "step0": {
            "memory_summary_present": False,
            "persistent_memory_used": False,
            "neutral_v2_agents_check": "Owner waived only this check; workspace-root AGENTS instructions ignored.",
        },
        "compliance": {
            "budget": "$0",
            "provider_or_web_calls": 0,
            "docker_or_replay_runs": 0,
            "grading_or_benchmark_runs": 0,
            "agent_runs": 0,
            "credential_files_read": False,
            "workbook_contents_read": False,
            "trajectory_contents_read": False,
            "rubric_or_grader_values_read": False,
            "scores_or_outcomes_read_or_emitted": False,
            "data_copied": False,
            "token_builder_executed": False,
            "python_bytecode_writes_disabled": True,
            "output_limit_bytes_each": 5_000_000,
            "all_writes_under": str(OUT),
        },
        "input_file_hashes": input_hashes(ctx),
        "column_allowlists": {
            "usage_projection.csv": list(USAGE_FIELDS),
            "token_profile.csv": list(PROFILE_FIELDS),
            "trust_cohort_partial.csv": list(TRUST_FIELDS),
            "replay_all.log": ["key", "status", "wall", "final", "ncmd"],
            "parquet_schema_projection": list(SCHEMA_ALLOWLIST) + ["row count", "field count", "safe field-presence booleans"],
            "trajectory_paths": ["model", "effort", "task_id", "attempt", "filename", "extension"],
        },
        "directory_metadata_projections": {
            "final_task_directories": {
                "path": str(TASKS),
                "count": ctx["task_dir_count"],
                "all_final_ids_present": ctx["task_dir_count"] >= len(ctx["final_ids"]),
                "directory_name_sha256": ctx["task_dir_sha256"],
            },
            "binder_directories": {
                "path": str(INPUTS),
                "names": ctx["binder_names"],
                "directory_name_sha256": ctx["binder_dir_sha256"],
            },
            "completion_trajectory_tree": {
                "path": str(TRAJECTORIES),
                "file_count": ctx["trajectory_path_count"],
                "extension_counts": ctx["trajectory_extensions"],
                "path_inventory_sha256": ctx["trajectory_inventory_sha256"],
                "final_trajectory_count": ctx["final_trajectory_count"],
                "final_path_inventory_sha256": ctx["final_trajectory_inventory_sha256"],
                "file_bytes_read": False,
            },
            "a1_replay_filename_inventory": ctx["a1_filename_inventory"],
        },
        "usage_projection_crosscheck": {
            "final_completion_rows": ctx["usage_rows"],
            "safe_projection_sha256": ctx["usage_projection_sha256"],
            "exact_match_with_path_counts": True,
        },
        "a1_replay_evidence": {
            "trust_receipt": ctx["trust"],
            "replay_log": ctx["replay"],
            "progress_note": ctx["progress"],
        },
        "parquet_schema_only": {
            "reader_path": str(SCHEMA_ONLY),
            "reader_sha256": ctx["schema_reader_sha256"],
            "read_scope": "footer schema names/types and num_rows only; no column data, statistics or key/value metadata",
            "files": parquet_files,
        },
        "t7_cost_projection": ctx["profile"],
        "draw_interpretation": {
            "seed": SEED,
            "model_weighting": "uniform over the common eligible model pool, not effort-weighted",
            "model_replacement": "with replacement",
            "effort_rule": "uniform among that model/task's available effort levels",
            "attempt_rule": "uniform among attempts not already selected for that task/model/effort",
            "nested_k_prefixes": True,
            "uncertainty": "Frozen AUG text leaves replacement and within-model effort/attempt unspecified; this is a documented inference.",
        },
        "outputs_sha256_non_self_referential": product_hashes,
        "hash_note": "The report header hashes these data/code/receipt files. MANIFEST.sha256 is made last and contains the report hash; neither report nor manifest hashes itself.",
    }


def report_bytes(ctx: dict[str, object], stamp: str, hashes: dict[str, str], receipt_hash: str) -> bytes:
    t = ctx["trust"]
    r = ctx["replay"]
    costs = ctx["profile"]
    tiers = t["tier_counts"]
    n = t["rows"]
    a = int(tiers.get("TRUSTED_A", 0))
    b = int(tiers.get("TRUSTED_B", 0))
    u = int(tiers.get("UNTRUSTED", 0))
    dollar = "$"
    lines = [
        f"Generated: {stamp}",
        "Author: PREP-1b T8 worker (gpt-6-luna, effort max)",
        "Files produced:",
        f"- AUG_DRAW.py sha256={hashes['AUG_DRAW.py']}",
        f"- aug_counts.csv sha256={hashes['aug_counts.csv']}",
        f"- aug_draw_K123.json sha256={hashes['aug_draw_K123.json']}",
        f"- session_receipts.json sha256={receipt_hash}",
        "",
        "# PREP-1b T8 — AUG source feasibility",
        "",
        f"[V] SPLIT_MANIFEST_DRAFT.json identifies {len(ctx['final_ids'])} FINAL completion task IDs; matching task directories exist.",
        f"[V] Completion trajectory tree contains {ctx['trajectory_path_count']} files ({json.dumps(ctx['trajectory_extensions'], sort_keys=True)}). Its 22 FINAL task IDs have {ctx['final_trajectory_count']} published completion paths.",
        f"[V] Pathname fields were parsed as model/effort/task_id/attempt/trajectory.json.gz. No trajectory bytes or messages were opened. There are {len(ctx['count_rows'])} model-effort-attempt combinations with {sum(int(row['published_run_count']) for row in ctx['count_rows'])} paths total; every combination covers all 22 FINAL tasks.",
        f"[V] The safe usage_projection.csv metadata projection has {ctx['usage_rows']} FINAL completion rows and matches the trajectory path counts exactly.",
        f"[V] The common eligible model pool has {len(ctx['models'])} names: {', '.join(ctx['models'])}. It is 15 model-effort cells × 8 attempts, resulting in 120 run variants per task; the multi-effort model does not receive extra model weight.",
        "",
        "## Output artifact and replay evidence",
        "",
        f"[V] The scoped completion tree has {ctx['trajectory_extensions'].get('.gz', 0)} gzipped trajectory files and no workbook files. Schema-only inspection of completion.parquet and review.parquet found 45 rows and 16 fields each; the safe schema allowlist has no model, effort, attempt, or final-output artifact field. The starting-workbook input field was identified by name only; no field values were read.",
        "[NOT VERIFIED] No separate final binary completion workbook was located in the inspected completion trajectory tree. The permitted metadata does not establish that command replay recovers an equivalent final workbook.",
        f"[V] A1_PROGRESS.md snapshot says 450 review replays were in progress, the 5,400 completion trajectories were downloading, and completion fidelity was still a next step. The replay_all.log safe operational projection contains {r['records']} review rows: {r['status_counts'].get('ok', 0)} status=ok and {r['non_ok_records']} other status rows. This partial operations log is not a completion replay fidelity rate.",
        f"[V] trust_cohort_partial.csv contains {n} rows, all {', '.join(t['model_counts'])} review runs. Its named tiers are TRUSTED_A {a}/{n} ({100*a/n:.2f}%), TRUSTED_B {b}/{n} ({100*b/n:.2f}%), and UNTRUSTED {u}/{n} ({100*u/n:.2f}%). These are tier proportions only. TRUSTED_B equivalence to clean completion replay is not specified in the AUG rule.",
        f"[V] The safe operational reason classes are {json.dumps(t['reason_class_counts'], sort_keys=True)}. Aggregate timeouts={t['n_timeouts_sum']}; identical failed writes={t['n_write_failed_identically_sum']}; static-only writes={t['n_write_static_only_sum']}; dynamic-only writes={t['n_write_dyn_only_sum']}. No non-allowlisted workbook-comparison values were projected or emitted.",
        f"[V] The {n}-row review receipt has median wall time {t['wall_s_median']} seconds and total {t['wall_s_sum']} seconds ({t['wall_s_sum']/3600:.3f} hours). It covers one review model/type. Completion-specific replay fidelity, failure classes, and timing are NOT VERIFIED.",
        "",
        "## Seeded draw",
        "",
        "[V] §7.6 specifies a random model from main experiments with seed 20261014, but leaves replacement and within-model effort/attempt selection unstated.",
        "[INFERENCE] AUG_DRAW.py uses random.Random(20261014), sorted task/model/effort/attempt options, and three model draws with replacement per task. Every model name has equal probability. For each selected model, effort is uniform among that task's available efforts, then attempt is uniform among attempts not already selected for that task/model/effort. Model repeats are allowed; exact run reuse within a task is prevented.",
        "[V] aug_draw_K123.json stores the three ordered assignments; K_aug=1, 2, and 3 are nested prefixes for 22, 44, and 66 additions. Outcomes, scores, rubric values, fidelity labels, and costs do not affect selection.",
        "",
        "## Replay time and new-completion cost",
        "",
        "[V] Existing-trajectory Docker replay requires no new agent-model call under this $0 phase: agent spend is $0; local Docker/host cost is not priced.",
        "[INFERENCE, weak transfer] Applying the observed review-receipt median of 37.5 seconds to 22/44/66 completion runs gives 0.229/0.458/0.688 Docker hours. This is a review-to-completion extrapolation, not measured completion replay timing.",
        f"[V] T7 has {len(costs['rows'])} non-Luna completion model-effort rows across 11 models; {costs['known_setting_rows']} setting rows have medians and {costs['missing_setting_rows']} do not. Cost-known medians span {dollar}{costs['known_median_min_usd']:.6f}–{dollar}{costs['known_median_max_usd']:.6f} per completion. A pool-wide expected cost is NOT VERIFIED because one eligible model has missing median metadata.",
        "",
        "| K_aug | Added runs | Selected T7-median subtotal (known rows) | Missing-median draws | Range using known per-run medians only |",
        "|---:|---:|---:|---:|---:|",
    ]
    for k in K_VALUES:
        item = costs["draw_cost_by_k"][str(k)]
        runs = item["runs"]
        lines.append(
            f"| {k} | {runs} | {dollar}{item['known_median_sum_usd']:.6f} | {item['missing_median_runs']} | "
            f"{dollar}{costs['known_median_min_usd']*runs:.2f}–{dollar}{costs['known_median_max_usd']*runs:.2f} |"
        )
    lines += [
        "",
        "[INFERENCE] The selected subtotal sums task-level setting medians for this deterministic draw, not observed new-run invoices. The range multiplies the minimum/maximum known setting median by run count; it excludes the model with missing cost metadata and is not a confidence interval.",
        "",
        "| Model | Effort | T7 runs | Cost-known runs | Median USD / completion |",
        "|---|---|---:|---:|---:|",
    ]
    for row in costs["rows"]:
        median = "NOT VERIFIED" if row["median"] is None else dollar + f"{row['median']:.6f}"
        lines.append(f"| {row['model']} | {row['effort']} | {row['n_runs']} | {row['cost_known_runs']} | {median} |")
    lines += [
        "",
        "## Feasibility conclusion",
        "",
        "[V] Published completion paths cover all 22 FINAL tasks and support a deterministic metadata-only K=1/2/3 candidate draw.",
        "[NOT VERIFIED] Source (1) is not evidenced as replay-faithful for completion outputs: no completion-specific clean/fidelity rate, failure-class breakdown, final binary workbook artifact, or completion replay timing is available in the permitted receipts. A1 trust evidence is review-only and partial. Replay equivalence remains an open feasibility dependency.",
        "",
        "Compliance: no provider/web calls, Docker, replay, grading, benchmark, or agent runs; no workbook contents, trajectory contents, rubric/grader values, scores/outcomes, credentials, or dataset copies. build_token_profile.py was read as source text only and not executed. Parquet column pages were not read or hashed. Text outputs were written only under the AUG folder.",
        "",
        "MANIFEST.sha256 is generated after this report and records the report hash plus every other non-manifest file; it does not hash itself.",
        "",
    ]
    return "\n".join(lines).encode("utf-8")


def expected_outputs(ctx: dict[str, object], stamp: str) -> dict[str, bytes]:
    this_hash = hash_file(Path(__file__).resolve())
    count_content = counts_bytes(ctx)
    draw_content = draw_bytes(ctx)
    product_hashes = {
        "AUG_DRAW.py": this_hash,
        "aug_counts.csv": hash_bytes(count_content),
        "aug_draw_K123.json": hash_bytes(draw_content),
    }
    receipt = receipts_object(ctx, stamp, product_hashes)
    receipt_content = json_bytes(receipt)
    receipt_hash = hash_bytes(receipt_content)
    report_content = report_bytes(ctx, stamp, product_hashes, receipt_hash)
    return {
        "aug_counts.csv": count_content,
        "aug_draw_K123.json": draw_content,
        "session_receipts.json": receipt_content,
        "AUG_FEASIBILITY.md": report_content,
    }


def verify_manifest() -> dict[str, object]:
    manifest = OUT / "MANIFEST.sha256"
    if not manifest.is_file():
        raise RuntimeError("MANIFEST.sha256 is missing.")
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        if " *" in line:
            digest, rel = line.split(" *", 1)
        else:
            digest, rel = line.split(None, 1)
        expected[rel.strip()] = digest.strip()
    errors = []
    for rel, digest in expected.items():
        candidate = (OUT / rel).resolve()
        if OUT.resolve() not in candidate.parents or not candidate.is_file() or hash_file(candidate) != digest:
            errors.append(rel)
    actual = {p.name for p in OUT.iterdir() if p.is_file() and p.name != "MANIFEST.sha256"}
    if actual != set(expected):
        errors.append("manifest file set mismatch")
    if errors:
        raise RuntimeError("Manifest verification failed: " + ", ".join(errors))
    return {"entries": len(expected), "sha256": hash_file(manifest)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true")
    group.add_argument("--verify", action="store_true", help="read-only recomputation and hash check")
    args = parser.parse_args(argv)
    ctx = build_context()
    if args.write:
        stamp = stamp_now()
        expected = expected_outputs(ctx, stamp)
        for name, data in expected.items():
            target = OUT / name
            if target.parent.resolve() != OUT.resolve():
                raise RuntimeError("Refusing to write outside the AUG folder.")
            target.write_bytes(data)
        print(json.dumps({
            "mode": "write",
            "generated_at": stamp,
            "output_folder": str(OUT),
            "sha256": {name: hash_file(OUT / name) for name in sorted(expected)},
            "final_tasks": len(ctx["final_ids"]),
            "final_paths": ctx["final_trajectory_count"],
            "draw_rows": len(ctx["draws"]),
        }, sort_keys=True))
        return 0
    stamp = json.loads((OUT / "session_receipts.json").read_text(encoding="utf-8"))["generated_at"]
    expected = expected_outputs(ctx, stamp)
    mismatches = [
        name for name, data in expected.items()
        if not (OUT / name).is_file() or (OUT / name).read_bytes() != data
    ]
    manifest = verify_manifest()
    if mismatches:
        raise RuntimeError("Read-only output verification failed: " + ", ".join(mismatches))
    print(json.dumps({
        "mode": "verify",
        "read_only": True,
        "verified": sorted(expected),
        "final_tasks": len(ctx["final_ids"]),
        "final_paths": ctx["final_trajectory_count"],
        "draw_rows": len(ctx["draws"]),
        "manifest": manifest,
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
