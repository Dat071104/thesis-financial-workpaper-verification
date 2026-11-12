"""src/d4 (Study 1 checker v1) must stay byte-identical to the spike's initial state."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

from d4s2.receipts import verify_src_d4

ROOT = Path(__file__).resolve().parents[2]


def test_src_d4_matches_the_initial_sha256_snapshot():
    assert verify_src_d4(ROOT) == []


def test_src_d4_git_tree_is_the_recorded_initial_tree_and_clean():
    receipts = json.loads((ROOT / "build" / "spike" / "W0_RECEIPTS.json").read_text(encoding="utf-8"))
    tree = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", "HEAD:src/d4"], capture_output=True, text=True, check=True
    ).stdout.strip()
    assert tree == receipts["spike_repo"]["src_d4_git_tree_id"]
    dirty = subprocess.run(
        ["git", "-C", str(ROOT), "status", "--porcelain", "--", "src/d4"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    assert dirty == ""
