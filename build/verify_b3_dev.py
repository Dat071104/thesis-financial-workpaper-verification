"""Diagnose and verify the B3 arithmetic gate on certified DEV workbooks only."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from d4.cli.bundle import Bundle
from d4.cli.suite import task_inputs
from d4.workbook import Recalculator,read
from d4.baselines import inject,run_b3
from d4.common import write_json
from d4.extract.normalize import equivalent

root=Path(__file__).resolve().parents[1]
recalc=Recalculator(root/'build/tooling/lo747/LibreOffice/program/soffice.com',cache_dir=root/'build/recalc_dev_cache')
tasks=task_inputs(Bundle(root/'build/EXPORT_RECEIPT_B0.json'))
output=root/'build/B3_FIX_CHECK'
for task in tasks:
    if len(sys.argv)>1 and not task['id'].endswith(sys.argv[1]): continue
    folder=output/task['id'];folder.mkdir(parents=True,exist_ok=True)
    planted=inject(task['template'],task['w0'],folder/'injected.xlsx',recalc)
    run_b3(task['template'],folder/'injected.xlsx',folder/'corrected.xlsx',recalc)
    after=read(folder/'corrected.xlsx')
    failed=[]
    for row in planted:
        cell=after.cell(row['sheet'],row['cell'])
        if cell.formula!=row['expected_formula'] or not equivalent(cell.value,row['expected_numeric'],cell.number_format):
            failed.append({**row,'actual':cell.value,'actual_formula':cell.formula})
    result={'task_id':task['id'],'planted':len(planted),'fixed':len(planted)-len(failed),'failures':failed}
    write_json(folder/'RESULT.json',result)
    print(task['id'],len(planted),'planted',len(failed),'failed',flush=True)
