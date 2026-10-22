"""Template-only row inference, conservative ambiguity, formula-connected blocks."""
from collections import defaultdict
from dataclasses import dataclass, field
import re

from d4.common import digest, load_params
from d4.extract.normalize import equivalent, text, normalize_date, declared_scale

@dataclass(frozen=True)
class SheetSchema:
    header_row: int = 1
    key_columns: tuple = (1,)
    fixed_rows: tuple = ()
    scale: int = 1

@dataclass(frozen=True)
class Change:
    sheet: str
    base_cell: str | None
    fresh_cell: str | None
    base_value: object
    fresh_value: object
    base_formula: str | None
    fresh_formula: str | None
    number_format: str
    row_key: str
    kind: str = 'VALUE'

@dataclass
class Block:
    id: str
    changes: list
    labels: tuple = ()
    periods: tuple = ()
    ambiguous: bool = False
    reason: str = ''
    scale: int = 1

@dataclass
class Alignment:
    blocks: list = field(default_factory=list)
    latent: list = field(default_factory=list)
    assumptions: list = field(default_factory=list)

def infer_schema(template, params=None):
    params = params or load_params()
    output = {}
    for sheet in template.sheets:
        cells = [c for c in template.cells.values() if c.sheet == sheet]
        byrow = defaultdict(list)
        for cell in cells:
            byrow[cell.row].append(cell)
        candidates = [r for r in byrow if r <= params['alignment']['header_search_rows']]
        header = min(candidates, key=lambda r: (-sum(isinstance(c.value, str) and not c.formula for c in byrow[r]), r)) if candidates else 1
        keys = tuple(sorted(c.column for c in byrow[header] if isinstance(c.value, str) and
            re.search(r'\b(account|description|name|code|id|vendor|customer|item|date)\b', text(c.value))))
        if not keys:
            populated = defaultdict(set)
            for cell in cells:
                if isinstance(cell.value, str) and not cell.formula:
                    populated[cell.column].add(text(cell.value))
            keys = (min(populated, key=lambda c: (-len(populated[c]), c)),) if populated else (1,)
        fixed = tuple(sorted(r for r, row in byrow.items() if r <= header or
            any(c.column in keys and c.value is not None for c in row)))
        title = ' '.join(str(c.value) for c in cells if c.row <= header)
        output[sheet] = SheetSchema(header, keys, fixed, declared_scale(title))
    return output

def _row_map(view, sheet, schema):
    rows = defaultdict(dict)
    for cell in view.cells.values():
        if cell.sheet == sheet:
            rows[cell.row][cell.column] = cell
    occurrence, result, signatures = defaultdict(int), {}, defaultdict(list)
    for row, cells in sorted(rows.items()):
        key = ('fixed', row) if row in schema.fixed_rows else ('key', tuple(text(cells[k].value) if k in cells else '' for k in schema.key_columns))
        occurrence[key] += 1
        fullkey = repr((key, occurrence[key]))
        result[fullkey] = (row, cells)
        signatures[key].append(tuple((c, text(v.value)) for c, v in sorted(cells.items())))
    return result, signatures

_REF = re.compile(r"(?:(?:'((?:[^']|'')+)'|([A-Za-z_][\w .]*))!)?(\$?[A-Z]{1,3}\$?\d+)(?::(\$?[A-Z]{1,3}\$?\d+))?$")

def references(formula, sheet, limit=100000):
    from openpyxl.formula.tokenizer import Tokenizer
    from openpyxl.utils.cell import range_boundaries, get_column_letter
    refs, unsupported = [], False
    try:
        tokens = Tokenizer(formula).items
        for token in tokens:
            if token.subtype != 'RANGE':
                continue
            match = _REF.fullmatch(token.value)
            if not match:
                unsupported = True
                continue
            target = (match[1] or match[2] or sheet).replace("''", "'")
            start, end = match[3].replace('$', ''), (match[4] or match[3]).replace('$', '')
            left, top, right, bottom = range_boundaries(f'{start}:{end}')
            if (right-left+1)*(bottom-top+1) > limit:
                unsupported = True
                continue
            refs.extend((target, f'{get_column_letter(c)}{r}') for r in range(top, bottom+1) for c in range(left, right+1))
    except Exception:
        unsupported = True
    return refs, unsupported

def align(template, base, fresh, schemas=None, params=None):
    params = params or load_params()
    schemas = schemas or infer_schema(template, params)
    changes, latent, ambiguous_rows, physical, row_labels = [], [], set(), {}, {}
    warnings = []
    for sheet in template.sheets:
        schema = schemas[sheet]
        left, leftsig = _row_map(base, sheet, schema)
        right, rightsig = _row_map(fresh, sheet, schema)
        unstable = {key for key in set(leftsig) | set(rightsig) if
                    max(len(leftsig.get(key, [])), len(rightsig.get(key, []))) > 1 and leftsig.get(key) != rightsig.get(key)}
        for key in sorted(set(left) | set(right)):
            lrow, lcols = left.get(key, (None, {}))
            rrow, rcols = right.get(key, (None, {}))
            row_id = (sheet, key)
            labels = tuple(str(c.value) for i, c in sorted(lcols.items() or rcols.items())
                           if i in schema.key_columns and c.value is not None)
            row_labels[row_id] = labels
            # Compare exact occurrence keys; duplicate order changes remain unresolved.
            if any(key == repr((k, n)) for k in unstable for n in range(1, max(len(leftsig.get(k, [])), len(rightsig.get(k, [])))+1)):
                ambiguous_rows.add(row_id)
            for col in sorted(set(lcols) | set(rcols)):
                a, b = lcols.get(col), rcols.get(col)
                for side, cell in (('base', a), ('fresh', b)):
                    if cell:
                        physical[(side, sheet, cell.coordinate)] = (row_id, col)
                av, bv = a.value if a else None, b.value if b else None
                fmt = (a or b).number_format
                af, bf = a.formula if a else None, b.formula if b else None
                if equivalent(av, bv, fmt, params['normalization']['default_decimals'], schema.scale, schema.scale):
                    if af != bf:
                        latent.append({'sheet': sheet, 'base_cell': a.coordinate if a else None,
                                       'fresh_cell': b.coordinate if b else None, 'base_formula': af, 'fresh_formula': bf})
                    continue
                kind = 'ROW_ADDED' if lrow is None else 'ROW_MISSING' if rrow is None else 'VALUE'
                changes.append(Change(sheet, a.coordinate if a else None, b.coordinate if b else None,
                    av, bv, af, bf, fmt, key, kind))
        if sheet not in base.sheets or sheet not in fresh.sheets:
            warnings.append(f'SHEET_MISSING:{sheet}')
    extra = (set(base.sheets) | set(fresh.sheets)) - set(template.sheets)
    if extra:
        warnings.append('NON_TEMPLATE_SHEETS_PRESENT')
    # Full dependency components include unchanged intermediate cells.
    parent = {}
    def find(node):
        parent.setdefault(node, node)
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]
    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[max(a, b, key=repr)] = min(a, b, key=repr)
    unsupported_nodes = set()
    for side, view in (('base', base), ('fresh', fresh)):
        for cell in view.cells.values():
            node = physical.get((side, cell.sheet, cell.coordinate), (('external', cell.sheet), cell.coordinate))
            find(node)
            if cell.formula:
                refs, unsupported = references(cell.formula, cell.sheet)
                if unsupported:
                    unsupported_nodes.add(node)
                for target_sheet, target_cell in refs:
                    target = physical.get((side, target_sheet, target_cell), (('external', target_sheet), target_cell))
                    union(node, target)
    byrow = defaultdict(list)
    for i, change in enumerate(changes):
        node = physical.get(('base', change.sheet, change.base_cell)) or physical.get(('fresh', change.sheet, change.fresh_cell))
        byrow[(change.sheet, change.row_key)].append(node)
    for nodes in byrow.values():
        for node in nodes[1:]:
            union(nodes[0], node)
    groups = defaultdict(list)
    for change in changes:
        node = physical.get(('base', change.sheet, change.base_cell)) or physical.get(('fresh', change.sheet, change.fresh_cell))
        groups[find(node)].append(change)
    blocks = []
    bad_components = {find(n) for n in unsupported_nodes}
    for component, items in sorted(groups.items(), key=lambda p: repr(p[0])):
        labels = sorted({label for c in items for label in row_labels.get((c.sheet, c.row_key), ())})
        context = ' '.join(labels + [str(c.value) for c in template.cells.values() if c.row <= schemas[c.sheet].header_row])
        periods = tuple(sorted(set(re.findall(r'\b(?:19|20)\d{2}(?:-\d{2}-\d{2})?\b', context))))
        ambiguous = any((c.sheet, c.row_key) in ambiguous_rows for c in items)
        reason = 'ALIGN_AMBIGUOUS' if ambiguous else 'FORMULA_DEPENDENCY_UNSUPPORTED' if component in bad_components else ''
        scales = {schemas[c.sheet].scale for c in items}
        if len(scales) != 1:
            reason = 'MIXED_SCALE_BLOCK'
        blocks.append(Block(digest(items)[:16], items, tuple(labels), periods,
                            ambiguous or component in bad_components or len(scales)!=1, reason,
                            next(iter(scales)) if len(scales)==1 else 1))
    if warnings:
        blocks.append(Block(digest(warnings)[:16], [], (), (), True, ';'.join(warnings)))
    return Alignment(blocks, latent, ['Template-derived header/key heuristics require the DEV alignment audit.'])

def blind(block, task_id, swapped=False, params=None):
    seed = (params or load_params())['seeds']['blind']
    fresh_label = 'A' if int(digest([task_id, block.id, seed])[-1], 16) % 2 else 'B'
    if swapped:
        fresh_label = 'B' if fresh_label == 'A' else 'A'
    def values(fresh):
        from d4.extract.normalize import number, normalize_date
        def normalized(value):
            parsed = number(value)
            return format(parsed.normalize(),'f') if parsed is not None else normalize_date(value) or text(value)
        return [{'location': f'{c.sheet}!{c.base_cell or c.fresh_cell}',
                 'value': normalized(c.fresh_value if fresh else c.base_value)} for c in block.changes]
    payload = {'block_id': block.id, 'labels': block.labels, 'periods': block.periods,
               'A': values(fresh_label == 'A'), 'B': values(fresh_label == 'B')}
    return payload, fresh_label
