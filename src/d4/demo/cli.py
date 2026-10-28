"""Fixture-only ASK/VERIFY demo; no API client or experiment data is loaded."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from io import StringIO
import json
import os
from pathlib import Path
import re
import sys
from uuid import uuid4

from d4.arms.eir import run_eir
from d4.common import sha256, write_json
from d4.extract.index import extract_files
from d4.extract.normalize import text
from d4.llm.mock import MockLLM
from d4.workbook.io import Recalculator


REPO = Path(__file__).resolve().parents[3]
FIXTURES = REPO / "tests" / "fixtures"
RUNS = REPO / "runs" / "demo"
SOFFICE = REPO / "build" / "tooling" / "lo747" / "LibreOffice" / "program" / "soffice.com"
TASK_ID = "manufacturing_v1_01_pai_demo"
DEMO_EVIDENCE = Path(__file__).with_name("fixtures") / "pai_evidence.txt"
SOURCES = (FIXTURES / "source.xlsx", DEMO_EVIDENCE)
TEMPLATE = FIXTURES / "pairs" / "template.xlsx"
W0 = FIXTURES / "pairs" / "base.xlsx"
FRESH = FIXTURES / "pairs" / "fresh.xlsx"
STOPWORDS = {"a", "an", "about", "and", "are", "for", "from", "in", "is", "me", "of", "on", "show", "the", "what", "where", "which"}


def _fixture_index():
    index = extract_files(SOURCES, REPO)
    if index.failures:
        raise RuntimeError(f"Fixture extraction failed: {index.failures}")
    return index


class FixtureSupportMock(MockLLM):
    """Canned support for exactly the synthetic Cash 15 / Total 35 fixture."""

    CITATIONS = [
        {"file": "src/d4/demo/fixtures/pai_evidence.txt", "page_or_sheet": "1",
         "cell_or_line": "2", "quote": "Cash 2024 15"},
        {"file": "src/d4/demo/fixtures/pai_evidence.txt", "page_or_sheet": "1",
         "cell_or_line": "3", "quote": "Total 2024 35"},
    ]
    EXPECTED = {"Work!B2": "15", "Work!B4": "35"}

    def adjudicate(self, blocks_text, task_context):
        self._record("adjudication", {"blocks": blocks_text, "context": task_context})
        decisions = []
        for block in blocks_text:
            choices = ("A", "B")
            matched = [choice for choice in choices if
                       {cell["location"]: cell["value"] for cell in block[choice]} == self.EXPECTED]
            if len(matched) != 1:
                raise ValueError("DEMO_FIXTURE_NOT_RECOGNIZED")
            choice = matched[0]
            decisions.append({
                "block_id": block["block_id"], "forced_choice": choice,
                "verdict": f"{choice}_SUPPORTED", "evidence_level": "STRONG",
                "self_confidence": "HIGH", "evidence_type": "VALUE",
                "citations": [dict(citation) for citation in self.CITATIONS],
            })
        return decisions


def ask(question: str, limit: int = 5, out=None) -> int:
    """Show addressable source excerpts; do not infer an answer."""
    out = out or sys.stdout
    tokens = [token for token in re.findall(r"[\w]+", text(question)) if token not in STOPWORDS]
    if not tokens:
        raise ValueError("ASK needs a source term, such as 'Cash 2024'.")
    matches = []
    for record in _fixture_index().records:
        value = text(record.value)
        context = text(" ".join((record.row_context, record.column_header, record.title_block)))
        score = sum(3 if token in value else 1 if token in context else 0 for token in tokens)
        if score:
            matches.append((score, record))
    matches.sort(key=lambda item: (-item[0], item[1].file, item[1].page_or_sheet, item[1].cell_or_line))
    print("ASK - source excerpts from synthetic fixtures; no inferred answer", file=out)
    if not matches:
        print("No matching source text found.", file=out)
        return 0
    for _, record in matches[:limit]:
        excerpt = " ".join(record.value.split())
        print(f"{record.file} | {record.page_or_sheet} | {record.cell_or_line} | {excerpt[:240]}", file=out)
    return 0


def _run_path(value: str | None, *, must_exist: bool) -> Path:
    if value is None:
        name = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ") + "-" + uuid4().hex[:8]
        candidate = RUNS / name
    else:
        candidate = Path(value)
        if not candidate.is_absolute():
            candidate = REPO / candidate
    candidate = candidate.resolve()
    if not candidate.is_relative_to(RUNS.resolve()):
        raise ValueError(f"Demo runs must be inside {RUNS}")
    if must_exist and not candidate.is_dir():
        raise ValueError(f"Demo run does not exist: {candidate}")
    if not must_exist and candidate.exists():
        raise ValueError(f"Use a new output directory: {candidate}")
    return candidate


def _show_blocks(report: dict, out) -> None:
    blocks = {block.id: block for block in report.get("blocks", [])}
    decisions = report.get("decisions", [])
    if not decisions:
        print("No block decisions were produced.", file=out)
    for row in decisions:
        print(f"\nBlock {row['block_id']}: {row['decision']}", file=out)
        block = blocks.get(row["block_id"])
        if block is not None:
            for change in block.changes:
                location = f"{change.sheet}!{change.base_cell or change.fresh_cell}"
                kept = change.fresh_value if row["decision"] == "REPAIR" else change.base_value
                print(f"  {location}: before={change.base_value!r}; fresh candidate={change.fresh_value!r}; result={kept!r}", file=out)
        for citation in row.get("citations", []):
            print("  Cited source: " + " | ".join(str(citation.get(key, "")) for key in
                  ("file", "page_or_sheet", "cell_or_line", "quote")), file=out)
        if not row.get("citations"):
            print("  Cited source: none (mock supplied no supporting citation)", file=out)
        if row.get("reason"):
            print(f"  Reason: {row['reason']}", file=out)


def verify(output_dir: str | None = None, soffice: str | None = None,
           mock_mode: str = "supported", out=None) -> int:
    """Run EIR on synthetic fixtures with canned decisions and preserve W0."""
    out = out or sys.stdout
    destination = _run_path(output_dir, must_exist=False)
    runtime = Path(soffice).resolve() if soffice else SOFFICE
    if not runtime.is_file():
        raise ValueError(f"LibreOffice runtime not found: {runtime}")
    before = sha256(W0)
    index = _fixture_index()
    destination.mkdir(parents=True)
    if mock_mode not in ("supported", "abstain"):
        raise ValueError("Unknown mock mode")
    mock = FixtureSupportMock() if mock_mode == "supported" else MockLLM(mode="abstain")
    recalculator = Recalculator(runtime, cache_dir=RUNS / "recalc_cache")
    report = run_eir(TASK_ID, TEMPLATE, W0, FRESH, index, mock, recalculator, destination)
    after = sha256(W0)
    write_json(destination / "mock_calls.json", mock.calls)
    write_json(destination / "demo_run.json", {
        "kind": "SYNTHETIC_MOCK_DEMO",
        "task_id": TASK_ID,
        "source_files": [str(path.relative_to(REPO)) for path in SOURCES],
        "w0_sha256_before": before,
        "w0_sha256_after": after,
        "w0_unchanged": before == after,
        "decision_log_sha256": sha256(destination / "decisions.json"),
        "output_sha256": sha256(destination / "workbook.xlsx"),
        "mock_mode": mock_mode,
    })
    (destination / "approval_log.jsonl").touch(exist_ok=False)
    summary = StringIO()
    print(f"VERIFY - synthetic fixtures, {mock_mode} mock, no API call", file=summary)
    print("Canned evidence is a demonstration, not a measured model result.", file=summary)
    print(f"Task: {TASK_ID} | status: {report['status']} | label: {report['label']}", file=summary)
    _show_blocks(report, summary)
    print(f"\nNew output workbook: {destination / 'workbook.xlsx'}", file=summary)
    print(f"Decision log: {destination / 'decisions.json'}", file=summary)
    print(f"Approval log: {destination / 'approval_log.jsonl'}", file=summary)
    print(f"Original W0 unchanged: {before == after}", file=summary)
    (destination / "summary.txt").write_text(summary.getvalue(), encoding="utf-8")
    print(summary.getvalue(), end="", file=out)
    print(f"Readable summary: {destination / 'summary.txt'}", file=out)
    if before != after:
        raise RuntimeError("W0 hash changed during demo verification")
    return 0 if report["status"] == "OK" else 2


def review(run_dir: str, actor: str, action: str, note: str = "", out=None) -> int:
    """Append a human review action after checking the recorded output hashes."""
    out = out or sys.stdout
    destination = _run_path(run_dir, must_exist=True)
    if not actor.strip():
        raise ValueError("Reviewer name cannot be empty")
    if action not in ("approve", "reject", "escalate"):
        raise ValueError("Unknown review action")
    metadata = json.loads((destination / "demo_run.json").read_text(encoding="utf-8"))
    report = json.loads((destination / "decisions.json").read_text(encoding="utf-8"))
    workbook = destination / "workbook.xlsx"
    if metadata.get("kind") != "SYNTHETIC_MOCK_DEMO" or not metadata.get("w0_unchanged"):
        raise ValueError("Run metadata does not confirm an unchanged W0")
    if metadata["decision_log_sha256"] != sha256(destination / "decisions.json"):
        raise ValueError("Decision log hash differs from the recorded run")
    recorded_base = report.get("base_hash", report.get("metric_reference_hash"))
    if metadata["task_id"] != report["task_id"] or metadata["w0_sha256_before"] != recorded_base:
        raise ValueError("Decision log provenance differs from the recorded run")
    if metadata["output_sha256"] != sha256(workbook) or report["output_hash"] != sha256(workbook):
        raise ValueError("Output workbook hash differs from the recorded run")
    if action == "approve" and (report["status"] != "OK" or report["label"] == "ESCALATE"):
        raise ValueError("An escalated or failed run cannot be approved")
    event = {
        "time_utc": datetime.now(timezone.utc).isoformat(),
        "actor": actor.strip(),
        "action": action,
        "note": note.strip(),
        "task_id": report["task_id"],
        "label": report["label"],
        "decision_log_sha256": sha256(destination / "decisions.json"),
        "demo_run_sha256": sha256(destination / "demo_run.json"),
        "output_sha256": sha256(workbook),
    }
    with (destination / "approval_log.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, sort_keys=True, ensure_ascii=False) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    print(f"Recorded {action} by {actor.strip()} in {destination / 'approval_log.jsonl'}", file=out)
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Pai's synthetic ASK/VERIFY mock demo")
    commands = parser.add_subparsers(dest="command", required=True)
    ask_parser = commands.add_parser("ask", help="Find cited excerpts in the synthetic source files")
    ask_parser.add_argument("question")
    ask_parser.add_argument("--limit", type=int, default=5)
    verify_parser = commands.add_parser("verify", help="Run the mock EIR pipeline on synthetic workbooks")
    verify_parser.add_argument("--output-dir", help="New directory under runs/demo/")
    verify_parser.add_argument("--soffice", help="LibreOffice soffice.com path")
    verify_parser.add_argument("--mock-mode", choices=("supported", "abstain"), default="supported",
                               help="Canned support for a repair, or abstaining mock")
    review_parser = commands.add_parser("review", help="Record a human action for a saved demo run")
    review_parser.add_argument("--run-dir", required=True)
    review_parser.add_argument("--actor", required=True)
    review_parser.add_argument("--action", required=True, choices=("approve", "reject", "escalate"))
    review_parser.add_argument("--note", default="")
    args = parser.parse_args(argv)
    try:
        if args.command == "ask":
            if not 1 <= args.limit <= 20:
                raise ValueError("--limit must be between 1 and 20")
            return ask(args.question, args.limit)
        if args.command == "verify":
            return verify(args.output_dir, args.soffice, args.mock_mode)
        return review(args.run_dir, args.actor, args.action, args.note)
    except (ValueError, RuntimeError, OSError, KeyError, json.JSONDecodeError) as exc:
        print(f"Demo stopped: {exc}", file=sys.stderr)
        return 2
