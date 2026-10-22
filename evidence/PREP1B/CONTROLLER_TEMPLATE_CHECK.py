"""Controller: seeded 3-template reprofile plus independent raw-formula/graph checks.
Only reads completion templates and writes a metadata receipt at PREP1B root.
"""
from pathlib import Path
import csv,json,random,hashlib,importlib.util,sys,re
from collections import defaultdict
from datetime import datetime,timezone,timedelta
from openpyxl import load_workbook
from openpyxl.formula.tokenizer import Tokenizer
from openpyxl.utils.cell import coordinate_to_tuple,range_boundaries
sys.dont_write_bytecode=True
csv.field_size_limit(5000000)
ROOT=Path(r'D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\PREP1B')
SCRIPT=ROOT/'TEMPLATE/TEMPLATE_PROFILE.py'
def independent_graph(wb,profiles):
    nodes=set()
    for sp in profiles:
        nodes.update((sp['sheet'],x) for x in sp['blank_input_addresses'])
        nodes.update((sp['sheet'],x) for x in sp['answer_formula_addresses'])
    parent={n:n for n in nodes}
    def find(n):
        while parent[n]!=n:parent[n]=parent[parent[n]];n=parent[n]
        return n
    def union(a,b):
        a,b=find(a),find(b)
        if a!=b:parent[b]=a
    byrow=defaultdict(list)
    for node in nodes:byrow[(node[0],coordinate_to_tuple(node[1])[0])].append(node)
    for row in byrow.values():
        for node in row[1:]:union(row[0],node)
    unresolved=[];cross_tokens=0
    for node in nodes:
        cell=wb[node[0]][node[1]]
        if cell.data_type!='f':continue
        for token in Tokenizer(cell.value).items:
            if token.type!='OPERAND' or token.subtype!='RANGE':continue
            ref=token.value;target_sheet=node[0]
            if '!' in ref:
                target_sheet,ref=ref.rsplit('!',1);target_sheet=target_sheet.strip("'").replace("''", "'")
                if target_sheet!=node[0]:cross_tokens+=1
            if '[' in ref or '[' in target_sheet or target_sheet not in wb.sheetnames:
                unresolved.append(token.value);continue
            try:
                mincol,minrow,maxcol,maxrow=range_boundaries(ref)
                if None in (mincol,minrow,maxcol,maxrow):raise ValueError('not bounded A1')
            except ValueError:
                unresolved.append(token.value);continue
            for other in nodes:
                if other[0]!=target_sheet:continue
                rr,cc=coordinate_to_tuple(other[1])
                if minrow<=rr<=maxrow and mincol<=cc<=maxcol:union(node,other)
    return len({find(n) for n in nodes}),unresolved,cross_tokens

def main():
    with (ROOT/'TEMPLATE/TEMPLATE_PROFILE.csv').open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
    chosen=random.Random(20261009).sample(rows,3)
    spec=importlib.util.spec_from_file_location('bounded_template_profile',SCRIPT);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    checks=[]
    for row in chosen:
        path=Path(row['input_path']);prof=module.profile_workbook(path);observed=module.profile_to_csv_row(prof)
        mismatch={k:{'observed':str(observed.get(k,'')),'expected':v} for k,v in row.items() if str(observed.get(k,''))!=v}
        wb=load_workbook(path,read_only=False,data_only=False,keep_links=False)
        try:
            rawformulas=sum(c.data_type=='f' for ws in wb.worksheets for c in ws._cells.values())
            assert rawformulas==int(row['formula_cells_total'])
            blank_count=sum(len(sp['blank_input_addresses']) for sp in prof['sheet_profiles'])
            assert blank_count==int(row['blank_input_cells'])
            assert all(wb[sp['sheet']][addr].value is None for sp in prof['sheet_profiles'] for addr in sp['blank_input_addresses'])
            assert wb.sheetnames==json.loads(row['worksheet_names_json'])
            units,unresolved,cross_tokens=independent_graph(wb,prof['sheet_profiles'])
            assert units==int(row['estimated_check_unit_capacity']), (units,row['estimated_check_unit_capacity'])
            assert not unresolved
            raw_percent=sum('%' in str(c.number_format or '') for ws in wb.worksheets for c in ws._cells.values())
            assert raw_percent==int(row['percent_formatted_cells_count'])
            detail={'task_id':row['task_id'],'result':'PASS' if not mismatch else 'FAIL','all_csv_fields_reprofiled':True,'mismatch_fields':list(mismatch),'independent_total_formula_cells':rawformulas,'independent_blank_address_validations':blank_count,'independent_workbook_components':units,'independent_percent_format_count':raw_percent,'independent_cross_sheet_tokens':cross_tokens,'input_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
            checks.append(detail);print(json.dumps(detail))
        finally:wb.close()
    record={'generated_at':datetime.now(timezone(timedelta(hours=7))).isoformat(),'task':'T10','seed':20261009,'checks':checks,'status':'PASS' if all(c['result']=='PASS' for c in checks) else 'FAIL','independence_scope':'Reprofile through import-safe worker implementation; separately reopened raw completion templates, checked every candidate blank, sheet names, total formulas, percent cells and computed same-row/A1 workbook-wide graph with independent union implementation. No W0/rubric contents.'}
    (ROOT/'CONTROLLER_TEMPLATE_CHECK.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':main()

