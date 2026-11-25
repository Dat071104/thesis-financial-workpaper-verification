"""Guards of the Part D run-2 held-out script (no generation, no checker calls)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from d4s2 import case_heldout_r2 as h

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("seed", [7_100_200, 7_100_211, 7_100_229, 7_100_260, 7_100_299, 7_100_000, 7_230_017])
def test_seed_outside_run2_block_refused(seed):
    with pytest.raises(ValueError):
        h.check_seed(seed)


@pytest.mark.parametrize("seed", [7_100_230, 7_100_245, 7_100_259])
def test_seed_inside_run2_block_allowed(seed):
    h.check_seed(seed)


def test_bool_seed_refused():
    with pytest.raises(ValueError):
        h.check_seed(True)


def _fake_root(tmp_path: Path, gates: str) -> Path:
    for rel in (h.LOCK, "build/spike/GATES.md", "src/d4s2/x.py"):
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / h.LOCK).write_text("lock\n", encoding="utf-8")
    (tmp_path / "build/spike/GATES.md").write_text(gates, encoding="utf-8")
    return tmp_path


def test_heldout_refuses_without_gate_pass(tmp_path):
    root = _fake_root(tmp_path, "## GATE R1 NOT PASSED\nnot yet GATE R1 PASSED inside a line\n")
    with pytest.raises(RuntimeError, match="GATE R1 PASSED"):
        h.verify_freeze(root)


def test_heldout_refuses_without_freeze_file(tmp_path):
    root = _fake_root(tmp_path, "GATE R1 PASSED, 27 Nov\n")
    with pytest.raises(RuntimeError, match="missing"):
        h.verify_freeze(root)


def test_heldout_refuses_changed_lock(tmp_path, monkeypatch):
    root = _fake_root(tmp_path, "GATE R1 PASSED\n")
    monkeypatch.setattr(h, "frozen_paths", lambda r: [])
    freeze = {"code_commit": "x", "lock_sha256": "0" * 64, "files": {}}
    (root / "build/spike" / h.FREEZE_NAME).write_text(json.dumps(freeze), encoding="utf-8")
    with pytest.raises(RuntimeError, match="LOCK"):
        h.verify_freeze(root)


def test_heldout_refuses_changed_or_unlisted_file(tmp_path, monkeypatch):
    root = _fake_root(tmp_path, "GATE R1 PASSED\n")
    (root / "src/d4s2/x.py").write_text("a = 1\n", encoding="utf-8")
    monkeypatch.setattr(h, "frozen_paths", lambda r: ["src/d4s2/x.py", "src/d4s2/y.py"])
    freeze = {"code_commit": "x", "lock_sha256": h.lf_sha256(root / h.LOCK), "files": {"src/d4s2/x.py": "0" * 64}}
    (root / "build/spike" / h.FREEZE_NAME).write_text(json.dumps(freeze), encoding="utf-8")
    with pytest.raises(RuntimeError, match="changed=.*x.py.*unlisted=.*y.py"):
        h.verify_freeze(root)


def test_freeze_hash_ignores_crlf(tmp_path):
    lf, crlf = tmp_path / "lf.py", tmp_path / "crlf.py"
    lf.write_bytes(b"a\nb\n")
    crlf.write_bytes(b"a\r\nb\r\n")
    assert h.lf_sha256(lf) == h.lf_sha256(crlf)


def test_heldout_refuses_existing_output(tmp_path, monkeypatch):
    monkeypatch.setattr(h, "verify_freeze", lambda root: {"code_commit": "x", "lock_sha256": "y"})
    (tmp_path / "spike_out" / "heldout_r2").mkdir(parents=True)
    with pytest.raises(FileExistsError):
        h.heldout(tmp_path)


def test_heldout_refuses_existing_private_world(tmp_path, monkeypatch):
    monkeypatch.setattr(h, "verify_freeze", lambda root: {"code_commit": "x", "lock_sha256": "y"})
    (tmp_path / "private" / "manufacturing_7100230").mkdir(parents=True)
    with pytest.raises(FileExistsError):
        h.heldout(tmp_path)


def test_generation_log_is_durable_and_exclusive(tmp_path):
    path = tmp_path / "log.csv"
    log = h.GenerationLog(path)
    log.append(attempt=1, industry="manufacturing", seed=7_100_230, status="GENERATION_FAILED", detail="x", seconds="1")
    assert "GENERATION_FAILED" in path.read_text(encoding="utf-8")  # visible before close
    log.stream.close()
    with pytest.raises(FileExistsError):
        h.GenerationLog(path)


def test_outputs_outside_dev_folder():
    source = Path(h.__file__).read_text(encoding="utf-8")
    assert '"heldout_r2"' in source and 'binder_root=binder_root' in source


def test_capability_rule():
    assert not h.is_supported("v1.5", "COPY", "COMPUTED")
    assert not h.is_supported("v2", "ARITHMETIC", "COMPUTED")
    assert h.is_supported("v2", "AGGREGATE", "COMPUTED")
    assert not h.is_supported("v2.1", "ARITHMETIC", "VALUE")
    assert h.is_supported("v2.1", "COPY", "VALUE")
    assert "sibling_account" not in h.HEADLINE_CASE_TYPES


def test_one_pack_never_aborts(monkeypatch):
    class Ctx:
        industry, seed, tables = "manufacturing", 7_100_230, {}

    def boom(ctx, candidate):
        raise KeyError("bad cell")

    monkeypatch.setattr(h, "build_one", boom)
    cases, counts, excl = h.process_binder(ROOT, Ctx(), {"cr06": [{"family": "COPY", "target_cell": "A1"}] * 2}, {})
    assert cases == [] and not counts
    assert [e["status"] for e in excl] == ["BUILDER_EXCLUDED", "BUILDER_EXCLUDED"]


def test_masking_violation_is_excluded(monkeypatch):
    class Ctx:
        industry, seed, tables = "manufacturing", 7_100_230, {}

    monkeypatch.setattr(h, "build_one", lambda ctx, c: {"status": "BUILT", "pack_id": "PK-1", "payload": {}, "gold": {}})
    monkeypatch.setattr(h, "verify_pack", lambda tables, payload, gold: ["leak"])
    _, _, excl = h.process_binder(ROOT, Ctx(), {"cr06": [{"family": "COPY", "target_cell": "A1"}]}, {})
    assert excl[0]["status"] == "MASKING_EXCLUDED" and excl[0]["reason"] == "leak"
