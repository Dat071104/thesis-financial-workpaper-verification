"""Build and administer the sealed C2 human solvability audit.

All answer-bearing work stays in memory or under private/c2. Public output from
this module is limited to counts and hashes. The packet contains only displayed
evidence and instructions for the independent labelers.
"""

from __future__ import annotations

import argparse
import contextlib
import csv
import hashlib
import html
import io
import json
import logging
import math
import os
import re
import shutil
import sys
import time
import zipfile
from collections import Counter, defaultdict
from datetime import UTC, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Iterable

from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig

from d4s2.audit import classify
from d4s2.fileutil import write_text
from d4s2.gen_keep import run_synthetic_binder_keep
from d4s2.pack_checks import verify_pack
from d4s2.pack_run import payload_text
from d4s2.packs import BinderContext, build_one
from d4s2.part_a import INDUSTRIES, MANIFEST_FIELDS, sha256_file, sha256_tree
from d4s2.seeds import SeedGuardError, require_allowed_seed
from d4s2.selection import select
from d4s2.solver_displayed import solve_pack


C2_SEED_START = 7_100_040
C2_SEED_INITIAL_END = 7_100_049
C2_SEED_END = 7_100_079
SEED_C2 = 20261117
PER_STRATUM = 30
STRATA = (
    ("S1", "manufacturing", "COPY"),
    ("S2", "manufacturing", "AGGREGATE"),
    ("S3", "manufacturing", "ARITHMETIC"),
    ("S4", "staffing_services", "COPY"),
    ("S5", "staffing_services", "AGGREGATE"),
)
STRATUM_CODE = {(industry, family): code for code, industry, family in STRATA}
TAG_VALUES = ("PRIMARY", "CR06_ONLY")
STATUS_VALUES = ("ANSWERED", "UNSURE", "UNRESOLVED")
UNSURE_CODES = ("NOT_SHOWN", "AMBIGUOUS", "CONFLICT", "PACKET_PROBLEM", "OTHER")
LABEL_FIELDS = ("item", "status", "answer", "records_used", "note")
KEY_FIELDS = ("item", "pack_id", "stratum", "tag", "seed", "key", "gold_value",
              "solver_answer", "true_record_ids")
WORKSHEET_FIELDS = (
    "item", "status_a", "answer_a", "records_used_a", "note_a",
    "status_b", "answer_b", "records_used_b", "note_b", "needs_discussion",
    "final_status", "final_answer", "reason",
)
MANIFEST_FIELDS_C2 = MANIFEST_FIELDS
GENERATION_LOG_FIELDS = ("pool", "industry", "seed", "outcome", "reason", "replaced_by_seed", "source")
PACKET_FILES = ("ITEMS.html", "GRADER.html", "CODEBOOK.md", "LABELS_C2_TEMPLATE.csv", "INSTRUCTIONS.md")
PACKET_ZIP_DATE = (2026, 11, 22, 0, 0, 0)
HANDIN_RECEIPT_FILES = {"SV1": "C2_HANDIN_SV1.json", "SV2": "C2_HANDIN_SV2.json"}


class C2Error(ValueError):
    """A safe, user-facing C2 validation error."""


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_bytes(data)
    os.replace(temporary, path)


def _write_csv(path: Path, fields: Iterable[str], rows: Iterable[dict[str, Any]]) -> None:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(fields), lineterminator="\n", extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
    write_text(path, buffer.getvalue())


def require_c2_seed(seed: int) -> int:
    """Reject every C2 generation seed outside the reserved C2 block."""
    if isinstance(seed, bool) or not isinstance(seed, int) or not C2_SEED_START <= seed <= C2_SEED_END:
        raise SeedGuardError("C2 seed is outside the reserved range")
    require_allowed_seed(seed, ("dev",))
    return seed


def _seed_pattern() -> re.Pattern[str]:
    forms = [form for seed in range(C2_SEED_START, C2_SEED_END + 1)
             for form in (str(seed), f"{seed:,}")]
    return re.compile(r"(?<![0-9,])(?:" + "|".join(re.escape(v) for v in forms) + r")(?![0-9,])")


def _walk_files(root: Path, excluded_dirs: set[str]) -> Iterable[Path]:
    if not root.exists():
        return
    for current, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in excluded_dirs)
        for name in sorted(names):
            yield Path(current) / name


def _preflight_seed_hits(repo_root: Path) -> dict[str, int]:
    """Count reserved-range mentions without printing file paths or file contents."""
    pattern = _seed_pattern()
    manifests = [p for p in _walk_files(repo_root, {".git", "_upstream", ".venv", "private", "spike_out"})
                 if p.name.startswith("WORLD_MANIFEST_") and p.suffix.lower() == ".csv"]
    logs = [p for p in _walk_files(repo_root, {".git", "_upstream", ".venv", "private", "spike_out"})
            if p.name == "GENERATION_LOG.csv"]
    manifest_hits = sum(len(pattern.findall(p.read_text(encoding="utf-8", errors="replace"))) for p in manifests)
    log_hits = sum(len(pattern.findall(p.read_text(encoding="utf-8", errors="replace"))) for p in logs)
    spike_path_hits = 0
    spike_file_hits = 0
    spike_content_hits = 0
    spike_root = repo_root / "spike_out"
    if spike_root.exists():
        for path in spike_root.rglob("*"):
            if pattern.search(str(path)):
                spike_path_hits += 1
            if path.is_file():
                try:
                    data = path.read_bytes()
                except OSError:
                    continue
                found = len(pattern.findall(data.decode("ascii", errors="ignore")))
                if found:
                    spike_file_hits += 1
                    spike_content_hits += found
    return {
        "world_manifest_hits": manifest_hits,
        "generation_log_hits": log_hits,
        "spike_out_path_hits": spike_path_hits,
        "spike_out_content_files": spike_file_hits,
        "spike_out_content_hits": spike_content_hits,
    }


def preflight_generation(repo_root: Path) -> dict[str, int]:
    """Enforce the no-reuse preflight before creating either C2 output tree."""
    if (repo_root / "spike_out" / "c2").exists() or (repo_root / "private" / "c2").exists():
        raise C2Error("C2 output already exists")
    hits = _preflight_seed_hits(repo_root)
    if any(hits.values()):
        raise C2Error("reserved C2 seed range already appears in recorded outputs")
    return hits


def _append_generation_log(path: Path, row: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    mode = "a" if exists else "w"
    with path.open(mode, encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=GENERATION_LOG_FIELDS, lineterminator="\n")
        if not exists:
            writer.writeheader()
        writer.writerow(row)
        stream.flush()
        os.fsync(stream.fileno())


def _manifest_row_c2(repo_root: Path, industry: str, seed: int, seconds: float) -> dict[str, str]:
    private = repo_root / "private" / "c2" / "private" / f"{industry}_{seed}"
    binder = repo_root / "spike_out" / "c2" / f"{industry}_{seed}"
    generation = json.loads((binder / "generation_manifest.json").read_text(encoding="utf-8"))
    return {
        "seed": str(seed),
        "industry": industry,
        "run_id": str(generation["run_id"]),
        "world_sha256": sha256_file(private / "sampled_world" / "sampled_world.json"),
        "pbc_file_map_sha256": sha256_file(private / "sampled_world" / "pbc_file_map.json"),
        "planning_inputs_sha256": sha256_file(private / "planning" / "Financial Audit Planning Inputs.json"),
        "retained_tree_sha256": sha256_tree(private),
        "seconds": f"{seconds:.3f}",
        "artifact_count": str(len(generation.get("artifacts", []))),
    }


def generate_binders(repo_root: Path) -> dict[str, Any]:
    """Generate only seeds 7,100,040–7,100,049 and log every outcome immediately."""
    repo_root = repo_root.resolve()
    preflight_generation(repo_root)
    binder_root = repo_root / "spike_out" / "c2"
    private_root = repo_root / "private" / "c2" / "private"
    binder_root.mkdir(parents=True, exist_ok=False)
    private_root.mkdir(parents=True, exist_ok=False)
    manifest_path = repo_root / "build" / "spike" / "WORLD_MANIFEST_C2.csv"
    log_path = repo_root / "build" / "spike" / "GENERATION_LOG.csv"
    _write_csv(manifest_path, MANIFEST_FIELDS_C2, [])
    attempted = succeeded = failed = 0
    failures_by_class: Counter[str] = Counter()
    for seed in range(C2_SEED_START, C2_SEED_INITIAL_END + 1):
        for industry in INDUSTRIES:
            require_c2_seed(seed)
            attempted += 1
            binder = binder_root / f"{industry}_{seed}"
            started = time.perf_counter()
            try:
                config = SyntheticBinderConfig(industry, seed, binder, run_id=f"c2-{industry}-{seed}")
                # The pinned synthetic generator is local and deterministic; suppress its progress
                # output so no generated field or value can enter the terminal or a log.
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    run_synthetic_binder_keep(config, private_root, allowed_seed_ranges=("dev",))
            except Exception as error:
                failed += 1
                failures_by_class[type(error).__name__] += 1
                shutil.rmtree(binder, ignore_errors=True)
                shutil.rmtree(private_root / f"{industry}_{seed}", ignore_errors=True)
                _append_generation_log(log_path, {
                    "pool": "C2", "industry": industry, "seed": str(seed), "outcome": "failed",
                    "reason": type(error).__name__, "replaced_by_seed": "", "source": "d4s2.c2_audit",
                })
            else:
                elapsed = time.perf_counter() - started
                row = _manifest_row_c2(repo_root, industry, seed, elapsed)
                with manifest_path.open("a", encoding="utf-8", newline="") as stream:
                    writer = csv.DictWriter(stream, fieldnames=MANIFEST_FIELDS_C2, lineterminator="\n")
                    writer.writerow(row)
                    stream.flush()
                    os.fsync(stream.fileno())
                _append_generation_log(log_path, {
                    "pool": "C2", "industry": industry, "seed": str(seed), "outcome": "ok",
                    "reason": "", "replaced_by_seed": "", "source": "WORLD_MANIFEST_C2.csv",
                })
                succeeded += 1
    return {
        "attempted": attempted,
        "succeeded": succeeded,
        "failed": failed,
        "failure_classes": dict(failures_by_class),
        "requires_amendment_before_top_up": bool(failed),
    }


def _rank(seed: int, *parts: str) -> str:
    return hashlib.sha256("|".join((str(seed), *parts)).encode("utf-8")).hexdigest()


def draw_rows(rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Make the fixed C2 draw from a list already restricted to SOLVED_MATCH."""
    chosen: list[dict[str, Any]] = []
    eligible_counts: dict[str, int] = {}
    for code, industry, family in STRATA:
        pool = [row for row in rows if row["industry"] == industry and row["family"] == family]
        eligible_counts[code] = len(pool)
        ranked = sorted(pool, key=lambda row: _rank(SEED_C2, f"{industry}|{family}", row["pack_id"]))
        chosen.extend(ranked[:PER_STRATUM])
    if any(count < PER_STRATUM for count in eligible_counts.values()):
        return [], eligible_counts
    chosen.sort(key=lambda row: _rank(SEED_C2, "order", row["pack_id"]))
    for number, row in enumerate(chosen, 1):
        row["item"] = number
    return chosen, eligible_counts


def _read_generation_manifest(repo_root: Path) -> list[dict[str, str]]:
    path = repo_root / "build" / "spike" / "WORLD_MANIFEST_C2.csv"
    if not path.exists():
        raise C2Error("C2 generation manifest is missing")
    with path.open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != tuple(MANIFEST_FIELDS_C2):
            raise C2Error("C2 generation manifest schema is invalid")
        return list(reader)


def _has_generation_failure(repo_root: Path) -> bool:
    path = repo_root / "build" / "spike" / "GENERATION_LOG.csv"
    if not path.exists():
        return False
    with path.open("r", encoding="utf-8", newline="") as stream:
        return any(row.get("pool") == "C2" and row.get("outcome") != "ok" for row in csv.DictReader(stream))


def collect_eligible(repo_root: Path) -> list[dict[str, Any]]:
    """Build every CR-06 pack, run the frozen solver, and retain only eligible rows."""
    c2_repo = repo_root / "private" / "c2"
    binder_root = repo_root / "spike_out" / "c2"
    rows: list[dict[str, Any]] = []
    for manifest_row in _read_generation_manifest(repo_root):
        industry = manifest_row["industry"]
        seed = int(manifest_row["seed"])
        require_c2_seed(seed)
        context = BinderContext(c2_repo, industry, seed, binder_root=binder_root)
        cr06_candidates = select(c2_repo, context, scoped=True)
        original_candidates = select(c2_repo, context, scoped=False)
        primary_cells = {(candidate["family"], candidate["target_cell"]) for candidate in original_candidates}
        for candidate in cr06_candidates:
            built = build_one(context, candidate)
            if built["status"] != "BUILT":
                continue
            problems = verify_pack(context.tables, built["payload"], built["gold"])
            if problems:
                raise C2Error("a generated pack failed the frozen display check")
            # The frozen solver runs on every built pack, including those later excluded as degenerate.
            answer = solve_pack(built["payload"])
            verdict = classify(built["gold"], answer)
            if verdict["class"] != "SOLVED_MATCH" or built["gold"].get("tag") == "ARITHMETIC_DEGENERATE":
                continue
            family = candidate["family"]
            tag = "PRIMARY" if (family, candidate["target_cell"]) in primary_cells else "CR06_ONLY"
            rows.append({
                "industry": industry,
                "family": family,
                "seed": seed,
                "pack_id": built["gold"]["pack_id"],
                "key": built["gold"]["key"],
                "tag": tag,
                "gold_value": built["gold"]["gold_value"],
                "solver_answer": answer["answer"],
                "true_record_ids": list(built["gold"]["true_record_ids"]),
                "payload": built["payload"],
            })
    return rows


def _render_item(number: int, payload: dict[str, Any]) -> str:
    parts = [f'<section class="item" id="item-{number}">', f"<h2>Item {number}</h2>",
             f'<p class="task">{html.escape(payload["task_text"])}</p>']
    for record in payload["records"]:
        caption = f'Record {record["record_id"]}: {record["document"]}'
        if record.get("sheet"):
            caption += f' / {record["sheet"]}'
        parts.append(f"<table><caption>{html.escape(caption)}</caption><tbody>")
        for field in record["fields"]:
            parts.append(f"<tr><th>{html.escape(str(field['label']))}</th><td>{html.escape(str(field['value']))}</td></tr>")
        parts.append("</tbody></table>")
    parts.append('<p class="answer">Your answer: ____________________</p></section>')
    return "\n".join(parts)


ITEMS_STYLE = """body{font-family:Arial,Helvetica,sans-serif;max-width:64rem;margin:1rem auto;padding:0 1rem;color:#111}
section.item{border-top:2px solid #444;margin-top:2rem;padding-top:.5rem;break-inside:avoid}
p.task{font-weight:bold;line-height:1.45}table{border-collapse:collapse;margin:.6rem 0;font-size:.9rem;width:100%}
caption{text-align:left;font-weight:bold;padding:.25rem 0}th,td{border:1px solid #bbb;padding:.2rem .45rem;text-align:left;vertical-align:top}
th{width:30%;background:#f3f3f3;font-weight:normal}p.answer{margin-top:1rem}"""


def render_items(chosen: list[dict[str, Any]]) -> str:
    sections = [_render_item(int(row["item"]), row["payload"]) for row in chosen]
    intro = ("<p>For each item, read the task and its eight records. Work out the exact figure using only the "
             "displayed information. Record your answer and the record IDs you used in the grading page.</p>")
    return ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            "<title>Evidence items</title>\n<style>" + ITEMS_STYLE + "</style></head><body>\n"
            "<h1>Evidence items</h1>\n" + intro + "\n" + "\n".join(sections) + "\n</body></html>\n")


def _key_rows(chosen: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for row in sorted(chosen, key=lambda entry: entry["item"]):
        rows.append({
            "item": row["item"],
            "pack_id": row["pack_id"],
            "stratum": STRATUM_CODE[(row["industry"], row["family"])],
            "tag": row["tag"],
            "seed": row["seed"],
            "key": row["key"],
            "gold_value": row["gold_value"],
            "solver_answer": row["solver_answer"],
            "true_record_ids": " ".join(row["true_record_ids"]),
        })
    return rows


def _key_csv_text(rows: list[dict[str, Any]]) -> str:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=KEY_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def _write_template(path: Path, count: int = 150) -> None:
    rows = [{"item": item, "status": "", "answer": "", "records_used": "", "note": ""}
            for item in range(1, count + 1)]
    _write_csv(path, LABEL_FIELDS, rows)


def _read_key(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != KEY_FIELDS:
            raise C2Error("sealed key schema is invalid")
        rows = list(reader)
    return rows


def _section_for_item(items_html: str, number: int) -> str:
    match = re.search(rf'<section class="item" id="item-{number}">(.*?)</section>', items_html, re.DOTALL)
    return match.group(1) if match else ""


def verify_packet_no_leaks(packet_dir: Path, key_path: Path, chosen: list[dict[str, Any]]) -> dict[str, int]:
    """Check secret fields internally; return counts only and never include a value in an error."""
    key_rows = _read_key(key_path)
    files = [packet_dir / name for name in PACKET_FILES]
    if any(not path.is_file() for path in files):
        raise C2Error("a packet file is missing")
    contents = {path.name: path.read_text(encoding="utf-8") for path in files}
    items_html = contents["ITEMS.html"]
    protected_hits = 0
    gold_leaks = 0
    mapping_leaks = 0
    by_item = {int(row["item"]): row for row in chosen}
    # An exact renderer comparison proves that ITEMS.html was built from displayed
    # packs only; no field from the sealed key is inserted into an item section.
    if items_html != render_items(chosen):
        gold_leaks += 1
    for key_row in key_rows:
        item = int(key_row["item"])
        section = _section_for_item(items_html, item)
        source = by_item.get(item)
        if not section or source is None:
            protected_hits += 1
            continue
        if str(source["pack_id"]) != str(key_row["pack_id"]):
            mapping_leaks += 1
        hidden_strings = (
            str(key_row["pack_id"]),
            str(key_row["stratum"]),
            str(key_row["tag"]),
            str(key_row["seed"]),
            str(source["family"]),
        )
        for secret in hidden_strings:
            if secret and any(secret in content for content in contents.values()):
                protected_hits += 1
        # The record IDs are visible by design; the hidden key must not label their roles.
        if any(re.search(r"\btrue_record_ids\b|\brole\s*[:=]", content, re.IGNORECASE)
               for content in contents.values()):
            mapping_leaks += 1
    if protected_hits or gold_leaks or mapping_leaks:
        raise C2Error(f"packet leak check failed; protected={protected_hits}, evidence={gold_leaks}, mapping={mapping_leaks}")
    return {"packet_files": len(files), "key_rows_checked": len(key_rows), "protected_hits": 0,
        "evidence_context_hits": 0, "mapping_hits": 0}


def _write_packet_zip(repo_root: Path, packet_dir: Path) -> tuple[Path, str]:
    today = datetime.now(UTC).date().isoformat()
    handoff = repo_root / "_handoff"
    handoff.mkdir(parents=True, exist_ok=True)
    path = handoff / f"C2_PACKET_{today}.zip"
    temporary = path.with_name(path.name + ".tmp")
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in PACKET_FILES:
            info = zipfile.ZipInfo(name, date_time=PACKET_ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o600 << 16
            archive.writestr(info, (packet_dir / name).read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    os.replace(temporary, path)
    return path, sha256_file(path)


def build_packet(repo_root: Path) -> dict[str, Any]:
    """Draw, write the sealed key and build the packet; reports counts and hashes only."""
    repo_root = repo_root.resolve()
    manifest_rows = _read_generation_manifest(repo_root)
    if not manifest_rows:
        raise C2Error("C2 generation manifest has no successful binders")
    eligible = collect_eligible(repo_root)
    chosen, eligible_counts = draw_rows(eligible)
    failures = _has_generation_failure(repo_root)
    if failures or not chosen:
        return {
            "binders_attempted": 20,
            "binders_succeeded": len(manifest_rows),
            "binders_failed": 20 - len(manifest_rows),
            "eligible_per_stratum": eligible_counts,
            "drawn_per_stratum": {code: 0 for code, _, _ in STRATA},
            "short_strata": [code for code, _, _ in STRATA if eligible_counts.get(code, 0) < PER_STRATUM],
            "requires_amendment_before_top_up": True,
            "packet_built": False,
        }
    packet_dir = repo_root / "build" / "spike" / "c2_packet"
    packet_dir.mkdir(parents=True, exist_ok=True)
    key_path = repo_root / "private" / "c2" / "C2_KEY.csv"
    key_path.parent.mkdir(parents=True, exist_ok=True)
    key_rows = _key_rows(chosen)
    key_text = _key_csv_text(key_rows)
    _write_bytes(key_path, key_text.encode("utf-8"))
    key_hash = sha256_file(key_path)
    write_text(repo_root / "build" / "spike" / "C2_KEY.sha256", f"{key_hash}  private/c2/C2_KEY.csv\n")
    items_html = render_items(chosen)
    write_text(packet_dir / "ITEMS.html", items_html)
    _write_template(packet_dir / "LABELS_C2_TEMPLATE.csv")
    draw = {
        "seed_c2": SEED_C2,
        "eligible_per_stratum": eligible_counts,
        "drawn_per_stratum": {code: PER_STRATUM for code, _, _ in STRATA},
        "short_strata": [],
        "items": [
            {"item": row["item"], "pack_sha256": _sha256_bytes(payload_text(row["payload"]).encode("utf-8"))}
            for row in sorted(chosen, key=lambda entry: entry["item"])
        ],
    }
    write_text(repo_root / "build" / "spike" / "C2_DRAW.json", json.dumps(draw, indent=2, sort_keys=True) + "\n")
    leak_counts = verify_packet_no_leaks(packet_dir, key_path, chosen)
    zip_path, packet_hash = _write_packet_zip(repo_root, packet_dir)
    zip_relative = zip_path.relative_to(repo_root).as_posix()
    write_text(repo_root / "build" / "spike" / "C2_PACKET.sha256", f"{packet_hash}  {zip_relative}\n")
    # Verify the zipped copy too, without printing its contents.
    with zipfile.ZipFile(zip_path) as archive:
        names = set(archive.namelist())
        if names != set(PACKET_FILES):
            raise C2Error("packet zip contents are invalid")
        if any("minutes" in name.casefold() for name in names):
            raise C2Error("packet zip contains a forbidden time column artifact")
    return {
        "binders_attempted": 20,
        "binders_succeeded": len(manifest_rows),
        "binders_failed": 20 - len(manifest_rows),
        "eligible_per_stratum": eligible_counts,
        "drawn_per_stratum": {code: PER_STRATUM for code, _, _ in STRATA},
        "short_strata": [],
        "packet_built": True,
        "items_sha256": _sha256_bytes(items_html.encode("utf-8")),
        "key_sha256": key_hash,
        "zip_sha256": packet_hash,
        "packet_file_count": leak_counts["packet_files"],
        "key_rows_checked": leak_counts["key_rows_checked"],
    }


def _csv_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames is None:
                raise C2Error("label file header is missing")
            return list(reader.fieldnames), list(reader)
    except (OSError, csv.Error, UnicodeError):
        raise C2Error("label file cannot be read") from None


def validate_label_csv(path: Path, expected_item_ids: Iterable[int] = range(1, 151),
                       allow_blank: bool = False) -> list[dict[str, str]]:
    fields, rows = _csv_rows(path)
    if tuple(fields) != LABEL_FIELDS:
        raise C2Error("label file schema is invalid")
    expected = tuple(expected_item_ids)
    ids: list[int] = []
    for row in rows:
        try:
            ids.append(int(row.get("item", "")))
        except (TypeError, ValueError):
            raise C2Error("label item numbering is invalid") from None
    if len(ids) != len(expected) or len(set(ids)) != len(ids) or tuple(sorted(ids)) != tuple(sorted(expected)):
        raise C2Error("label item set is invalid")
    allowed_status = ("", "ANSWERED", "UNSURE") if allow_blank else ("ANSWERED", "UNSURE")
    for row in rows:
        status = row.get("status", "")
        answer = row.get("answer", "")
        records = row.get("records_used", "")
        note = row.get("note", "")
        if status not in allowed_status:
            raise C2Error("label status is invalid")
        if allow_blank and status == "":
            if any((answer, records, note)):
                raise C2Error("blank template row contains label data")
            continue
        if status == "ANSWERED":
            if not answer.strip() or not records.strip():
                raise C2Error("answered row is incomplete")
            rids = records.split()
            if not rids or any(not re.fullmatch(r"r[1-8]", rid) for rid in rids):
                raise C2Error("record IDs are invalid")
        elif status == "UNSURE":
            if answer.strip() or records.strip():
                raise C2Error("unsure row contains an answer or record IDs")
            if note.split(":", 1)[0].strip() not in UNSURE_CODES:
                raise C2Error("unsure note code is invalid")
    return sorted(rows, key=lambda row: int(row["item"]))


def _csv_projection_hash(rows: list[dict[str, str]], fields: Iterable[str]) -> str:
    projection = [{field: row.get(field, "") for field in fields} for row in rows]
    data = json.dumps(projection, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return _sha256_bytes(data)


def _status_agreement(rows_a: list[dict[str, str]], rows_b: list[dict[str, str]]) -> dict[str, Any]:
    n = len(rows_a)
    if not n:
        return {"n": 0, "status_agreement": None, "answer_agreement_among_both_answered": None,
                "cohen_kappa_status": None, "gwet_ac1_status": None, "pabak_status": None}
    status_same = sum(a["status"] == b["status"] for a, b in zip(rows_a, rows_b))
    both_answered = [(a, b) for a, b in zip(rows_a, rows_b)
                     if a["status"] == "ANSWERED" and b["status"] == "ANSWERED"]
    answer_same = sum(a["answer"] == b["answer"] for a, b in both_answered)
    p_o = status_same / n
    a_answered = sum(row["status"] == "ANSWERED" for row in rows_a) / n
    b_answered = sum(row["status"] == "ANSWERED" for row in rows_b) / n
    p_bar = (a_answered + b_answered) / 2
    p_e_cohen = a_answered * b_answered + (1 - a_answered) * (1 - b_answered)
    p_e_ac1 = 2 * p_bar * (1 - p_bar)
    kappa = None if p_e_cohen == 1 else (p_o - p_e_cohen) / (1 - p_e_cohen)
    ac1 = None if p_e_ac1 == 1 else (p_o - p_e_ac1) / (1 - p_e_ac1)
    return {
        "n": n,
        "status_agreement": p_o,
        "answer_agreement_among_both_answered": (answer_same / len(both_answered)) if both_answered else None,
        "cohen_kappa_status": kappa,
        "gwet_ac1_status": ac1,
        "pabak_status": 2 * p_o - 1,
        "both_answered_n": len(both_answered),
    }


def _handin_receipt_path(receipt_dir: Path, labeler: str) -> Path:
    try:
        return receipt_dir / HANDIN_RECEIPT_FILES[labeler]
    except KeyError:
        raise C2Error("labeler must be SV1 or SV2") from None


def _read_handin_receipt(receipt_dir: Path, labeler: str) -> tuple[dict[str, Any], Path]:
    receipt_path = _handin_receipt_path(receipt_dir, labeler)
    try:
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        raise C2Error(f"{labeler} hand-in receipt is missing or invalid") from None
    if (receipt.get("labeler") != labeler or
            not re.fullmatch(r"[0-9a-f]{64}", str(receipt.get("label_file_sha256", ""))) or
            not isinstance(receipt.get("size_bytes"), int) or receipt["size_bytes"] <= 0):
        raise C2Error(f"{labeler} hand-in receipt is invalid")
    try:
        handed_in_at = datetime.fromisoformat(receipt["handed_in_at_utc"])
    except (KeyError, TypeError, ValueError):
        raise C2Error(f"{labeler} hand-in receipt time is invalid") from None
    if handed_in_at.tzinfo is None or handed_in_at.utcoffset() is None:
        raise C2Error(f"{labeler} hand-in receipt time is invalid")
    return receipt, receipt_path


def handin_label(labeler: str, label_path: Path, receipt_dir: Path,
                 expected_item_ids: Iterable[int] = range(1, 151)) -> dict[str, Any]:
    """Validate a label file and record one immutable, row-free hand-in receipt."""
    if labeler not in HANDIN_RECEIPT_FILES:
        raise C2Error("labeler must be SV1 or SV2")
    receipt_path = _handin_receipt_path(receipt_dir, labeler)
    if receipt_path.exists():
        raise C2Error(f"{labeler} has already handed in a file")
    sv2_path = _handin_receipt_path(receipt_dir, "SV2")
    sv1_receipt: dict[str, Any] | None = None
    if labeler == "SV1":
        if sv2_path.exists():
            raise C2Error("SV1 must hand in before SV2")
    else:
        sv1_receipt, _ = _read_handin_receipt(receipt_dir, "SV1")

    validate_label_csv(label_path, expected_item_ids)
    stat = label_path.stat()
    now = datetime.now(UTC)
    if sv1_receipt is not None:
        sv1_time = datetime.fromisoformat(sv1_receipt["handed_in_at_utc"]).astimezone(UTC)
        if now <= sv1_time:
            raise C2Error("SV2 hand-in time must be after SV1")
    receipt = {
        "labeler": labeler,
        "label_file_sha256": sha256_file(label_path),
        "size_bytes": stat.st_size,
        "handed_in_at_utc": now.isoformat(timespec="microseconds"),
    }
    encoded = (json.dumps(receipt, indent=2, sort_keys=True) + "\n").encode("utf-8")
    receipt_dir.mkdir(parents=True, exist_ok=True)
    try:
        with receipt_path.open("xb") as stream:
            stream.write(encoded)
            stream.flush()
            os.fsync(stream.fileno())
    except FileExistsError:
        raise C2Error(f"{labeler} has already handed in a file") from None
    return {
        "handin_receipt_sha256": _sha256_bytes(encoded),
        "label_file_sha256": receipt["label_file_sha256"],
        "size_bytes": stat.st_size,
        "handed_in_at_utc": receipt["handed_in_at_utc"],
    }


def _verify_handin_files(label_sv1: Path, label_sv2: Path, handin_dir: Path) -> dict[str, Any]:
    sv1, sv1_path = _read_handin_receipt(handin_dir, "SV1")
    sv2, sv2_path = _read_handin_receipt(handin_dir, "SV2")
    sv1_time = datetime.fromisoformat(sv1["handed_in_at_utc"]).astimezone(UTC)
    sv2_time = datetime.fromisoformat(sv2["handed_in_at_utc"]).astimezone(UTC)
    if sv1_time >= sv2_time:
        raise C2Error("SV1 must be handed in before SV2")
    for labeler, path, receipt in (("SV1", label_sv1, sv1), ("SV2", label_sv2, sv2)):
        try:
            size_bytes = path.stat().st_size
        except OSError:
            raise C2Error(f"{labeler} hand-in file is missing") from None
        if size_bytes != receipt["size_bytes"] or sha256_file(path) != receipt["label_file_sha256"]:
            raise C2Error(f"{labeler} hand-in file does not match its receipt")
    return {
        "SV1": {"receipt_sha256": sha256_file(sv1_path), "handed_in_at_utc": sv1["handed_in_at_utc"]},
        "SV2": {"receipt_sha256": sha256_file(sv2_path), "handed_in_at_utc": sv2["handed_in_at_utc"]},
    }


def lock_labels(label_sv1: Path, label_sv2: Path, out_dir: Path,
                expected_item_ids: Iterable[int] = range(1, 151),
                handin_dir: Path | None = None) -> dict[str, Any]:
    receipt_path = out_dir / "C2_LOCK_RECEIPT.json"
    worksheet_path = out_dir / "C2_DISAGREEMENTS.csv"
    if receipt_path.exists() or worksheet_path.exists():
        raise C2Error("C2 label lock already exists")
    if handin_dir is None:
        raise C2Error("hand-in receipts are required before locking")
    handins = _verify_handin_files(label_sv1, label_sv2, handin_dir)
    expected = tuple(expected_item_ids)
    rows_a = validate_label_csv(label_sv1, expected)
    rows_b = validate_label_csv(label_sv2, expected)
    if len(rows_a) != len(rows_b):
        raise C2Error("label files have different item counts")
    out_dir.mkdir(parents=True, exist_ok=True)
    by_b = {row["item"]: row for row in rows_b}
    worksheet_rows = []
    disagreements = 0
    for a in rows_a:
        b = by_b[a["item"]]
        needs_discussion = (a["status"] != b["status"] or
                            (a["status"] == b["status"] == "ANSWERED" and a["answer"] != b["answer"]))
        if needs_discussion:
            disagreements += 1
            final_status, final_answer, reason = "", "", ""
        elif a["status"] == "UNSURE":
            final_status, final_answer, reason = "UNRESOLVED", "", "Both labelers marked UNSURE."
        else:
            final_status, final_answer, reason = "ANSWERED", a["answer"], ""
        worksheet_rows.append({
            "item": a["item"], "status_a": a["status"], "answer_a": a["answer"],
            "records_used_a": a["records_used"], "note_a": a["note"],
            "status_b": b["status"], "answer_b": b["answer"],
            "records_used_b": b["records_used"], "note_b": b["note"],
            "needs_discussion": "yes" if needs_discussion else "no",
            "final_status": final_status, "final_answer": final_answer, "reason": reason,
        })
    _write_csv(worksheet_path, WORKSHEET_FIELDS, worksheet_rows)
    immutable_fields = tuple(field for field in WORKSHEET_FIELDS if field not in ("final_status", "final_answer", "reason"))
    agreement = _status_agreement(rows_a, rows_b)
    receipt = {
        "locked_at_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        "label_files": {
            "SV1": {"sha256": sha256_file(label_sv1), "size_bytes": label_sv1.stat().st_size,
                    "modified_at_utc": datetime.fromtimestamp(label_sv1.stat().st_mtime, UTC).isoformat(timespec="seconds")},
            "SV2": {"sha256": sha256_file(label_sv2), "size_bytes": label_sv2.stat().st_size,
                    "modified_at_utc": datetime.fromtimestamp(label_sv2.stat().st_mtime, UTC).isoformat(timespec="seconds")},
        },
        "hand_in_receipts": handins,
        "item_count": len(rows_a),
        "disagreement_count": disagreements,
        "worksheet_locked_projection_sha256": _csv_projection_hash(worksheet_rows, immutable_fields),
        "agreement": agreement,
    }
    write_text(receipt_path, json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    return {"item_count": len(rows_a), "disagreement_count": disagreements,
            "sv1_handin_receipt_sha256": handins["SV1"]["receipt_sha256"],
            "sv2_handin_receipt_sha256": handins["SV2"]["receipt_sha256"],
            "receipt_sha256": sha256_file(receipt_path), "worksheet_sha256": sha256_file(worksheet_path)}


def _read_worksheet(path: Path) -> list[dict[str, str]]:
    fields, rows = _csv_rows(path)
    if tuple(fields) != WORKSHEET_FIELDS:
        raise C2Error("reconciliation worksheet schema is invalid")
    return rows


def reconcile(worksheet: Path, receipt_path: Path, output_path: Path,
              expected_item_ids: Iterable[int] = range(1, 151)) -> dict[str, Any]:
    try:
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        raise C2Error("C2 lock receipt is missing or invalid") from None
    rows = _read_worksheet(worksheet)
    expected = tuple(expected_item_ids)
    ids = [int(row.get("item", "")) for row in rows]
    if len(rows) != len(expected) or len(set(ids)) != len(ids) or tuple(sorted(ids)) != tuple(sorted(expected)):
        raise C2Error("reconciliation item set is invalid")
    immutable_fields = tuple(field for field in WORKSHEET_FIELDS if field not in ("final_status", "final_answer", "reason"))
    if _csv_projection_hash(rows, immutable_fields) != receipt.get("worksheet_locked_projection_sha256"):
        raise C2Error("a locked label field was edited")
    for row in rows:
        needs = row["needs_discussion"] == "yes"
        if row["needs_discussion"] not in ("yes", "no"):
            raise C2Error("discussion marker is invalid")
        status, answer, reason = row["final_status"], row["final_answer"], row["reason"]
        if not needs:
            if row["status_a"] == "UNSURE" and (status != "UNRESOLVED" or answer):
                raise C2Error("a dual-UNSURE row was edited")
            if row["status_a"] == "ANSWERED" and (status != "ANSWERED" or answer != row["answer_a"]):
                raise C2Error("an agreed row was edited")
            continue
        if status not in STATUS_VALUES or not reason.strip():
            raise C2Error("a disagreement is unresolved or missing a reason")
        if status == "ANSWERED" and not answer.strip():
            raise C2Error("a reconciled answer is empty")
        if status in ("UNSURE", "UNRESOLVED") and answer.strip():
            raise C2Error("a non-answer status contains an answer")
        if status == "UNSURE" and reason.split(":", 1)[0].strip() not in UNSURE_CODES:
            raise C2Error("a reconciled unsure note code is invalid")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    _write_csv(output_path, WORKSHEET_FIELDS, rows)
    return {"item_count": len(rows), "reconciled_sha256": sha256_file(output_path)}


def _normalise_decimal(text: str) -> Decimal | None:
    clean = re.sub(r"[$€£¥₫,\s]", "", str(text)).strip()
    if not clean:
        return None
    try:
        return Decimal(clean)
    except InvalidOperation:
        return None


def _binomial_probability(n: int, k: int, p: float) -> float:
    return math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k))


def clopper_pearson(successes: int, trials: int, alpha: float = 0.05) -> tuple[float, float]:
    """Two-sided exact binomial interval, using monotone binomial-tail bisection."""
    if trials < 0 or successes < 0 or successes > trials or not 0 < alpha < 1:
        raise ValueError("invalid binomial interval inputs")
    if trials == 0:
        return (math.nan, math.nan)
    tail = alpha / 2
    if successes == 0:
        lower = 0.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = (lo + hi) / 2
            prob = sum(_binomial_probability(trials, k, mid) for k in range(successes, trials + 1))
            if prob < tail:
                lo = mid
            else:
                hi = mid
        lower = (lo + hi) / 2
    if successes == trials:
        upper = 1.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(80):
            mid = (lo + hi) / 2
            prob = sum(_binomial_probability(trials, k, mid) for k in range(0, successes + 1))
            if prob > tail:
                lo = mid
            else:
                hi = mid
        upper = (lo + hi) / 2
    return lower, upper


def _read_reconciled(path: Path, expected_item_ids: Iterable[int]) -> list[dict[str, str]]:
    rows = _read_worksheet(path)
    expected = tuple(expected_item_ids)
    ids = [int(row.get("item", "")) for row in rows]
    if len(rows) != len(expected) or len(set(ids)) != len(ids) or tuple(sorted(ids)) != tuple(sorted(expected)):
        raise C2Error("reconciled file item set is invalid")
    return sorted(rows, key=lambda row: int(row["item"]))


def _records_used_match(value: str, true_ids: str) -> bool:
    return set(value.split()) == set(true_ids.split())


def score_reconciled(reconciled_rows: list[dict[str, str]], key_rows: list[dict[str, str]],
                     agreement: dict[str, Any] | None = None) -> tuple[str, dict[str, Any]]:
    by_item = {int(row["item"]): row for row in reconciled_rows}
    if len(by_item) != len(reconciled_rows) or set(by_item) != {int(row["item"]) for row in key_rows}:
        raise C2Error("reconciled file and key item sets differ")
    summary: dict[str, dict[str, Any]] = {}
    split: dict[tuple[str, str], dict[str, Any]] = {}
    unsure_codes = Counter()
    unresolved_by_stratum = Counter()
    records_a = Counter()
    records_b = Counter()
    for code, _, _ in STRATA:
        summary[code] = {"n": 0, "confirmed": 0, "wrong": 0, "unsure": 0}
    for key in key_rows:
        item = int(key["item"])
        row = by_item[item]
        code = key["stratum"]
        tag = key["tag"]
        if code not in summary or tag not in TAG_VALUES:
            raise C2Error("sealed key strata or tags are invalid")
        total = summary[code]
        total["n"] += 1
        part = split.setdefault((code, tag), {"n": 0, "confirmed": 0})
        part["n"] += 1
        status = row["final_status"]
        answer = row["final_answer"]
        answer_value = _normalise_decimal(answer)
        gold_value = _normalise_decimal(key["gold_value"])
        matched = status == "ANSWERED" and answer_value is not None and gold_value is not None and answer_value == gold_value
        if matched:
            total["confirmed"] += 1
            part["confirmed"] += 1
        elif status == "ANSWERED":
            total["wrong"] += 1
        elif status == "UNSURE":
            total["unsure"] += 1
            code_note = row["reason"].split(":", 1)[0].strip()
            unsure_codes[(code, code_note)] += 1
        else:
            unresolved_by_stratum[code] += 1
        records_a[(code, tag)] += _records_used_match(row["records_used_a"], key["true_record_ids"])
        records_b[(code, tag)] += _records_used_match(row["records_used_b"], key["true_record_ids"])
    lines = ["# C2 solvability audit", "", "Scoring uses exact decimal equality after removing currency symbols, thousands separators and surrounding spaces.",
             "A stratum passes at 27 or more confirmed items out of 30. The intervals below are two-sided exact 95% Clopper–Pearson intervals.", "",
             "## Full-stratum results", "", "| Stratum | Confirmed | Result | Exact 95% interval | Wrong answers | UNSURE | UNRESOLVED |",
             "|---|---:|---|---|---:|---:|---:|"]
    for code, _, _ in STRATA:
        item = summary[code]
        lower, upper = clopper_pearson(item["confirmed"], item["n"])
        interval = "n/a" if item["n"] == 0 else f"[{lower:.3f}, {upper:.3f}]"
        result = "PASS" if item["n"] == PER_STRATUM and item["confirmed"] >= 27 else "FAIL"
        lines.append(f"| {code} | {item['confirmed']}/{item['n']} | {result} | {interval} | {item['wrong']} | {item['unsure']} | {unresolved_by_stratum[code]} |")
    lines += ["", "## PRIMARY and CR06_ONLY descriptive split (same as the family split (A-2))", "", "| Stratum | Tag | Confirmed | Items | Records-used exact match, SV1 | Records-used exact match, SV2 |",
              "|---|---|---:|---:|---:|---:|"]
    for code, _, _ in STRATA:
        for tag in TAG_VALUES:
            item = split.get((code, tag), {"n": 0, "confirmed": 0})
            lines.append(f"| {code} | {tag} | {item['confirmed']} | {item['n']} | {records_a[(code, tag)]}/{item['n']} | {records_b[(code, tag)]}/{item['n']} |")
    lines += ["", "## UNSURE codes", "", "| Stratum | Code | Count |", "|---|---|---:|"]
    for code, _, _ in STRATA:
        for unsure_code in UNSURE_CODES:
            count = unsure_codes[(code, unsure_code)]
            if count:
                lines.append(f"| {code} | {unsure_code} | {count} |")
    lines += ["", "Records-used matches are descriptive and do not change confirmation.", ""]
    if agreement:
        lines += ["## Agreement before reconciliation", "", "| Measure | Value |", "|---|---:|"]
        for name, label in (("status_agreement", "Raw status agreement"),
                            ("answer_agreement_among_both_answered", "Raw answer agreement among jointly answered items"),
                            ("cohen_kappa_status", "Cohen’s κ on status"),
                            ("gwet_ac1_status", "Gwet’s AC1 on status"),
                            ("pabak_status", "PABAK on status")):
            value = agreement.get(name)
            text_value = "n/a" if value is None else f"{value:.3f}"
            lines.append(f"| {label} | {text_value} |")
        lines.append("")
    report = "\n".join(lines)
    return report, {"strata": summary, "split": split, "unsure_codes": unsure_codes}


def score(reconciled_path: Path, key_path: Path, report_path: Path,
          receipt_path: Path | None = None, expected_item_ids: Iterable[int] = range(1, 151)) -> dict[str, Any]:
    """Read reconciliation first; only then open the sealed key and write aggregates."""
    if not reconciled_path.is_file():
        raise C2Error("reconciled file is required before scoring")
    reconciled_rows = _read_reconciled(reconciled_path, expected_item_ids)
    # The key is deliberately opened only after the reconciled file was found and validated.
    key_rows = _read_key(key_path)
    if len(key_rows) != len(reconciled_rows):
        raise C2Error("reconciled file and key counts differ")
    agreement = None
    if receipt_path is not None and receipt_path.is_file():
        try:
            agreement = json.loads(receipt_path.read_text(encoding="utf-8")).get("agreement")
        except (OSError, json.JSONDecodeError):
            raise C2Error("C2 lock receipt is invalid") from None
    report, stats = score_reconciled(reconciled_rows, key_rows, agreement)
    write_text(report_path, report)
    return {"item_count": len(key_rows), "report_sha256": sha256_file(report_path),
            "stratum_count": len(stats["strata"])}


def _summary_text(summary: dict[str, Any]) -> str:
    fields = [f"binders_attempted={summary.get('attempted', summary.get('binders_attempted', 0))}",
              f"binders_succeeded={summary.get('succeeded', summary.get('binders_succeeded', 0))}",
              f"binders_failed={summary.get('failed', summary.get('binders_failed', 0))}"]
    eligible = summary.get("eligible_per_stratum")
    drawn = summary.get("drawn_per_stratum")
    if eligible is not None:
        fields.append("eligible_per_stratum=" + json.dumps(eligible, sort_keys=True))
    if drawn is not None:
        fields.append("drawn_per_stratum=" + json.dumps(drawn, sort_keys=True))
    if "short_strata" in summary:
        fields.append("short_strata_count=" + str(len(summary["short_strata"])))
    if "requires_amendment_before_top_up" in summary:
        fields.append("requires_amendment_before_top_up=" + str(summary["requires_amendment_before_top_up"]))
    if "packet_built" in summary:
        fields.append("packet_built=" + str(summary["packet_built"]))
    for key in ("items_sha256", "key_sha256", "zip_sha256", "receipt_sha256", "worksheet_sha256",
                "reconciled_sha256", "report_sha256", "handin_receipt_sha256", "label_file_sha256",
                "sv1_handin_receipt_sha256", "sv2_handin_receipt_sha256"):
        if key in summary:
            fields.append(f"{key}={summary[key]}")
    for key in ("size_bytes", "handed_in_at_utc"):
        if key in summary:
            fields.append(f"{key}={summary[key]}")
    if "failure_classes" in summary:
        fields.append("failure_class_counts=" + json.dumps(summary["failure_classes"], sort_keys=True))
    if "disagreement_count" in summary:
        fields.append(f"disagreement_count={summary['disagreement_count']}")
    for key in ("item_count", "packet_file_count", "key_rows_checked", "stratum_count"):
        if key in summary:
            fields.append(f"{key}={summary[key]}")
    return "\n".join(fields)


def _main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("action", choices=("generate", "build", "handin", "lock", "reconcile", "score"))
    parser.add_argument("label_file", nargs="?", type=Path)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--labeler", choices=("SV1", "SV2"))
    parser.add_argument("--handin-dir", type=Path)
    parser.add_argument("--label-sv1", "--label-a", dest="label_sv1", type=Path)
    parser.add_argument("--label-sv2", "--label-b", dest="label_sv2", type=Path)
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--worksheet", type=Path)
    parser.add_argument("--receipt", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--reconciled", type=Path)
    parser.add_argument("--key", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)
    root = args.repo_root.resolve()
    if args.action == "generate":
        result = generate_binders(root)
        print(_summary_text(result), flush=True)
        return 1 if result["failed"] else 0
    if args.action == "build":
        result = build_packet(root)
        print(_summary_text(result), flush=True)
        return 0 if result.get("packet_built") else 2
    if args.action == "handin":
        if not args.labeler or not args.label_file:
            parser.error("handin requires --labeler and a label CSV path")
        handin_dir = args.handin_dir or root / "private" / "c2" / "handins"
        result = handin_label(args.labeler, args.label_file, handin_dir)
        print(_summary_text(result), flush=True)
        return 0
    if args.action == "lock":
        if not args.label_sv1 or not args.label_sv2 or not args.out_dir:
            parser.error("lock requires --label-sv1, --label-sv2 and --out-dir")
        handin_dir = args.handin_dir or root / "private" / "c2" / "handins"
        result = lock_labels(args.label_sv1, args.label_sv2, args.out_dir, handin_dir=handin_dir)
        print(_summary_text(result), flush=True)
        return 0
    if args.action == "reconcile":
        if not args.worksheet or not args.receipt or not args.output:
            parser.error("reconcile requires --worksheet, --receipt and --output")
        result = reconcile(args.worksheet, args.receipt, args.output)
        print(_summary_text(result), flush=True)
        return 0
    if not args.reconciled or not args.key or not args.report:
        parser.error("score requires --reconciled, --key and --report")
    result = score(args.reconciled, args.key, args.report, args.receipt)
    print(_summary_text(result), flush=True)
    return 0


def main() -> None:
    try:
        code = _main()
    except C2Error as error:
        # Only our fixed, non-answer-bearing messages reach the terminal.
        print(f"C2_ERROR: {error}", file=sys.stderr, flush=True)
        raise SystemExit(2) from None
    except Exception as error:
        # Avoid default tracebacks: an unexpected library error could carry a field value.
        print(f"C2_ERROR: {type(error).__name__}", file=sys.stderr, flush=True)
        raise SystemExit(2) from None
    raise SystemExit(code)


if __name__ == "__main__":
    main()
