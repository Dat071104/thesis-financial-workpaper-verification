#!/usr/bin/env python3
"""Read-only profile of FAB completion-template answer capacity.

This module reads only completion workbooks under
FAB_GATE_M1_2026-10-05/data/fab/tasks/*/environment/workspace. It never saves
or mutates a workbook. Use ``python -B TEMPLATE_PROFILE.py --verify`` to
recompute the adjacent CSV without writing, or ``--file-json PATH`` to profile
one permitted template and print JSON to stdout.

The answer-region and key-column rules are explicit heuristics, not a claim
that every structurally blank cell is a runtime answer. See TEMPLATE_REPORT.md.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable

from openpyxl import load_workbook
from openpyxl.formula.tokenizer import Tokenizer
from openpyxl.utils import get_column_letter, range_boundaries
from openpyxl.cell.cell import MergedCell


COMPLETION_ROOT = Path(
    r"D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\tasks"
)
EXPECTED_TEMPLATE_COUNT = 45
CSV_NAME = "TEMPLATE_PROFILE.csv"

FOOTER_RE = re.compile(
    r"\bTM\s+Legends\b|\bBefore\s+sign[- ]?off\b|"
    r"\bBefore\s+completing\b|\bcomplete\s+Library\s+Procedures\b",
    re.IGNORECASE,
)
SECTION_RE = re.compile(
    r"^\s*(?:section\s+[A-Z0-9]+\b|[A-Z]\s*[.)]\s+|"
    r"[A-Z]\s*[—–-]\s+)",
    re.IGNORECASE,
)
HEADER_WORD_RE = re.compile(
    r"\b(?:ref(?:erence)?|amount|date|account|vendor|supplier|customer|"
    r"employee|invoice|check|journal|entry|transaction|source|document|"
    r"procedure|item|name|description|code|number|assertion|balance|"
    r"requirement|evidence|status|result|issue|type|total|signoff|"
    r"applicability|prepared|reviewed|year|period|reconciling|resolution)\b",
    re.IGNORECASE,
)
KEY_WORD_RE = re.compile(
    r"\b(?:ids?|key|ref(?:erence)?|account|vendor|supplier|customer|employee|"
    r"invoice|check(?:\s*(?:no\.?|number|#))?|journal|entry|transaction|"
    r"source|document|procedure|item|name|description|code|bank|selection)\b",
    re.IGNORECASE,
)
DERIVED_HEADER_RE = re.compile(
    r"\b(?:derived|computed|calculated|variance|difference|subtotal|total|formula)\b",
    re.IGNORECASE,
)
SCALE_RE = re.compile(
    r"\bin\s+(?:\$\s*)?thousands?\b|"
    r"(?:\$|USD)?\s*\(?\s*0{3}s\b|\bin\s+000s\b",
    re.IGNORECASE,
)
PLACEHOLDER_RE = re.compile(r"^\s*\[(?:enter|select|insert|choose|type)\b", re.IGNORECASE)
CELL_REF_RE = re.compile(
    r"^(?:(?:'(?P<quoted>(?:[^']|'')+)'|(?P<plain>[^!]+))!)?"
    r"(?P<first>\$?[A-Z]{1,3}\$?\d+)"
    r"(?::(?P<last>\$?[A-Z]{1,3}\$?\d+))?$",
    re.IGNORECASE,
)


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _stored_cells(ws: Any) -> list[Any]:
    # The worksheet's sparse cell map avoids walking unused formatted padding.
    return [cell for cell in ws._cells.values() if not isinstance(cell, MergedCell)]


def _is_merged_nonanchor(ws: Any, row: int, col: int) -> bool:
    for merged in ws.merged_cells.ranges:
        if (
            merged.min_row <= row <= merged.max_row
            and merged.min_col <= col <= merged.max_col
            and (row, col) != (merged.min_row, merged.min_col)
        ):
            return True
    return False


def _has_border(cell: Any) -> bool:
    border = cell.border
    return any(
        side_value is not None and bool(side_value.style)
        for side_value in (getattr(border, side, None) for side in ("left", "right", "top", "bottom"))
    )


def _has_nondefault_fill(cell: Any) -> bool:
    fill = cell.fill
    if not fill.fill_type:
        return False
    color = fill.fgColor
    if color.type == "rgb" and str(color.rgb).upper() in {"00000000", "000000", "FFFFFFFF"}:
        return False
    return fill.fill_type == "solid"


def _text(value: Any) -> str | None:
    return value.strip() if isinstance(value, str) and value.strip() else None


def _row_values(cells_by_row: dict[int, dict[int, Any]], row: int) -> list[Any]:
    return [cells_by_row.get(row, {}).get(col) for col in sorted(cells_by_row.get(row, {}))]


def _row_strings(cells_by_row: dict[int, dict[int, Any]], row: int) -> list[tuple[int, Any, str]]:
    out: list[tuple[int, Any, str]] = []
    for col, cell in sorted(cells_by_row.get(row, {}).items()):
        value = _text(cell.value)
        if value and cell.data_type != "f":
            out.append((col, cell, value))
    return out


def _footer_rows(cells_by_row: dict[int, dict[int, Any]]) -> list[int]:
    rows: list[int] = []
    for row, row_cells in cells_by_row.items():
        if any(
            isinstance(cell.value, str) and FOOTER_RE.search(cell.value)
            for cell in row_cells.values()
        ):
            rows.append(row)
    return rows


def _is_merged_heading(ws: Any, row: int, cells_by_row: dict[int, dict[int, Any]]) -> bool:
    texts = _row_strings(cells_by_row, row)
    if len(texts) != 1:
        return False
    col, _cell, value = texts[0]
    if SECTION_RE.search(value):
        return True
    for merged in ws.merged_cells.ranges:
        if (
            merged.min_row == row == merged.max_row
            and merged.min_col <= col <= merged.max_col
            and merged.max_col - merged.min_col >= 2
        ):
            return True
    return False


def _is_header_row(
    ws: Any,
    row: int,
    cells_by_row: dict[int, dict[int, Any]],
    footer_rows: set[int],
) -> bool:
    footer_boundary = min(footer_rows, default=10**9)
    if row < 6 or row >= footer_boundary or _is_merged_heading(ws, row, cells_by_row):
        return False
    all_texts = _row_strings(cells_by_row, row)
    # Row 6 is used for a true column header only in the procedure matrix;
    # otherwise it commonly contains Purpose/Scope/Assertions prompts.
    if row == 6 and len(all_texts) < 8:
        return False
    texts = [item for item in all_texts if len(item[2]) <= 100]
    if len(texts) < 2:
        return False
    header_cells = sum(bool(HEADER_WORD_RE.search(value)) for _col, _cell, value in texts)
    style_hits = sum(
        bool(cell.font.bold or _has_nondefault_fill(cell) or cell.alignment.horizontal == "center")
        for _col, cell, _value in texts
    )
    style_floor = max(2, (len(texts) + 1) // 2)
    # Require visual header evidence alongside semantic cues. This prevents
    # row values such as "Applicable / Required" or long populated ID fields
    # from becoming false headers.
    if header_cells >= 2 and style_hits >= style_floor:
        return True
    if len(texts) >= 4 and style_hits >= max(2, (len(texts) * 2 + 2) // 3):
        return True
    return len(texts) >= 2 and style_hits == len(texts) and header_cells >= 1


def _cell_is_in_dv(ws: Any, row: int, col: int) -> bool:
    for dv in ws.data_validations.dataValidation:
        for area in str(dv.sqref).split():
            try:
                min_col, min_row, max_col, max_row = range_boundaries(area)
            except ValueError:
                continue
            if min_row <= row <= max_row and min_col <= col <= max_col:
                return True
    return False


def _has_explicit_input_style(cell: Any, has_dv: bool) -> bool:
    return bool(
        has_dv
        or (cell.number_format and cell.number_format != "General")
        or _has_nondefault_fill(cell)
    )


def _is_section_row_in_table(
    ws: Any,
    row: int,
    min_col: int,
    max_col: int,
    cells_by_row: dict[int, dict[int, Any]],
) -> bool:
    texts = [
        (col, cell, _text(cell.value))
        for col, cell in cells_by_row.get(row, {}).items()
        if min_col <= col <= max_col and _text(cell.value) and cell.data_type != "f"
    ]
    if len(texts) != 1:
        return False
    col, _cell, value = texts[0]
    if value and SECTION_RE.search(value):
        return True
    for merged in ws.merged_cells.ranges:
        if (
            merged.min_row == row == merged.max_row
            and merged.min_col <= col <= merged.max_col
            and merged.max_col - merged.min_col >= 2
        ):
            return True
    return False


def _detect_tables(
    ws: Any,
    cells_by_row: dict[int, dict[int, Any]],
    footer_rows: set[int],
) -> tuple[list[dict[str, Any]], list[int]]:
    header_rows = [
        row for row in sorted(cells_by_row)
        if _is_header_row(ws, row, cells_by_row, footer_rows)
    ]
    tables: list[dict[str, Any]] = []
    for index, header_row in enumerate(header_rows):
        header_cells = [
            (col, cell, _text(cell.value))
            for col, cell in sorted(cells_by_row.get(header_row, {}).items())
            if _text(cell.value) and cell.data_type != "f"
        ]
        if not header_cells:
            continue
        base_min = min(item[0] for item in header_cells)
        base_max = max(item[0] for item in header_cells)
        next_header = header_rows[index + 1] if index + 1 < len(header_rows) else None
        stop = min([r for r in footer_rows if r > header_row] + ([next_header] if next_header else [10**9]))
        candidate_rows: list[int] = []
        for row in sorted(r for r in cells_by_row if header_row < r < stop):
            if _is_section_row_in_table(ws, row, base_min, base_max, cells_by_row):
                continue
            row_cells = cells_by_row.get(row, {})
            has_value = any(
                cell.value is not None and base_min <= col <= base_max
                for col, cell in row_cells.items()
            )
            bordered_cols = [
                col for col, cell in row_cells.items()
                if base_min - 2 <= col <= base_max + 2 and _has_border(cell)
            ]
            dv_cols = [
                col for col in range(base_min, base_max + 1)
                if _cell_is_in_dv(ws, row, col)
            ]
            if has_value or len(bordered_cols) >= 2 or dv_cols:
                candidate_rows.append(row)
        if not candidate_rows:
            continue

        # Extend a header with blank leading/trailing columns where the body
        # has a contiguous bordered grid. This captures row-label fields whose
        # top header cell is intentionally blank, without taking distant padding.
        body_bordered = {
            col
            for row in candidate_rows
            for col, cell in cells_by_row.get(row, {}).items()
            if _has_border(cell)
        }
        min_col, max_col = base_min, base_max
        # Expand only through adjacent bordered columns. One distant style cell
        # cannot pull a large formatted tail into the inferred answer area.
        while min_col - 1 in body_bordered:
            min_col -= 1
        while max_col + 1 in body_bordered:
            max_col += 1

        # Rebuild the body row set against the expanded table width.
        body_rows: list[int] = []
        for row in candidate_rows:
            if _is_section_row_in_table(ws, row, min_col, max_col, cells_by_row):
                continue
            row_cells = cells_by_row.get(row, {})
            has_value = any(
                cell.value is not None and min_col <= col <= max_col
                for col, cell in row_cells.items()
            )
            bordered = [col for col, cell in row_cells.items() if min_col <= col <= max_col and _has_border(cell)]
            if has_value or len(bordered) >= 2 or any(_cell_is_in_dv(ws, row, col) for col in range(min_col, max_col + 1)):
                body_rows.append(row)
        if not body_rows:
            continue

        header_by_col = {col: value for col, _cell, value in header_cells}
        semantic_keys = [
            {"column": col, "header": value, "heuristic": "header-key-word"}
            for col, value in header_by_col.items()
            if value and KEY_WORD_RE.search(value)
        ]
        if not semantic_keys:
            leftmost = min(header_by_col)
            semantic_keys = [{
                "column": leftmost,
                "header": header_by_col[leftmost],
                "heuristic": "leftmost-text-header-fallback",
            }]
        output_columns = [
            col for col, value in header_by_col.items()
            if value and DERIVED_HEADER_RE.search(value)
        ]
        tables.append({
            "header_row": header_row,
            "min_col": min_col,
            "max_col": max_col,
            "header_min_col": base_min,
            "header_max_col": base_max,
            "header_cells": header_cells,
            "body_rows": sorted(set(body_rows)),
            "key_columns": semantic_keys,
            "output_columns": output_columns,
            "stop_before_row": stop if stop < 10**9 else None,
        })
    return tables, header_rows


def _parse_ref_token(token: str, current_sheet: str) -> tuple[str, int, int, int, int] | None:
    if "[" in token or "]" in token or "#REF!" in token.upper():
        return None
    match = CELL_REF_RE.fullmatch(token.strip())
    if not match:
        return None
    sheet = match.group("quoted") or match.group("plain") or current_sheet
    sheet = sheet.replace("''", "'").strip()
    first = match.group("first").replace("$", "")
    last = (match.group("last") or match.group("first")).replace("$", "")
    try:
        min_col, min_row, max_col, max_row = range_boundaries(f"{first}:{last}")
    except ValueError:
        return None
    return sheet, min_row, min_col, max_row, max_col


def _formula_references(formula: str, current_sheet: str) -> tuple[list[tuple[str, int, int, int, int]], list[str]]:
    refs: list[tuple[str, int, int, int, int]] = []
    unresolved: list[str] = []
    try:
        tokens = Tokenizer(formula).items
    except Exception:
        return refs, ["TOKENIZER_ERROR"]
    for token in tokens:
        if token.type != "OPERAND" or token.subtype != "RANGE":
            continue
        parsed = _parse_ref_token(token.value, current_sheet)
        if parsed:
            refs.append(parsed)
        else:
            unresolved.append(token.value)
    return refs, unresolved


class _UnionFind:
    def __init__(self, items: Iterable[tuple[str, str]]) -> None:
        self.parent = {item: item for item in items}
        self.size = {item: 1 for item in items}

    def find(self, item: tuple[str, str]) -> tuple[str, str]:
        parent = self.parent[item]
        if parent != item:
            self.parent[item] = self.find(parent)
        return self.parent[item]

    def union(self, left: tuple[str, str], right: tuple[str, str]) -> None:
        a, b = self.find(left), self.find(right)
        if a == b:
            return
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]

    def component_sizes(self) -> list[int]:
        counts: dict[tuple[str, str], int] = defaultdict(int)
        for item in self.parent:
            counts[self.find(item)] += 1
        return sorted(counts.values(), reverse=True)


def _contiguous_row_ranges(rows: list[int], min_col: int, max_col: int) -> list[str]:
    if not rows:
        return []
    groups: list[tuple[int, int]] = []
    first = previous = rows[0]
    for row in rows[1:]:
        if row == previous + 1:
            previous = row
            continue
        groups.append((first, previous))
        first = previous = row
    groups.append((first, previous))
    left, right = get_column_letter(min_col), get_column_letter(max_col)
    return [f"{left}{start}:{right}{end}" for start, end in groups]


def _profile_sheet(ws: Any) -> dict[str, Any]:
    cells = _stored_cells(ws)
    cells_by_row: dict[int, dict[int, Any]] = defaultdict(dict)
    for cell in cells:
        cells_by_row[cell.row][cell.column] = cell
    footer_rows_list = _footer_rows(cells_by_row)
    footer_rows = set(footer_rows_list)
    max_nonempty_row = max((cell.row for cell in cells if cell.value is not None), default=0)
    content_end = min([r for r in footer_rows if r >= 6] + ([max_nonempty_row] if max_nonempty_row else [0]))
    tables, header_rows = _detect_tables(ws, cells_by_row, footer_rows)

    table_body: dict[int, list[dict[str, Any]]] = defaultdict(list)
    table_answer_cells: set[tuple[int, int]] = set()
    table_label_cells: set[tuple[int, int]] = set()
    blank_inputs: set[tuple[int, int]] = set()
    regions: list[dict[str, Any]] = []
    key_candidates: list[dict[str, Any]] = []
    duplicate_groups: list[dict[str, Any]] = []

    for table_no, table in enumerate(tables, start=1):
        min_col, max_col = table["min_col"], table["max_col"]
        body_rows = table["body_rows"]
        body_set = set(body_rows)
        for row in body_rows:
            table_body[row].append(table)
            for col in range(min_col, max_col + 1):
                if _is_merged_nonanchor(ws, row, col):
                    continue
                table_answer_cells.add((row, col))
                cell = cells_by_row.get(row, {}).get(col)
                if cell is not None and cell.value is not None and isinstance(cell.value, str) and cell.data_type != "f":
                    table_label_cells.add((row, col))
                if (col not in table["output_columns"]) and (cell is None or cell.value is None):
                    blank_inputs.add((row, col))
        header_rows_set = set(header_rows)
        for col, cell, _label in table["header_cells"]:
            if not _is_merged_nonanchor(ws, table["header_row"], col):
                if isinstance(cell.value, str) and cell.data_type != "f":
                    table_label_cells.add((table["header_row"], col))

        regions.append({
            "kind": "structured-table",
            "table_number": table_no,
            "header_row": table["header_row"],
            "header_columns": [get_column_letter(table["header_min_col"]), get_column_letter(table["header_max_col"])],
            "answer_columns": [get_column_letter(min_col), get_column_letter(max_col)],
            "body_rows": body_rows,
            "ranges": _contiguous_row_ranges(body_rows, min_col, max_col),
            "excluded_derived_columns": [get_column_letter(c) for c in table["output_columns"]],
            "key_columns": [
                {**item, "column_letter": get_column_letter(item["column"])}
                for item in table["key_columns"]
            ],
        })

        for key in table["key_columns"]:
            col = key["column"]
            by_norm: dict[str, dict[str, Any]] = defaultdict(lambda: {"label": None, "locations": []})
            skipped_placeholders = 0
            for row in body_rows:
                cell = cells_by_row.get(row, {}).get(col)
                if cell is None or cell.data_type == "f" or not isinstance(cell.value, str) or not cell.value.strip():
                    continue
                value = " ".join(cell.value.split())
                if PLACEHOLDER_RE.search(value):
                    skipped_placeholders += 1
                    continue
                norm = value.casefold()
                by_norm[norm]["label"] = value
                by_norm[norm]["locations"].append(cell.coordinate)
            duplicates = [
                {"label": record["label"], "locations": record["locations"]}
                for record in by_norm.values() if len(record["locations"]) > 1
            ]
            key_record = {
                "sheet": ws.title,
                "header_row": table["header_row"],
                "column": col,
                "column_letter": get_column_letter(col),
                "header": key["header"],
                "heuristic": key["heuristic"],
                "duplicate_labels": duplicates,
                "placeholder_labels_skipped": skipped_placeholders,
            }
            key_candidates.append(key_record)
            if duplicates:
                duplicate_groups.append(key_record)

    # Supplement table detection with explicit validation and styled/label-adjacent
    # blanks in the content area. Every candidate remains within workbook content
    # and merged followers are never counted as independent cells.
    for row, row_cells in cells_by_row.items():
        if row < 6 or row >= content_end or row in footer_rows or row in header_rows:
            continue
        for col, cell in row_cells.items():
            if cell.value is not None or _is_merged_nonanchor(ws, row, col):
                continue
            if _cell_is_in_dv(ws, row, col):
                blank_inputs.add((row, col))
            elif _has_border(cell) and _has_explicit_input_style(cell, False):
                blank_inputs.add((row, col))

        row_texts = _row_strings(cells_by_row, row)
        usable_labels = [
            (col, cell, value) for col, cell, value in row_texts
            if len(value) <= 140
            and not FOOTER_RE.search(value)
            and not re.match(r"^(?:purpose|scope|assertions?)\s*:", value, re.IGNORECASE)
        ]
        if usable_labels:
            for col, cell in row_cells.items():
                if cell.value is not None or _is_merged_nonanchor(ws, row, col):
                    continue
                if any(label_col < col for label_col, _label_cell, _value in usable_labels) and _has_border(cell):
                    blank_inputs.add((row, col))
                    for label_col, label_cell, _value in usable_labels:
                        table_label_cells.add((row, label_col))

    # Any formula in the active answer-content span is a candidate output node.
    formula_cells_all = [cell for cell in cells if cell.data_type == "f"]
    formula_nodes: set[tuple[int, int]] = {
        (cell.row, cell.column)
        for cell in formula_cells_all
        if cell.row >= 6 and cell.row < content_end and cell.row not in footer_rows
        and not _is_merged_nonanchor(ws, cell.row, cell.column)
    }
    candidate_nodes = set(blank_inputs) | formula_nodes
    for row, col in blank_inputs:
        if (row, col) not in table_answer_cells:
            cell = cells_by_row.get(row, {}).get(col)
            if cell is not None:
                # A contextual field label is part of the answer-region label count.
                for label_col, label_cell, value in _row_strings(cells_by_row, row):
                    if label_col < col and len(value) <= 140 and not FOOTER_RE.search(value):
                        table_label_cells.add((row, label_col))

    # Candidate key-column fallback for row-oriented forms without a detected table.
    table_key_cols = {(item["sheet"], item["column"]) for item in key_candidates}
    if not key_candidates and blank_inputs:
        by_col: dict[int, list[tuple[int, Any, str]]] = defaultdict(list)
        for row in sorted({r for r, _c in blank_inputs}):
            for col, cell, value in _row_strings(cells_by_row, row):
                if any(blank_col > col for rr, blank_col in blank_inputs if rr == row):
                    by_col[col].append((row, cell, value))
        if by_col:
            col = max(by_col, key=lambda c: (len(by_col[c]), -c))
            key_record = {
                "sheet": ws.title,
                "header_row": None,
                "column": col,
                "column_letter": get_column_letter(col),
                "header": None,
                "heuristic": "row-label-density-fallback",
                "duplicate_labels": [],
                "placeholder_labels_skipped": 0,
            }
            normalized: dict[str, dict[str, Any]] = defaultdict(lambda: {"label": None, "locations": []})
            for row, cell, value in by_col[col]:
                if PLACEHOLDER_RE.search(value):
                    continue
                norm = " ".join(value.split()).casefold()
                normalized[norm]["label"] = " ".join(value.split())
                normalized[norm]["locations"].append(cell.coordinate)
            key_record["duplicate_labels"] = [
                rec for rec in normalized.values() if len(rec["locations"]) > 1
            ]
            key_candidates.append(key_record)
            if key_record["duplicate_labels"]:
                duplicate_groups.append(key_record)

    # Header+body table labels and contextual row labels form the reported label count.
    label_cell_count = len(table_label_cells)
    all_percent_cells = [
        cell for cell in cells
        if isinstance(cell.number_format, str) and "%" in cell.number_format
    ]
    percent_detail = [
        {
            "cell": cell.coordinate,
            "state": "formula" if cell.data_type == "f" else ("blank" if cell.value is None else "value"),
            "number_format": cell.number_format,
        }
        for cell in all_percent_cells
    ]

    unit_declarations: list[dict[str, Any]] = []
    unit_scan_rows = set(range(1, 7)) | set(header_rows)
    for row in sorted(unit_scan_rows):
        for col, cell in sorted(cells_by_row.get(row, {}).items()):
            value = _text(cell.value)
            if value and SCALE_RE.search(value):
                unit_declarations.append({"cell": cell.coordinate, "text": value})

    # Connected components: same-row links plus direct A1 reference/dependency
    # links among candidate answer blanks and formula outputs in this template.
    node_ids = {(ws.title, ws.cell(row, col).coordinate) for row, col in candidate_nodes}
    uf = _UnionFind(node_ids)
    by_row_nodes: dict[int, list[tuple[str, str]]] = defaultdict(list)
    for node in node_ids:
        coord = node[1]
        from openpyxl.utils.cell import coordinate_to_tuple
        row, _col = coordinate_to_tuple(coord)
        by_row_nodes[row].append(node)
    for nodes in by_row_nodes.values():
        for other in nodes[1:]:
            uf.union(nodes[0], other)

    candidate_by_sheet: dict[str, list[tuple[int, int, tuple[str, str]]]] = defaultdict(list)
    for node in node_ids:
        from openpyxl.utils.cell import coordinate_to_tuple
        row, col = coordinate_to_tuple(node[1])
        candidate_by_sheet[node[0]].append((row, col, node))
    unresolved_refs: list[dict[str, Any]] = []
    resolved_dependency_edges = 0
    formula_reference_ranges: list[dict[str, Any]] = []
    formula_by_coord = {
        (cell.row, cell.column): cell
        for cell in formula_cells_all
        if (cell.row, cell.column) in formula_nodes
    }
    sheet_name_lookup = {name.casefold(): name for name in ws.parent.sheetnames}
    for (row, col), formula_cell in formula_by_coord.items():
        formula_node = (ws.title, formula_cell.coordinate)
        refs, unresolved = _formula_references(str(formula_cell.value), ws.title)
        for token in unresolved:
            unresolved_refs.append({"formula": formula_cell.coordinate, "token": token})
        for ref_sheet, min_row, min_col, max_row, max_col in refs:
            canonical_sheet = sheet_name_lookup.get(ref_sheet.casefold())
            if canonical_sheet is None:
                unresolved_refs.append({"formula": formula_cell.coordinate, "token": ref_sheet, "reason": "sheet-not-found"})
                continue
            formula_reference_ranges.append({
                "formula": formula_cell.coordinate,
                "target_sheet": canonical_sheet,
                "min_row": min_row,
                "min_col": min_col,
                "max_row": max_row,
                "max_col": max_col,
            })
            for cand_row, cand_col, cand_node in candidate_by_sheet.get(canonical_sheet, []):
                if min_row <= cand_row <= max_row and min_col <= cand_col <= max_col:
                    uf.union(formula_node, cand_node)
                    resolved_dependency_edges += 1

    components = uf.component_sizes()
    region_rows = sorted({r for table in tables for r in table["body_rows"]})
    region_ranges = [
        range_item
        for table in tables
        for range_item in _contiguous_row_ranges(table["body_rows"], table["min_col"], table["max_col"])
    ]
    answer_formula_cells = sorted(
        [cell.coordinate for cell in formula_cells_all if (cell.row, cell.column) in formula_nodes]
    )
    answer_cell_addresses = sorted(
        [f"{get_column_letter(col)}{row}" for row, col in blank_inputs]
    )

    ambiguity_notes: list[str] = []
    if not tables and blank_inputs:
        ambiguity_notes.append("No multi-cell header was detected; answer blanks come from validation/style/adjacent-label fallback.")
    if unresolved_refs:
        ambiguity_notes.append("Some formula references were external, named, whole-row/column, invalid, or otherwise unresolved by the A1 parser.")
    if any(_is_merged_nonanchor(ws, row, col) for row, col in blank_inputs):
        ambiguity_notes.append("Merged followers were excluded; only merge anchors may represent a merged response field.")
    if not unit_declarations:
        ambiguity_notes.append("No explicit scale declaration was found in top caption rows or detected table headers.")

    return {
        "sheet": ws.title,
        "state": ws.sheet_state,
        "nonempty_dimension": [
            max((c.row for c in cells if c.value is not None), default=0),
            max((c.column for c in cells if c.value is not None), default=0),
        ],
        "merged_range_count": len(ws.merged_cells.ranges),
        "header_rows": header_rows,
        "answer_region_ranges": region_ranges,
        "answer_regions": regions,
        "blank_input_cells": len(blank_inputs),
        "blank_input_addresses": answer_cell_addresses,
        "formula_cells_total": len(formula_cells_all),
        "formula_cells_in_answer_region": len(answer_formula_cells),
        "answer_formula_addresses": answer_formula_cells,
        "label_cells": label_cell_count,
        "candidate_key_columns": key_candidates,
        "duplicate_labels_within_key_columns": duplicate_groups,
        "unit_scale_declarations_in_headers": unit_declarations,
        "percent_formatted_cells_count": len(all_percent_cells),
        "percent_formatted_cells": percent_detail,
        "estimated_check_unit_capacity": len(components),
        "candidate_answer_formula_cell_count": len(candidate_nodes),
        "check_unit_component_sizes_desc": components,
        "resolved_formula_dependency_edges": resolved_dependency_edges,
        "formula_reference_ranges": formula_reference_ranges,
        "unresolved_formula_references": unresolved_refs,
        "ambiguity_notes": ambiguity_notes,
    }


def _ensure_allowed_template(path: Path) -> Path:
    # Use lexical absolute normalization, not realpath(): the source directory
    # is read-only and Windows ACLs may deny the metadata probe used by resolve.
    resolved = Path(os.path.abspath(os.path.normpath(str(path.expanduser()))))
    root = Path(os.path.abspath(os.path.normpath(str(COMPLETION_ROOT))))
    if not resolved.is_file():
        raise FileNotFoundError(f"Completion template not found: {resolved}")
    try:
        relative = resolved.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"Refusing path outside completion template root: {resolved}") from exc
    if len(relative.parts) != 4 or relative.parts[1:3] != ("environment", "workspace"):
        raise ValueError(f"Expected tasks/<id>/environment/workspace/<file>, got: {resolved}")
    if resolved.suffix.lower() not in {".xlsx", ".xlsm"}:
        raise ValueError(f"Expected an Excel completion template: {resolved}")
    return resolved


def discover_templates() -> list[Path]:
    paths = sorted(
        Path(os.path.abspath(os.path.normpath(str(path))))
        for task_dir in COMPLETION_ROOT.iterdir()
        if task_dir.is_dir()
        for path in (task_dir / "environment" / "workspace").glob("*.xlsx")
    )
    if len(paths) != EXPECTED_TEMPLATE_COUNT:
        raise ValueError(f"Expected {EXPECTED_TEMPLATE_COUNT} completion templates, found {len(paths)}")
    return [_ensure_allowed_template(path) for path in paths]


def profile_workbook(path: str | Path) -> dict[str, Any]:
    """Read one permitted completion template and return a deterministic profile."""
    workbook_path = _ensure_allowed_template(Path(path))
    workbook = load_workbook(workbook_path, read_only=False, data_only=False, keep_links=False)
    try:
        sheet_profiles = [_profile_sheet(ws) for ws in workbook.worksheets]
        # Rebuild one workbook-wide graph so a formula on one worksheet can
        # connect candidate cells on another worksheet. Per-sheet counts remain
        # available as local diagnostics, while the template total uses this graph.
        nodes_by_sheet: dict[str, list[tuple[int, int, tuple[str, str]]]] = defaultdict(list)
        formula_nodes_by_sheet: dict[str, set[str]] = defaultdict(set)
        for sheet in sheet_profiles:
            name = sheet["sheet"]
            for coord in sheet["blank_input_addresses"] + sheet["answer_formula_addresses"]:
                from openpyxl.utils.cell import coordinate_to_tuple
                row, col = coordinate_to_tuple(coord)
                nodes_by_sheet[name].append((row, col, (name, coord)))
            formula_nodes_by_sheet[name].update(sheet["answer_formula_addresses"])
        all_nodes = {
            node for candidates in nodes_by_sheet.values()
            for _row, _col, node in candidates
        }
        workbook_uf = _UnionFind(all_nodes)
        row_groups: dict[tuple[str, int], list[tuple[str, str]]] = defaultdict(list)
        for name, candidates in nodes_by_sheet.items():
            for row, _col, node in candidates:
                row_groups[(name, row)].append(node)
        for group in row_groups.values():
            for other in group[1:]:
                workbook_uf.union(group[0], other)

        sheet_name_lookup = {sheet["sheet"].casefold(): sheet["sheet"] for sheet in sheet_profiles}
        source_edge_counts: dict[str, int] = defaultdict(int)
        cross_sheet_token_counts: dict[str, int] = defaultdict(int)
        cross_sheet_edge_counts: dict[str, int] = defaultdict(int)
        for sheet in sheet_profiles:
            source_sheet = sheet["sheet"]
            for ref in sheet["formula_reference_ranges"]:
                target_sheet = sheet_name_lookup.get(ref["target_sheet"].casefold())
                if target_sheet is None:
                    continue
                is_cross_sheet = target_sheet != source_sheet
                if is_cross_sheet:
                    cross_sheet_token_counts[source_sheet] += 1
                formula_node = (source_sheet, ref["formula"])
                for target_row, target_col, target_node in nodes_by_sheet.get(target_sheet, []):
                    if (
                        ref["min_row"] <= target_row <= ref["max_row"]
                        and ref["min_col"] <= target_col <= ref["max_col"]
                    ):
                        workbook_uf.union(formula_node, target_node)
                        source_edge_counts[source_sheet] += 1
                        if is_cross_sheet:
                            cross_sheet_edge_counts[source_sheet] += 1
        workbook_component_sizes = workbook_uf.component_sizes()
        for sheet in sheet_profiles:
            name = sheet["sheet"]
            sheet["within_sheet_estimated_check_unit_capacity"] = sheet["estimated_check_unit_capacity"]
            sheet["within_sheet_resolved_formula_dependency_edges"] = sheet["resolved_formula_dependency_edges"]
            sheet["cross_sheet_formula_reference_tokens"] = cross_sheet_token_counts[name]
            sheet["cross_sheet_candidate_dependency_edges"] = cross_sheet_edge_counts[name]
            sheet["workbookwide_resolved_formula_dependency_edges"] = source_edge_counts[name]
        cross_sheet_tokens_total = sum(cross_sheet_token_counts.values())
        cross_sheet_edges_total = sum(cross_sheet_edge_counts.values())
        workbook_edges_total = sum(source_edge_counts.values())
        return {
            "task_id": workbook_path.parents[2].name,
            "template_file": workbook_path.name,
            "input_path": str(workbook_path),
            "input_sha256": sha256_file(workbook_path),
            "input_bytes": workbook_path.stat().st_size,
            "worksheet_count": len(sheet_profiles),
            "worksheet_names": [sheet["sheet"] for sheet in sheet_profiles],
            "blank_input_cells": sum(sheet["blank_input_cells"] for sheet in sheet_profiles),
            "formula_cells_total": sum(sheet["formula_cells_total"] for sheet in sheet_profiles),
            "formula_cells_in_answer_region": sum(sheet["formula_cells_in_answer_region"] for sheet in sheet_profiles),
            "label_cells": sum(sheet["label_cells"] for sheet in sheet_profiles),
            "candidate_key_columns": [
                {"sheet": sheet["sheet"], **key}
                for sheet in sheet_profiles for key in sheet["candidate_key_columns"]
            ],
            "unit_scale_declarations_in_headers": [
                {"sheet": sheet["sheet"], **item}
                for sheet in sheet_profiles for item in sheet["unit_scale_declarations_in_headers"]
            ],
            "percent_formatted_cells_count": sum(sheet["percent_formatted_cells_count"] for sheet in sheet_profiles),
            "duplicate_labels_within_key_columns": [
                {"sheet": sheet["sheet"], **item}
                for sheet in sheet_profiles for item in sheet["duplicate_labels_within_key_columns"]
            ],
            "estimated_check_unit_capacity": len(workbook_component_sizes),
            "check_unit_component_sizes_desc": workbook_component_sizes,
            "candidate_answer_formula_cell_count": sum(sheet["candidate_answer_formula_cell_count"] for sheet in sheet_profiles),
            "resolved_formula_dependency_edges": workbook_edges_total,
            "cross_sheet_formula_reference_tokens": cross_sheet_tokens_total,
            "cross_sheet_candidate_dependency_edges": cross_sheet_edges_total,
            "unresolved_formula_reference_count": sum(len(sheet["unresolved_formula_references"]) for sheet in sheet_profiles),
            "answer_region_method": "Detected structured tables from row headers and bounded styled body grids; supplemented with bordered validation/number-format/input-fill blanks and adjacent-label fields. Formula nodes are content-span formulas; formula dependency components are workbook-wide.",
            "sheet_profiles": sheet_profiles,
        }
    finally:
        workbook.close()


CSV_FIELDS = [
    "task_id", "template_file", "input_path", "input_sha256", "input_bytes",
    "worksheet_count", "worksheet_names_json", "blank_input_cells", "formula_cells_total",
    "formula_cells_in_answer_region", "label_cells", "candidate_key_columns_json",
    "unit_scale_declarations_json", "percent_formatted_cells_count",
    "duplicate_labels_json", "estimated_check_unit_capacity",
    "candidate_answer_formula_cell_count", "resolved_formula_dependency_edges",
    "cross_sheet_formula_reference_tokens", "cross_sheet_candidate_dependency_edges",
    "unresolved_formula_reference_count", "answer_region_method", "sheet_profiles_json",
]


def profile_to_csv_row(profile: dict[str, Any]) -> dict[str, str]:
    return {
        "task_id": profile["task_id"],
        "template_file": profile["template_file"],
        "input_path": profile["input_path"],
        "input_sha256": profile["input_sha256"],
        "input_bytes": str(profile["input_bytes"]),
        "worksheet_count": str(profile["worksheet_count"]),
        "worksheet_names_json": canonical_json(profile["worksheet_names"]),
        "blank_input_cells": str(profile["blank_input_cells"]),
        "formula_cells_total": str(profile["formula_cells_total"]),
        "formula_cells_in_answer_region": str(profile["formula_cells_in_answer_region"]),
        "label_cells": str(profile["label_cells"]),
        "candidate_key_columns_json": canonical_json(profile["candidate_key_columns"]),
        "unit_scale_declarations_json": canonical_json(profile["unit_scale_declarations_in_headers"]),
        "percent_formatted_cells_count": str(profile["percent_formatted_cells_count"]),
        "duplicate_labels_json": canonical_json(profile["duplicate_labels_within_key_columns"]),
        "estimated_check_unit_capacity": str(profile["estimated_check_unit_capacity"]),
        "candidate_answer_formula_cell_count": str(profile["candidate_answer_formula_cell_count"]),
        "resolved_formula_dependency_edges": str(profile["resolved_formula_dependency_edges"]),
        "cross_sheet_formula_reference_tokens": str(profile["cross_sheet_formula_reference_tokens"]),
        "cross_sheet_candidate_dependency_edges": str(profile["cross_sheet_candidate_dependency_edges"]),
        "unresolved_formula_reference_count": str(profile["unresolved_formula_reference_count"]),
        "answer_region_method": profile["answer_region_method"],
        "sheet_profiles_json": canonical_json(profile["sheet_profiles"]),
    }


def verify_csv(csv_path: str | Path) -> tuple[bool, list[str]]:
    """Recompute all 45 source profiles and compare to CSV; never writes files."""
    # Each per-sheet JSON profile is intentionally detailed and may exceed the
    # csv module's conservative default 128 KiB field limit.
    csv.field_size_limit(10_000_000)
    target = Path(os.path.abspath(os.path.normpath(str(Path(csv_path).expanduser()))))
    if not target.is_file():
        raise FileNotFoundError(f"Profile CSV not found: {target}")
    errors: list[str] = []
    with target.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != CSV_FIELDS:
            return False, ["CSV header does not match TEMPLATE_PROFILE.py schema"]
        expected_rows = {row["task_id"]: row for row in reader}
    paths = discover_templates()
    if len(expected_rows) != len(paths):
        errors.append(f"row count mismatch: CSV={len(expected_rows)} recomputed={len(paths)}")
    for path in paths:
        profile = profile_workbook(path)
        task_id = profile["task_id"]
        expected = expected_rows.get(task_id)
        if expected is None:
            errors.append(f"missing CSV row: {task_id}")
            continue
        actual = profile_to_csv_row(profile)
        for field in CSV_FIELDS:
            if expected.get(field) != actual.get(field):
                errors.append(f"{task_id}: mismatch in {field}")
    return not errors, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--verify", nargs="?", const=str(Path(__file__).with_name(CSV_NAME)), metavar="CSV")
    group.add_argument("--file-json", metavar="COMPLETION_XLSX")
    args = parser.parse_args(argv)
    if args.verify:
        ok, errors = verify_csv(args.verify)
        if ok:
            print(f"VERIFIED: {EXPECTED_TEMPLATE_COUNT} completion-template profiles and source hashes match; read-only.")
            return 0
        for error in errors:
            print(f"MISMATCH: {error}", file=sys.stderr)
        return 1
    profile = profile_workbook(args.file_json)
    print(json.dumps(profile, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
