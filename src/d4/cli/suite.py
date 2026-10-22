"""Mock-only full DEV pipeline; no E2 FRESH draw is generated or replaced."""
from pathlib import Path
from dataclasses import asdict
import argparse
import csv
import json
import shutil
import tempfile

from d4.cli.bundle import Bundle,DEV_NAMES
from d4.common import sha256,write_json,digest,StopError,InfraError
from d4.workbook import Recalculator,read,save
from d4.extract import extract_files
from d4.llm.mock import MockLLM
from d4.arms import run_eir
from d4.baselines import run_b2,run_merge,run_b5,run_b3,inject,run_passthrough
from d4.analysis.audits import alignment_packet,evidence_packet,blind_check_report
from d4.patch import offline_ablation

def task_inputs(bundle):
    output=[]
    for task in DEV_NAMES:
        files=bundle.files(task)
        templates=[p for p in files if p.suffix=='.xlsx' and '/completion/environment/workspace/' in p.as_posix()]
        originals=[p for p in files if p.suffix=='.xlsx' and '/review/environment/workspace/' in p.as_posix()]
        instructions=[p for p in files if p.as_posix().endswith('/completion/instruction.md')]
        evidence=[p for p in files if '/inputs/' in p.as_posix()]
        if len(templates)!=1 or len(originals)!=1 or len(instructions)!=1 or not evidence:
            raise StopError('TASK_ROLE_MAPPING_INCOMPLETE:'+task)
        output.append({'id':task,'template':templates[0],'w0':originals[0],
                       'instruction':instructions[0],'D':evidence,'D_root':bundle.root/task/'inputs'})
    return output

def mock_fresh(template,w0,output,recalc):
    """A disclosed canned artifact with one synthetic difference; not an independent run."""
    from openpyxl import load_workbook
    from d4.extract.normalize import number
    workbook=load_workbook(w0)
    t=load_workbook(template)
    mutation=None
    try:
        for sheet in workbook:
            if sheet.title not in t.sheetnames: continue
            for row in sheet:
                for cell in row:
                    tc=t[sheet.title][cell.coordinate]
                    if tc.value is None and cell.data_type!='f' and number(cell.value) is not None:
                        mutation={'sheet':sheet.title,'cell':cell.coordinate,'before':cell.value,'after':float(number(cell.value)+1)}
                        cell.value=mutation['after']
                        break
                if mutation: break
            if mutation: break
        if mutation is None:
            raise InfraError('NO_SAFE_NUMERIC_MOCK_MUTATION')
        output=Path(output)
        raw=output.with_name('mock-fresh-raw.xlsx')
        save(workbook,raw)
        recalc.recalc(raw,output)
        return mutation
    finally:
        workbook.close()
        t.close()

def run_suite(receipt,output,soffice,cache_dir):
    bundle=Bundle(receipt)
    output=Path(output)
    output.mkdir(parents=True,exist_ok=True)
    recalc=Recalculator(soffice,timeout=300,cache_dir=cache_dir)
    tasks=task_inputs(bundle)
    reports,all_blocks,repairs,blind_rows=[],[],[],[]
    # The binder is shared and hash-identical across tasks; extract once, retain per-task provenance.
    shared_index=None
    input_hashes={str(p.relative_to(bundle.root)):sha256(p) for p in bundle.paths}
    for task in tasks:
        task_dir=output/task['id']
        task_dir.mkdir(exist_ok=True)
        print(task['id']+' start',flush=True)
        original=sha256(task['w0'])
        if shared_index is None:
            shared_index=extract_files(task['D'],task['D_root'])
            shared_index.save(output/'evidence_index.json')
            write_json(output/'extract_coverage.json',{'files':len(task['D']),'records':len(shared_index.records),
                'failures':shared_index.failures,'unreadable_files':len({r['file'] for r in shared_index.failures})})
        index=shared_index
        procedure=task['instruction'].read_text(encoding='utf-8-sig')
        fresh=task_dir/'MOCK_FRESH.xlsx'
        mutation=mock_fresh(task['template'],task['w0'],fresh,recalc)
        write_json(task_dir/'MOCK_FRESH_PROVENANCE.json',{'kind':'CANNED_SYNTHETIC_MUTATION_FOR_B0_ONLY',
            'not_E2_FRESH':True,'source_hash':original,'mutation':mutation})
        b1=task_dir/'B1-NEW'
        reports.append(run_passthrough(task['id'],'B1-NEW',task['w0'],b1,MockLLM(),procedure))
        reports.append(run_passthrough(task['id'],'B0',task['w0'],task_dir/'B0'))
        reports.append(run_passthrough(task['id'],'FRESH',fresh,task_dir/'FRESH'))
        for condition in ('M','M_R','B4E'):
            llm=MockLLM()
            report=run_eir(task['id'],task['template'],task['w0'],fresh,index,llm,recalc,task_dir/condition,
                condition,b1/'workbook.xlsx',procedure)
            reports.append({key:value for key,value in report.items() if key not in ('blocks','latent')})
            write_json(task_dir/condition/'mock_calls.json',llm.calls)
            if report['status']!='OK': raise InfraError(condition+':'+report.get('reason','INFRA'))
            for block in report.get('blocks',[]):
                all_blocks.append({'task_id':task['id'],'block_id':block.id,'condition':condition,
                                   'changes':[asdict(c) for c in block.changes],'ambiguous':block.ambiguous})
            for row in report['decisions']:
                if row['decision']=='REPAIR': repairs.append({'task_id':task['id'],**row})
                blind_rows.append({**row,'phase':condition})
            for row in report.get('blind_check',[]):
                matching=next((d for d in report['decisions'] if d['block_id']==row.get('block_id')),None)
                if matching: blind_rows.append({**row,'fresh_label':matching.get('fresh_label'),'phase':condition})
            for ablation in ('ABL-NOGATE','ABL-NOCHECK','ABL-SELFCONF') if condition!='B4E' else ('NAIVE-MERGE',):
                write_json(task_dir/condition/(ablation+'.json'),offline_ablation(report['decisions'],ablation))
        for mode in ('invalid_json','missing_choice','missing_citation','wrong_file'):
            bad=run_eir(task['id'],task['template'],task['w0'],fresh,index,MockLLM(mode),recalc,task_dir/('BAD-'+mode),procedure=procedure)
            if bad['status']!='OK' or any(d['decision']=='REPAIR' for d in bad['decisions']):
                raise InfraError('MALFORMED_MOCK_NOT_SAFE:'+mode)
            reports.append({'task_id':task['id'],'condition':'BAD-'+mode,'status':bad['status'],'label':bad['label']})
        for blind_values in (False,True):
            reports.append(run_b2(task['id'],task['template'],task['w0'],index,MockLLM(),recalc,
                task_dir/('B2-LV-BLIND' if blind_values else 'B2-LV'),blind_values,procedure))
        reports.append(run_merge(task['id'],task['w0'],fresh,task_dir/'MERGE-AGENT',MockLLM(),index,procedure))
        reports.append(run_b5(task['id'],task['w0'],task_dir/'B5',MockLLM(),procedure))
        b3=task_dir/'B3'
        b3.mkdir(exist_ok=True)
        clean=run_b3(task['template'],task['w0'],b3/'clean.xlsx',recalc)
        second_clean=run_b3(task['template'],b3/'clean.xlsx',b3/'clean-repeat.xlsx',recalc)
        planted=inject(task['template'],task['w0'],b3/'injected.xlsx',recalc)
        repaired=run_b3(task['template'],b3/'injected.xlsx',b3/'corrected.xlsx',recalc)
        before=recalc.recalc(task['w0'],b3/'base-recalculated.xlsx')
        after=read(b3/'corrected.xlsx')
        from d4.extract.normalize import equivalent
        fixed=sum(equivalent(p['expected_numeric'],after.cell(p['sheet'],p['cell']).value,after.cell(p['sheet'],p['cell']).number_format) and
                  p['expected_formula']==after.cell(p['sheet'],p['cell']).formula for p in planted)
        b3_report={'task_id':task['id'],'condition':'B3','status':'OK','planted':len(planted),'fixed':fixed,
                   'fraction':fixed/len(planted) if planted else None,'clean_unchanged':sha256(b3/'clean-repeat.xlsx')==sha256(b3/'clean.xlsx'),
                   'unmodified_w0_unchanged':sha256(b3/'clean.xlsx')==original,
                   'clean':clean,'repairs':repaired,'injector_log':planted}
        write_json(b3/'decisions.json',b3_report)
        reports.append(b3_report)
        if sha256(task['w0'])!=original: raise InfraError('W0_MODIFIED')
        print(task['id']+' done',flush=True)
    unique={(r['task_id'],r['block_id']):r for r in all_blocks if r['condition']=='M'}
    alignment_packet(list(unique.values()),output/'ALIGNMENT_PACKET.json')
    evidence_packet(repairs,output/'EVIDENCE_PACKET.json')
    write_json(output/'BLIND_CHECK_REPORT.json',blind_check_report(blind_rows))
    write_json(output/'INPUT_HASHES.json',input_hashes)
    write_json(output/'SUITE_REPORT.json',{'phase':'B0','mock_only':True,'task_count':len(tasks),
        'reports':reports,'cost_usd':'0','libreoffice':recalc.version(),'receipt_sha256':sha256(receipt)})
    return reports

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--receipt',required=True)
    parser.add_argument('--output',required=True)
    parser.add_argument('--soffice',required=True)
    parser.add_argument('--cache',required=True)
    args=parser.parse_args()
    run_suite(args.receipt,args.output,args.soffice,args.cache)
