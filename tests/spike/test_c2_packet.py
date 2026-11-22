"""C2 packet, blind-label and scoring contracts."""

from __future__ import annotations

import csv
import json
import subprocess
from pathlib import Path

import pytest

from d4s2 import c2_audit


ROOT = Path(__file__).resolve().parents[2]


def _write_csv(path: Path, fields: tuple[str, ...], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def _label_rows(first_status: str = "ANSWERED", second_status: str = "UNSURE") -> list[dict[str, str]]:
    return [
        {"item": "1", "status": first_status, "answer": "1,234.50" if first_status == "ANSWERED" else "",
         "records_used": "r1 r2" if first_status == "ANSWERED" else "",
         "note": "" if first_status == "ANSWERED" else "NOT_SHOWN: not enough information"},
        {"item": "2", "status": second_status, "answer": "" if second_status == "UNSURE" else "20",
         "records_used": "" if second_status == "UNSURE" else "r4",
         "note": "AMBIGUOUS: two figures fit" if second_status == "UNSURE" else ""},
    ]


def test_seed_guard_accepts_only_the_reserved_c2_block() -> None:
    if c2_audit.require_c2_seed(c2_audit.C2_SEED_START) != c2_audit.C2_SEED_START:
        pytest.fail("C2 lower boundary was rejected")
    if c2_audit.require_c2_seed(c2_audit.C2_SEED_END) != c2_audit.C2_SEED_END:
        pytest.fail("C2 upper boundary was rejected")
    for seed in (7_100_039, 7_100_080, True, 7_100_040.0):
        with pytest.raises(c2_audit.SeedGuardError):
            c2_audit.require_c2_seed(seed)  # type: ignore[arg-type]


def test_draw_is_reproducible_and_takes_thirty_from_each_stratum() -> None:
    source = []
    for _, industry, family in c2_audit.STRATA:
        for index in range(31):
            source.append({"industry": industry, "family": family,
                           "pack_id": f"PK-{industry}-{family}-{index:02d}"})
    first, first_counts = c2_audit.draw_rows(source)
    second, second_counts = c2_audit.draw_rows(source)
    if [row["pack_id"] for row in first] != [row["pack_id"] for row in second]:
        pytest.fail("deterministic draw changed")
    if first_counts != second_counts or len(first) != 150:
        pytest.fail("draw count is invalid")
    if {row["item"] for row in first} != set(range(1, 151)):
        pytest.fail("item numbering is invalid")


def test_template_and_grader_export_schema_reject_minutes_missing_item_and_bad_status(tmp_path: Path) -> None:
    rows = [{"item": str(i), "status": "", "answer": "", "records_used": "", "note": ""}
            for i in (1, 2)]
    template = tmp_path / "template.csv"
    _write_csv(template, c2_audit.LABEL_FIELDS, rows)
    accepted = c2_audit.validate_label_csv(template, expected_item_ids=(1, 2), allow_blank=True)
    if len(accepted) != 2:
        pytest.fail("valid template was rejected")

    valid = _label_rows()
    valid_path = tmp_path / "valid.csv"
    _write_csv(valid_path, c2_audit.LABEL_FIELDS, valid)
    if len(c2_audit.validate_label_csv(valid_path, expected_item_ids=(1, 2))) != 2:
        pytest.fail("valid grader export was rejected")

    with_minutes = tmp_path / "minutes.csv"
    _write_csv(with_minutes, (*c2_audit.LABEL_FIELDS, "minutes"),
               [{**valid[0], "minutes": "1"}, {**valid[1], "minutes": "1"}])
    missing = tmp_path / "missing.csv"
    _write_csv(missing, c2_audit.LABEL_FIELDS, valid[:1])
    bad_status = tmp_path / "bad_status.csv"
    _write_csv(bad_status, c2_audit.LABEL_FIELDS, [{**valid[0], "status": "MAYBE"}, valid[1]])
    duplicate = tmp_path / "duplicate.csv"
    _write_csv(duplicate, c2_audit.LABEL_FIELDS, [valid[0], {**valid[1], "item": "1"}])
    for path in (with_minutes, missing, bad_status, duplicate):
        with pytest.raises(c2_audit.C2Error):
            c2_audit.validate_label_csv(path, expected_item_ids=(1, 2))

    grader = ROOT / "build" / "spike" / "c2_packet" / "GRADER.html"
    if grader.exists():
        text = grader.read_text(encoding="utf-8")
        if "minutes" in text.casefold() or "const columns = ['item','status','answer','records_used','note']" not in text:
            pytest.fail("grader export contract is invalid")


def test_lock_records_hashes_metrics_and_reconcile_restricts_edits(tmp_path: Path) -> None:
    a_path, b_path = tmp_path / "sv1.csv", tmp_path / "sv2.csv"
    rows_a = _label_rows("ANSWERED", "UNSURE")
    rows_b = _label_rows("ANSWERED", "UNSURE")
    rows_b[0]["answer"] = "1234.5"
    _write_csv(a_path, c2_audit.LABEL_FIELDS, rows_a)
    _write_csv(b_path, c2_audit.LABEL_FIELDS, rows_b)
    handin_dir = tmp_path / "handins"
    c2_audit.handin_label("SV1", a_path, handin_dir, expected_item_ids=(1, 2))
    c2_audit.handin_label("SV2", b_path, handin_dir, expected_item_ids=(1, 2))
    out_dir = tmp_path / "lock"
    lock = c2_audit.lock_labels(a_path, b_path, out_dir, expected_item_ids=(1, 2), handin_dir=handin_dir)
    if lock["item_count"] != 2 or lock["disagreement_count"] != 1:
        pytest.fail("lock counts are invalid")
    receipt = json.loads((out_dir / "C2_LOCK_RECEIPT.json").read_text(encoding="utf-8"))
    if not receipt["label_files"]["SV1"]["sha256"] or not receipt["label_files"]["SV2"]["modified_at_utc"]:
        pytest.fail("lock receipt is missing file metadata")
    worksheet_path = out_dir / "C2_DISAGREEMENTS.csv"
    with worksheet_path.open("r", encoding="utf-8", newline="") as stream:
        worksheet = list(csv.DictReader(stream))
    worksheet[0]["final_status"] = "ANSWERED"
    worksheet[0]["final_answer"] = "1,234.50"
    worksheet[0]["reason"] = "r1 and r2 support the reconciled figure"
    _write_csv(worksheet_path, c2_audit.WORKSHEET_FIELDS, worksheet)
    reconciled = out_dir / "C2_RECONCILED.csv"
    result = c2_audit.reconcile(worksheet_path, out_dir / "C2_LOCK_RECEIPT.json", reconciled,
                                expected_item_ids=(1, 2))
    if result["item_count"] != 2:
        pytest.fail("valid reconciliation was rejected")

    # A protected label column must remain identical to the locked worksheet projection.
    worksheet[0]["answer_a"] = "changed"
    _write_csv(worksheet_path, c2_audit.WORKSHEET_FIELDS, worksheet)
    with pytest.raises(c2_audit.C2Error):
        c2_audit.reconcile(worksheet_path, out_dir / "C2_LOCK_RECEIPT.json", reconciled,
                           expected_item_ids=(1, 2))
    with pytest.raises(c2_audit.C2Error):
        c2_audit.lock_labels(a_path, b_path, out_dir, expected_item_ids=(1, 2), handin_dir=handin_dir)


def test_handin_validates_schema_records_receipt_and_refuses_second_submission(tmp_path: Path) -> None:
    label_path = tmp_path / "sv1.csv"
    _write_csv(label_path, c2_audit.LABEL_FIELDS, _label_rows())
    receipt_dir = tmp_path / "handins"
    result = c2_audit.handin_label("SV1", label_path, receipt_dir, expected_item_ids=(1, 2))
    receipt_path = receipt_dir / c2_audit.HANDIN_RECEIPT_FILES["SV1"]
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    if result["handin_receipt_sha256"] != c2_audit.sha256_file(receipt_path):
        pytest.fail("hand-in receipt hash is invalid")
    if (receipt.get("labeler") != "SV1" or receipt.get("label_file_sha256") != c2_audit.sha256_file(label_path)
            or receipt.get("size_bytes") != label_path.stat().st_size or not receipt.get("handed_in_at_utc")):
        pytest.fail("hand-in receipt metadata is incomplete")
    with pytest.raises(c2_audit.C2Error):
        c2_audit.handin_label("SV1", label_path, receipt_dir, expected_item_ids=(1, 2))

    invalid_path = tmp_path / "invalid_minutes.csv"
    _write_csv(invalid_path, (*c2_audit.LABEL_FIELDS, "minutes"),
               [{**row, "minutes": "1"} for row in _label_rows()])
    invalid_receipt_dir = tmp_path / "invalid_handins"
    c2_audit.handin_label("SV1", label_path, invalid_receipt_dir, expected_item_ids=(1, 2))
    with pytest.raises(c2_audit.C2Error):
        c2_audit.handin_label("SV2", invalid_path, invalid_receipt_dir, expected_item_ids=(1, 2))
    if (invalid_receipt_dir / c2_audit.HANDIN_RECEIPT_FILES["SV2"]).exists():
        pytest.fail("invalid schema produced a hand-in receipt")


def test_handin_cli_reports_metadata_without_printing_rows(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    label_path = tmp_path / "sv1.csv"
    rows = [{"item": str(item), "status": "ANSWERED", "answer": str(item),
             "records_used": "r1", "note": ""} for item in range(1, 151)]
    _write_csv(label_path, c2_audit.LABEL_FIELDS, rows)
    receipt_dir = tmp_path / "cli_handins"
    exit_code = c2_audit._main([
        "handin", "--labeler", "SV1", str(label_path), "--handin-dir", str(receipt_dir),
        "--repo-root", str(tmp_path),
    ])
    output = capsys.readouterr().out
    if exit_code != 0 or "handin_receipt_sha256=" not in output or "size_bytes=" not in output:
        pytest.fail("hand-in command did not report receipt metadata")
    if "1,234.50" in output or "ANSWERED" in output or "records_used" in output:
        pytest.fail("hand-in command printed label data")


def test_lock_requires_sv1_before_sv2_and_matching_handin_files(tmp_path: Path) -> None:
    a_path, b_path = tmp_path / "sv1.csv", tmp_path / "sv2.csv"
    _write_csv(a_path, c2_audit.LABEL_FIELDS, _label_rows())
    _write_csv(b_path, c2_audit.LABEL_FIELDS, _label_rows())
    handin_dir = tmp_path / "handins"
    with pytest.raises(c2_audit.C2Error):
        c2_audit.handin_label("SV2", b_path, handin_dir, expected_item_ids=(1, 2))
    with pytest.raises(c2_audit.C2Error):
        c2_audit.lock_labels(a_path, b_path, tmp_path / "lock_before_handin",
                             expected_item_ids=(1, 2), handin_dir=handin_dir)
    c2_audit.handin_label("SV1", a_path, handin_dir, expected_item_ids=(1, 2))
    c2_audit.handin_label("SV2", b_path, handin_dir, expected_item_ids=(1, 2))
    b_path.write_text("changed after hand-in", encoding="utf-8")
    with pytest.raises(c2_audit.C2Error):
        c2_audit.lock_labels(a_path, b_path, tmp_path / "lock_changed_file",
                             expected_item_ids=(1, 2), handin_dir=handin_dir)
    _write_csv(b_path, c2_audit.LABEL_FIELDS, _label_rows())
    c2_audit.lock_labels(a_path, b_path, tmp_path / "lock_valid",
                         expected_item_ids=(1, 2), handin_dir=handin_dir)

    sv1_receipt_path = handin_dir / c2_audit.HANDIN_RECEIPT_FILES["SV1"]
    sv2_receipt_path = handin_dir / c2_audit.HANDIN_RECEIPT_FILES["SV2"]
    sv1_receipt = json.loads(sv1_receipt_path.read_text(encoding="utf-8"))
    sv2_receipt = json.loads(sv2_receipt_path.read_text(encoding="utf-8"))
    sv2_receipt["handed_in_at_utc"] = sv1_receipt["handed_in_at_utc"]
    sv2_receipt_path.write_text(json.dumps(sv2_receipt), encoding="utf-8")
    with pytest.raises(c2_audit.C2Error):
        c2_audit.lock_labels(a_path, b_path, tmp_path / "lock_reversed",
                             expected_item_ids=(1, 2), handin_dir=handin_dir)


def test_score_waits_for_reconciliation_and_writes_aggregate_only_report(tmp_path: Path) -> None:
    missing_reconciled = tmp_path / "not_ready.csv"
    key_path = tmp_path / "synthetic_key.csv"
    report_path = tmp_path / "report.md"
    with pytest.raises(c2_audit.C2Error):
        c2_audit.score(missing_reconciled, key_path, report_path, expected_item_ids=(1, 2))

    reconciled_rows = [
        {"item": "1", "status_a": "ANSWERED", "answer_a": "1,234.50", "records_used_a": "r1 r2",
         "note_a": "", "status_b": "ANSWERED", "answer_b": "1234.5", "records_used_b": "r1 r2",
         "note_b": "", "needs_discussion": "no", "final_status": "ANSWERED", "final_answer": "1,234.50", "reason": ""},
        {"item": "2", "status_a": "UNSURE", "answer_a": "", "records_used_a": "",
         "note_a": "NOT_SHOWN: not displayed", "status_b": "UNSURE", "answer_b": "", "records_used_b": "",
         "note_b": "NOT_SHOWN: not displayed", "needs_discussion": "no", "final_status": "UNRESOLVED",
         "final_answer": "", "reason": "Both labelers marked UNSURE."},
    ]
    reconciled = tmp_path / "reconciled.csv"
    _write_csv(reconciled, c2_audit.WORKSHEET_FIELDS, reconciled_rows)
    key_rows = [
        {"item": "1", "pack_id": "synthetic-a", "stratum": "S1", "tag": "PRIMARY", "seed": "7100040",
         "key": "invoice-a", "gold_value": "1234.50", "solver_answer": "1234.5", "true_record_ids": "r1 r2"},
        {"item": "2", "pack_id": "synthetic-b", "stratum": "S1", "tag": "CR06_ONLY", "seed": "7100041",
         "key": "invoice-b", "gold_value": "20", "solver_answer": "20", "true_record_ids": "r4"},
    ]
    _write_csv(key_path, c2_audit.KEY_FIELDS, key_rows)
    result = c2_audit.score(reconciled, key_path, report_path, expected_item_ids=(1, 2))
    report = report_path.read_text(encoding="utf-8")
    if (result["item_count"] != 2 or "1/2" not in report or "1,234.50" in report or
            "same as the family split (A-2)" not in report):
        pytest.fail("scoring output is not aggregate-only")


def test_clopper_pearson_interval_is_bounded() -> None:
    lower, upper = c2_audit.clopper_pearson(27, 30)
    if not 0 < lower < 27 / 30 < upper < 1:
        pytest.fail("exact interval bounds are invalid")


def test_private_files_are_not_tracked() -> None:
    result = subprocess.run(["git", "ls-files", "-z", "--", "private"], cwd=ROOT,
                            capture_output=True, check=False)
    if result.returncode != 0:
        pytest.fail("git private-file check failed")
    tracked_count = sum(bool(item) for item in result.stdout.split(b"\0"))
    if tracked_count:
        pytest.fail(f"tracked private file count={tracked_count}")


def test_real_packet_has_no_hidden_key_data() -> None:
    packet_dir = ROOT / "build" / "spike" / "c2_packet"
    key_path = ROOT / "private" / "c2" / "C2_KEY.csv"
    if not key_path.is_file() or not (packet_dir / "ITEMS.html").is_file():
        pytest.skip("C2 packet has not been built")
    # The checker opens the sealed key only inside Python and returns counts, never values.
    chosen, _ = c2_audit.draw_rows(c2_audit.collect_eligible(ROOT))
    counts = c2_audit.verify_packet_no_leaks(packet_dir, key_path, chosen)
    if counts["protected_hits"] or counts["evidence_context_hits"] or counts["mapping_hits"]:
        pytest.fail("packet leak check found a protected string")

