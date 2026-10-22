"""Template-derived arithmetic rules and an independent deterministic fault injector."""
from dataclasses import dataclass
from pathlib import Path
import random
import re
import shutil
import tempfile

from d4.common import load_params, sha256, digest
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
    def arithmetic_result(rule):
        cell=preliminary.cell(rule.sheet,rule.cell)
        if cell is None: return False
        if number(cell.value) is not None: return True
        # Blank guards are part of arithmetic formulas, not free-text conclusions.
        # Excluding them makes the numeric scope change when an error is injected.
        return cell.value=='' and bool(re.search(r'[+*/-]|\b(?:SUM|ROUND|ABS)\(',rule.formula,re.I))
    numeric=[r for r in rules if arithmetic_result(r)]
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
    """Iterate arithmetic repairs to stability; no injector log is accepted."""
    from openpyxl import load_workbook
    original = sha256(workbook_path)
    rules = numeric_rules(template_path)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True,exist_ok=True)
    repairs = {}
    unresolved = []
    with tempfile.TemporaryDirectory(dir=output_path.parent) as temporary:
        tmp = Path(temporary)
        eligible,reference = numeric_reference(rules,workbook_path,recalculator,tmp)
        def residual(view):
            rows=[]
            for rule in eligible:
                actual,expected=view.cell(rule.sheet,rule.cell),reference.cell(rule.sheet,rule.cell)
                if actual and expected and not equivalent(actual.value,expected.value,actual.number_format):
                    rows.append({'sheet':rule.sheet,'cell':rule.cell,'reason':'ARITHMETIC_COMPONENT_NOT_ACTIONABLE'})
            return rows
        current = Path(workbook_path)
        seen_states=set()
        for iteration in range(len(eligible)+2):
            cached = read(current,require_cache=False)
            state=digest([(r.sheet,r.cell,repr(cached.cell(r.sheet,r.cell).value),str(cached.cell(r.sheet,r.cell).formula))
                          for r in eligible if cached.cell(r.sheet,r.cell) is not None])
            if state in seen_states:
                unresolved=residual(cached)
                shutil.copyfile(current,output_path)
                break
            seen_states.add(state)
            values = recalculator.recalc(current,tmp/f'values-{iteration}.xlsx')
            workbook = load_workbook(current)
            changed = False
            try:
                for rule in eligible:
                    actual = workbook[rule.sheet][rule.cell]
                    old,new,correct = (v.cell(rule.sheet,rule.cell) for v in (cached,values,reference))
                    if correct is None or (number(correct.value) is None and correct.value!=''):
                        continue
                    reason = None
                    if (new is None or not equivalent(new.value,correct.value,actual.number_format)) and actual.value!=rule.formula:
                        actual.value = rule.formula
                        reason = 'TEMPLATE_ARITHMETIC_RULE'
                    elif old and old.value is not None and new and not equivalent(old.value,new.value,actual.number_format):
                        reason = 'STALE_FORMULA_CACHE'
                    if reason:
                        changed = True
                        repairs[rule.sheet,rule.cell] = dict(sheet=rule.sheet,cell=rule.cell,kind=rule.kind,
                            reason=reason,iteration=iteration+1)
                if not changed:
                    unresolved=residual(values)
                    shutil.copyfile(current,output_path)
                    break
                raw = tmp/f'raw-{iteration}.xlsx'
                save(workbook,raw)
                calculated = tmp/f'current-{iteration}.xlsx'
                recalculator.recalc(raw,calculated)
                current = calculated
            finally:
                workbook.close()
        else:
            raise RuntimeError('B3_DID_NOT_REACH_ARITHMETIC_STABILITY')
    if sha256(workbook_path) != original:
        raise RuntimeError('IMMUTABLE_INPUT_CHANGED')
    return {'scope':[r.__dict__ for r in rules],
            'repairs':[repairs[key] for key in sorted(repairs)],'unresolved':unresolved,'output_hash':sha256(output_path)}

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
