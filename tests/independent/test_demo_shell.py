"""End-to-end checks for the synthetic ASK/VERIFY partner demo."""

from io import StringIO
import json
from uuid import uuid4

from openpyxl import load_workbook
import pytest

from d4.common import sha256
from d4.demo import cli


def test_ask_returns_addressed_source_excerpt_without_inventing_an_answer():
    output = StringIO()
    assert cli.ask("What is Cash 2024?", out=output) == 0
    rendered = output.getvalue()
    assert "source excerpts" in rendered
    assert "src/d4/demo/fixtures/pai_evidence.txt | 1 | 2 | Cash 2024 15" in rendered
    assert "no inferred answer" in rendered


def test_verify_keeps_w0_and_requires_hash_checked_review(monkeypatch):
    if not cli.SOFFICE.is_file():
        pytest.skip("Recorded LibreOffice runtime unavailable")
    # LibreOffice on Windows sometimes returns no output workbook under the long
    # nested paths pytest uses for tmp_path; keep its profile in short ignored runs/.
    run_root = (cli.REPO / "runs" / "demo_test_runs").resolve()
    run_root.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(cli, "RUNS", run_root)
    output_dir = run_root / f"synthetic-{uuid4().hex[:10]}"
    original_hash = sha256(cli.W0)
    output = StringIO()

    assert cli.verify(str(output_dir), mock_mode="supported", out=output) == 0
    assert sha256(cli.W0) == original_hash
    report = json.loads((output_dir / "decisions.json").read_text(encoding="utf-8"))
    assert report["status"] == "OK"
    assert report["label"] == "REPAIR"
    assert report["decisions"][0]["decision"] == "REPAIR"
    assert report["decisions"][0]["citations"]
    workbook = load_workbook(output_dir / "workbook.xlsx", data_only=True)
    try:
        assert workbook["Work"]["B2"].value == 15
        assert workbook["Work"]["B4"].value == 35
    finally:
        workbook.close()
    summary = (output_dir / "summary.txt").read_text(encoding="utf-8")
    assert "Work!B2: before=10; fresh candidate=15; result=15" in summary
    assert "Cited source:" in summary
    assert (output_dir / "approval_log.jsonl").read_text(encoding="utf-8") == ""

    assert cli.review(str(output_dir), "synthetic-test", "approve", "fixture only", StringIO()) == 0
    log = (output_dir / "approval_log.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(log) == 1
    assert json.loads(log[0])["action"] == "approve"

    decision_path = output_dir / "decisions.json"
    original_decisions = decision_path.read_bytes()
    altered = json.loads(original_decisions)
    altered["label"] = "ACCEPT_SCOPED"
    decision_path.write_text(json.dumps(altered), encoding="utf-8")
    with pytest.raises(ValueError, match="Decision log hash differs"):
        cli.review(str(output_dir), "synthetic-test", "approve", out=StringIO())
    decision_path.write_bytes(original_decisions)

    with (output_dir / "workbook.xlsx").open("ab") as handle:
        handle.write(b"tampered")
    with pytest.raises(ValueError, match="hash differs"):
        cli.review(str(output_dir), "synthetic-test", "approve", out=StringIO())
    assert len((output_dir / "approval_log.jsonl").read_text(encoding="utf-8").splitlines()) == 1
