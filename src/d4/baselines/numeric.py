"""Template-derived arithmetic rules and an independent deterministic fault injector."""
from dataclasses import dataclass
from pathlib import Path
import random
import re
import shutil
import tempfile

from d4.common import load_params, sha256
from d4.workbook import read, save
from d4.extract.normalize import number, equivalent, text

@dataclass(frozen=True)
class NumericRule:
    sheet: str
    cell: str
    formula: str
    kind: str

def numeric_rules(template_path):
    from openpyxl import load_workbook
    template = load_workbook(template_path, data_only=False)
    rules = []
    try:
        for sheet in template:
            for row in sheet:
                for cell in row:
                    if cell.data_type == 'f':
                        from d4.align.core import references
                        refs,_=references(cell.value,sheet.title)
                        from openpyxl.utils.cell import coordinate_from_string
                        horizontal=bool(refs) and all(s==sheet.title and coordinate_from_string(coord)[1]==cell.row for s,coord in refs)
                        kind = 'cross_sheet' if '!' in cell.value else 'cross_footing' if horizontal and 'SUM(' in cell.value.upper() else 'footing' if 'SUM(' in cell.value.upper() else 'formula'
                        rules.append(NumericRule(sheet.title, cell.coordinate, cell.value, kind))
            # A plain total is inferred only for a contiguous, fully numeric template range.
            for row in sheet:
                labels = [c for c in row if isinstance(c.value, str) and re.fullmatch(r'(?:sub)?total(?:\s+.*)?', text(c.value))]
                for label in labels:
                    for col in range(label.column+1, sheet.max_column+1):
                        target = sheet.cell(label.row,col)
                        if target.data_type == 'f' or number(target.value) is None:
                            continue
                        above = []
                        r = label.row-1
                        while r > 0 and number(sheet.cell(r,col).value) is not None:
                            above.append(sheet.cell(r,col).coordinate)
                            r -= 1
                        if len(above) >= 2:
                            rules.append(NumericRule(sheet.title,target.coordinate,f'=SUM({above[-1]}:{above[0]})','footing'))
        return sorted(set(rules),key=lambda r:(r.sheet,r.cell))
    finally:
        template.close()

def numeric_reference(rules,workbook_path,recalculator,tmp):
    """Project arithmetic rules only; leave text-valued template formulas outside B3."""
    from openpyxl import load_workbook
    reference=load_workbook(workbook_path)
    try:
        for rule in rules:
            reference[rule.sheet][rule.cell]=rule.formula
        save(reference,tmp/'all-reference-raw.xlsx')
        preliminary=recalculator.recalc(tmp/'all-reference-raw.xlsx',tmp/'all-reference.xlsx')
    finally:
        reference.close()
    numeric=[r for r in rules if preliminary.cell(r.sheet,r.cell) is not None and
             number(preliminary.cell(r.sheet,r.cell).value) is not None]
    reference=load_workbook(workbook_path)
    try:
        for rule in numeric:
            reference[rule.sheet][rule.cell]=rule.formula
        save(reference,tmp/'numeric-reference-raw.xlsx')
        result=recalculator.recalc(tmp/'numeric-reference-raw.xlsx',tmp/'numeric-reference.xlsx')
    finally:
        reference.close()
    return numeric,result

def run_b3(template_path, workbook_path, output_path, recalculator):
    """No injector log is accepted as input; rules derive only from T."""
    from openpyxl import load_workbook
    original = sha256(workbook_path)
    rules = numeric_rules(template_path)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output_path.parent) as tmp:
        tmp = Path(tmp)
        cached = read(workbook_path,require_cache=False)
        recalculated = recalculator.recalc(workbook_path,tmp/'recalculated.xlsx')
        workbook = load_workbook(workbook_path)
        repairs = []
        try:
            eligible,reference_values=numeric_reference(rules,workbook_path,recalculator,tmp)
            for rule in eligible:
                actual = workbook[rule.sheet][rule.cell]
                old = cached.cell(rule.sheet,rule.cell)
                new = recalculated.cell(rule.sheet,rule.cell)
                correct = reference_values.cell(rule.sheet,rule.cell)
                # Algebraically different, numerically consistent formulas are left untouched.
                if correct is None or number(correct.value) is None or (new is not None and number(new.value) is None):
                    continue
                if new is None or not equivalent(new.value,correct.value,actual.number_format):
                    actual.value = rule.formula
                    repairs.append({'sheet':rule.sheet,'cell':rule.cell,'kind':rule.kind,'reason':'TEMPLATE_ARITHMETIC_RULE'})
                elif old and old.value is not None and new and not equivalent(old.value,new.value,actual.number_format):
                    repairs.append({'sheet':rule.sheet,'cell':rule.cell,'kind':rule.kind,'reason':'STALE_FORMULA_CACHE'})
            if repairs:
                save(workbook,tmp/'raw.xlsx')
                recalculator.recalc(tmp/'raw.xlsx',output_path)
            else:
                shutil.copyfile(workbook_path,output_path)
        finally:
            workbook.close()
    if sha256(workbook_path) != original:
        raise RuntimeError('IMMUTABLE_INPUT_CHANGED')
    return {'scope':[r.__dict__ for r in rules],'repairs':repairs,'output_hash':sha256(output_path)}

def inject(template_path, workbook_path, output_path, recalculator, seed=None):
    from openpyxl import load_workbook
    params = load_params()
    seed = params['seeds']['injector'] if seed is None else seed
    rules = numeric_rules(template_path)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output_path.parent) as scope:
        cached = recalculator.recalc(workbook_path,Path(scope)/'cached.xlsx')
        rules,reference=numeric_reference(rules,workbook_path,recalculator,Path(scope))
    rules = [r for r in rules if cached.cell(r.sheet,r.cell) is not None and number(cached.cell(r.sheet,r.cell).value) is not None and
             reference.cell(r.sheet,r.cell) is not None and number(reference.cell(r.sheet,r.cell).value) is not None]
    rng = random.Random(seed)
    workbook = load_workbook(workbook_path)
    log = []
    try:
        for rule in rules:
            cell = workbook[rule.sheet][rule.cell]
            # Mutate arithmetic expressions, never evidence or free-text cells.
            delta = rng.choice(params['b3']['injector_deltas'])
            prior = cell.value
            cell.value = f'=({rule.formula[1:]})+({delta})'
            log.append({'sheet':rule.sheet,'cell':rule.cell,'kind':rule.kind,'before':prior,'after':cell.value,'seed':seed,
                        'expected_numeric':reference.cell(rule.sheet,rule.cell).value,'expected_formula':rule.formula})
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=output_path.parent) as tmp:
            raw = Path(tmp)/'raw.xlsx'
            save(workbook,raw)
            recalculator.recalc(raw,output_path)
    finally:
        workbook.close()
    return log
