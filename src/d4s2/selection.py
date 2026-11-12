"""Kept-cell selection: Part B's rule ("first six eligible per family per binder, sorted by invoice
number or SKU"), optionally with the CR-06 fiscal-year scope as part of eligibility.

``scoped=False`` reproduces Part B's selection exactly (tested).  ``scoped=True`` is the CR-06
selection.  Both take the first six in the order Part B's templates list eligible cells.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any

from d4s2.exact_answers import FAMILIES, PER_BINDER_FAMILY_CAP
from d4s2.mappable_pool import full_pool_candidates
from d4s2.packs import BinderContext
from d4s2.scope import invoice_in_scope, register_period_in_scope


def in_scope(ctx: BinderContext, candidate: dict[str, Any]) -> bool:
    """CR-06 for one candidate, from the displayed register only."""
    if (candidate["industry"], candidate["family"]) == ("manufacturing", "AGGREGATE"):
        return register_period_in_scope(ctx.tables["ROLL"].period)
    table = ctx.tables["INV"]
    row = table.by_number[int(re.sub(r"\D", "", candidate["target_cell"]))]
    return invoice_in_scope(row.cells["Invoice date"].value, table.period)


def select(repo_root: Path, ctx: BinderContext, scoped: bool) -> list[dict[str, Any]]:
    pool = full_pool_candidates(repo_root, ctx.industry, ctx.seed)
    chosen: list[dict[str, Any]] = []
    for family in FAMILIES:
        eligible = [c for c in pool if c["family"] == family and (not scoped or in_scope(ctx, c))]
        chosen.extend(eligible[:PER_BINDER_FAMILY_CAP])
    return chosen


def manifest_binders(repo_root: Path, manifest_name: str) -> list[tuple[str, int]]:
    path = repo_root / "build" / "spike" / manifest_name
    with path.open("r", encoding="utf-8", newline="") as stream:
        return [(row["industry"], int(row["seed"])) for row in csv.DictReader(stream)]
