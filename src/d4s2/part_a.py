"""Semantic equivalence checks and the 20-binder Part A DEV run."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import time
from datetime import date, datetime
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from financial_audit_bench.synthetic_binders.models import SyntheticBinderConfig
from openpyxl import load_workbook

from d4s2.gen_keep import run_synthetic_binder_keep

INDUSTRIES = ("manufacturing", "staffing_services")
DEV_SEEDS = tuple(range(7_100_010, 7_100_020))
AUDITOR_ROOTS = ("pbc_package", "direct_to_auditor", "planning")
MANIFEST_FIELDS = (
    "seed",
    "industry",
    "run_id",
    "world_sha256",
    "pbc_file_map_sha256",
    "planning_inputs_sha256",
    "retained_tree_sha256",
    "seconds",
    "artifact_count",
)
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_tree(root: Path) -> str:
    digest = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(bytes.fromhex(sha256_file(path)))
    return digest.hexdigest()


def _value(value: Any) -> Any:
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    return value


def _xlsx_snapshot(path: Path) -> tuple[Any, ...]:
    workbook = load_workbook(path, read_only=True, data_only=False, keep_links=False)
    try:
        sheets = []
        for sheet in workbook.worksheets:
            cells = tuple(
                (cell.coordinate, cell.data_type, _value(cell.value))
                for row in sheet.iter_rows()
                for cell in row
                if cell.value is not None
            )
            sheets.append((sheet.title, sheet.max_row, sheet.max_column, cells))
        return tuple(sheets)
    finally:
        workbook.close()


def _word_text(element: ET.Element) -> str:
    return "".join(node.text or "" for node in element.iter(f"{WORD}t"))


def _docx_snapshot(path: Path) -> tuple[Any, ...]:
    with ZipFile(path) as archive:
        document = ET.fromstring(archive.read("word/document.xml"))
    body = document.find(f"{WORD}body")
    if body is None:
        raise ValueError(f"Word document has no body: {path}")
    items = []
    for child in body:
        if child.tag == f"{WORD}p":
            items.append(("paragraph", _word_text(child)))
        elif child.tag == f"{WORD}tbl":
            rows = tuple(
                tuple(_word_text(cell) for cell in row.findall(f"{WORD}tc"))
                for row in child.findall(f"{WORD}tr")
            )
            items.append(("table", rows))
    return tuple(items)


def _artifact_snapshot(path: Path) -> Any:
    suffix = path.suffix.lower()
    if suffix in {".xlsx", ".xlsm"}:
        return _xlsx_snapshot(path)
    if suffix == ".docx":
        return _docx_snapshot(path)
    if suffix == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            return tuple(tuple(row) for row in csv.reader(stream))
    if suffix == ".txt":
        return path.read_text(encoding="utf-8-sig")
    raise ValueError(f"no semantic comparator for delivered artifact: {path}")


def compare_delivered_binders(stock: Path, kept: Path) -> None:
    """Require identical file lists and visible values; ignore archive timestamps."""
    stock_paths = {p.relative_to(stock).as_posix() for p in stock.rglob("*") if p.is_file()}
    kept_paths = {p.relative_to(kept).as_posix() for p in kept.rglob("*") if p.is_file()}
    if stock_paths != kept_paths:
        raise AssertionError(
            f"delivered file list differs; stock-only={sorted(stock_paths - kept_paths)}, "
            f"wrapper-only={sorted(kept_paths - stock_paths)}"
        )
    stock_manifest = json.loads((stock / "generation_manifest.json").read_text())
    kept_manifest = json.loads((kept / "generation_manifest.json").read_text())
    for field in ("run_id", "business_type", "seed", "validation_status"):
        if stock_manifest[field] != kept_manifest[field]:
            raise AssertionError(f"generation manifest differs at {field}")
    stock_artifacts = {item["path"] for item in stock_manifest["artifacts"]}
    kept_artifacts = {item["path"] for item in kept_manifest["artifacts"]}
    if stock_artifacts != kept_artifacts:
        raise AssertionError("generation manifest artifact lists differ")
    for relative in sorted(stock_artifacts):
        if Path(relative).parts[0] not in AUDITOR_ROOTS:
            raise AssertionError(f"unexpected auditor artifact root: {relative}")
        if _artifact_snapshot(stock / relative) != _artifact_snapshot(kept / relative):
            raise AssertionError(f"delivered artifact values differ: {relative}")


def _manifest_row(repo_root: Path, industry: str, seed: int, seconds: float) -> dict[str, str]:
    retained = repo_root / "private" / f"{industry}_{seed}"
    binder = repo_root / "spike_out" / "dev" / f"{industry}_{seed}"
    generation = json.loads((binder / "generation_manifest.json").read_text())
    return {
        "seed": str(seed),
        "industry": industry,
        "run_id": generation["run_id"],
        "world_sha256": sha256_file(retained / "sampled_world" / "sampled_world.json"),
        "pbc_file_map_sha256": sha256_file(retained / "sampled_world" / "pbc_file_map.json"),
        "planning_inputs_sha256": sha256_file(
            retained / "planning" / "Financial Audit Planning Inputs.json"
        ),
        "retained_tree_sha256": sha256_tree(retained),
        "seconds": f"{seconds:.3f}",
        "artifact_count": str(len(generation["artifacts"])),
    }


def _write_manifest(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".csv.tmp")
    with temporary.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=MANIFEST_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    os.replace(temporary, path)


def run_dev(repo_root: Path, manifest_path: Path | None = None) -> None:
    """Generate 10 binders per industry, safely resuming verified prior rows.

    ``manifest_path`` (builder addition) lets a re-run write its own manifest, so the
    committed ``WORLD_MANIFEST_DEV.csv`` can be compared against a fresh run.
    """
    if manifest_path is None:
        manifest_path = repo_root / "build" / "spike" / "WORLD_MANIFEST_DEV.csv"
    previous: dict[tuple[str, str], dict[str, str]] = {}
    if manifest_path.exists():
        with manifest_path.open("r", encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream):
                key = (row["industry"], row["seed"])
                if key in previous:
                    raise ValueError(f"duplicate manifest row: {key}")
                previous[key] = row

    rows = []
    for industry in INDUSTRIES:
        for seed in DEV_SEEDS:
            key = (industry, str(seed))
            run_id = f"pgen1-{industry}-{seed}"
            binder = repo_root / "spike_out" / "dev" / f"{industry}_{seed}"
            retained = repo_root / "private" / f"{industry}_{seed}"
            if key in previous:
                row = _manifest_row(repo_root, industry, seed, float(previous[key]["seconds"]))
                if row != previous[key]:
                    raise AssertionError(f"existing DEV binder or private world changed: {key}")
                rows.append(row)
                print(f"verified existing {industry} {seed}", flush=True)
                continue
            if binder.exists() or retained.exists():
                raise FileExistsError(f"unrecorded binder/private world exists for {key}")
            started = time.perf_counter()
            run_synthetic_binder_keep(
                SyntheticBinderConfig(industry, seed, binder, run_id=run_id),
                repo_root / "private",
            )
            elapsed = time.perf_counter() - started
            row = _manifest_row(repo_root, industry, seed, elapsed)
            rows.append(row)
            _write_manifest(manifest_path, rows)
            print(f"generated {industry} {seed} in {elapsed:.3f}s", flush=True)
    if len(rows) != 20:
        raise AssertionError("expected exactly 20 DEV binders")
    _write_manifest(manifest_path, rows)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root", type=Path, default=Path(__file__).resolve().parents[2]
    )
    parser.add_argument(
        "--manifest", type=Path, default=None,
        help="write/verify this manifest instead of build/spike/WORLD_MANIFEST_DEV.csv",
    )
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()
    if not (repo_root / "handoff_spike" / "README_PAI.md").is_file():
        raise ValueError(f"not the spike repository root: {repo_root}")
    run_dev(repo_root, args.manifest.resolve() if args.manifest else None)


if __name__ == "__main__":
    main()
