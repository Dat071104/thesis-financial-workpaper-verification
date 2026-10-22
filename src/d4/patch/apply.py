"""Per-block transactional patches, recalculation, rollback, and cell preservation."""
from pathlib import Path
import shutil
import tempfile

from d4.common import InfraError, sha256
from d4.workbook.io import read, save

def _signature(cell):
    return (cell.value, cell.formula, cell.number_format) if cell else (None, None, 'General')

def _validate(previous, current, allowed):
    if previous.sheets != current.sheets:
        raise InfraError('SHEET_STRUCTURE_CHANGED')
    for sheet in previous.sheets:
        if previous.dimensions[sheet][1] != current.dimensions[sheet][1]:
            raise InfraError('COLUMN_STRUCTURE_CHANGED')
    for key in set(previous.cells) | set(current.cells):
        before, after = previous.cells.get(key), current.cells.get(key)
        if after and after.value in ('#REF!', '#VALUE!') and (not before or before.value != after.value):
            raise InfraError('NEW_FORMULA_ERROR')
        if key not in allowed and _signature(before) != _signature(after):
            raise InfraError('OUTSIDE_BLOCK_CHANGED')

def apply_blocks(base_path, fresh_path, blocks, decisions, output_path, recalculator):
    from openpyxl import load_workbook
    base_path, fresh_path, output_path = map(Path, (base_path, fresh_path, output_path))
    if output_path.resolve() in (base_path.resolve(), fresh_path.resolve()):
        raise ValueError('INPUTS_ARE_IMMUTABLE')
    original_hash = sha256(base_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    current_view = read(base_path)
    outcomes = dict(decisions)
    failures = {}
    with tempfile.TemporaryDirectory(dir=output_path.parent) as tmp:
        tmp = Path(tmp)
        current = tmp / 'current.xlsx'
        shutil.copyfile(base_path, current)
        fresh = load_workbook(fresh_path, data_only=False)
        try:
            for block in blocks:
                if outcomes.get(block.id) != 'REPAIR':
                    continue
                workbook = load_workbook(current)
                try:
                    if block.ambiguous or not block.changes:
                        raise InfraError('ALIGN_AMBIGUOUS')
                    allowed = set()
                    for change in block.changes:
                        if change.kind == 'ROW_MISSING':
                            raise InfraError('ROW_DELETE_OUTSIDE_PATCH_CLASS')
                        target = change.base_cell or change.fresh_cell
                        if change.base_cell is None:
                            from openpyxl.utils.cell import coordinate_from_string
                            if coordinate_from_string(target)[1] <= workbook[change.sheet].max_row:
                                raise InfraError('ROW_INSERT_REQUIRES_REVIEW')
                        cell = workbook[change.sheet][target]
                        source = fresh[change.sheet][change.fresh_cell] if change.fresh_cell else None
                        cell.value = source.value if source else None
                        # Existing cell formats are preserved; new rows inherit candidate format.
                        if change.base_cell is None and source:
                            cell.number_format = source.number_format
                        allowed.add((change.sheet, target))
                    raw, calculated = tmp / 'candidate.xlsx', tmp / 'calculated.xlsx'
                    save(workbook, raw)
                    after = recalculator.recalc(raw, calculated)
                    _validate(current_view, after, allowed)
                    shutil.copyfile(calculated, current)
                    current_view = after
                except Exception as exc:
                    outcomes[block.id] = 'UNRESOLVED'
                    failures[block.id] = 'PATCH_FAIL:' + (str(exc) if isinstance(exc, InfraError) else type(exc).__name__)
                finally:
                    workbook.close()
            shutil.copyfile(current, output_path)
        finally:
            fresh.close()
    if sha256(base_path) != original_hash:
        raise InfraError('BASE_HASH_CHANGED')
    return outcomes, failures
