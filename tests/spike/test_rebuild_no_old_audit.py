"""C2_PLAN.md §8: rebuild_spike must never rebuild the void run-1 human audit set.

The check reads the source with ast, so it runs without the FAB environment.
"""

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "src" / "d4s2" / "rebuild_spike.py"


def _tree() -> ast.Module:
    return ast.parse(SOURCE.read_text(encoding="utf-8"))


def test_rebuild_spike_does_not_import_the_old_audit_builder():
    tree = _tree()
    modules = {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
    modules |= {alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
    assert "d4s2.human_audit" not in modules
    names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
    assert "build_human_audit" not in names


def test_rebuild_spike_neither_writes_nor_hashes_old_audit_files():
    strings = [node.value for node in ast.walk(_tree())
               if isinstance(node, ast.Constant) and isinstance(node.value, str)]
    assert not [s for s in strings if "HUMAN_AUDIT_150" in s]
