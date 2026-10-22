"""Runnable DEV baseline paths; all model dependencies have mock implementations."""
from dataclasses import replace, asdict
from pathlib import Path
import json
import shutil
import tempfile

from d4.common import load_params, write_json, sha256, StopError, InfraError
from d4.align import align, blind
from d4.evidence import validate_decision, check
from d4.patch import workbook_label, apply_blocks
from d4.workbook import WorkbookView, read, save, metadata_normalize

def _dev(task):
    if not task.startswith('manufacturing_v1_01_'):
        raise StopError('DEV_ONLY')

def run_passthrough(task, condition, source, output_dir, llm=None, procedure=''):
    _dev(task)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True,exist_ok=True)
    target = output_dir/'workbook.xlsx'
    if llm:
        with tempfile.TemporaryDirectory(dir=output_dir) as temporary:
            staged=Path(temporary)/'input.xlsx'
            shutil.copyfile(source,staged)
            receipt=llm.review(staged,target,{'procedure':procedure})
        read(target,require_cache=False)
    else:
        receipt={'status':'B0_IDENTITY','cost':'0'}
    if llm is None: shutil.copyfile(source,target)
    report = {'task_id':task,'condition':condition,'status':'OK','receipt':receipt,'output_hash':sha256(target)}
    write_json(output_dir/'decisions.json',report)
    return report

def run_b5(task, w0, output_dir, llm, procedure='', params=None):
    _dev(task)
    params = params or load_params()
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True,exist_ok=True)
    current, rounds = Path(w0), []
    for r in range(1, params['b5']['rounds']+1):
        target = output_dir/f'r{r}.xlsx'
        with tempfile.TemporaryDirectory(dir=output_dir) as temporary:
            staged=Path(temporary)/'input.xlsx'
            shutil.copyfile(current,staged)
            receipt = llm.review(staged,target,{'procedure':procedure,'prompt_kind':'OFFICIAL_FAB_REVIEW','round':r})
        read(target,require_cache=False)
        rounds.append({'round':r,'input_hash':sha256(current),'output_hash':sha256(target),'receipt':receipt})
        current = target
    report = {'task_id':task,'condition':'B5','rounds':rounds,
              'outputs':{f'r{r}':sha256(output_dir/f'r{r}.xlsx') for r in params['b5']['outputs']},'status':'OK'}
    write_json(output_dir/'decisions.json',report)
    return report

def _fail_closed(function,base_argument,condition):
    import functools
    import inspect
    @functools.wraps(function)
    def run(*args,**kwargs):
        bound=inspect.signature(function).bind(*args,**kwargs)
        bound.apply_defaults()
        try:
            return function(*args,**kwargs)
        except StopError:
            raise
        except Exception as exc:
            output=Path(bound.arguments['output_dir'])
            output.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(bound.arguments[base_argument],output/'workbook.xlsx')
            report={'task_id':bound.arguments['task'],'condition':condition,'status':'INFRA_FAIL',
                    'label':'ESCALATE','reason':type(exc).__name__,'output_hash':sha256(output/'workbook.xlsx')}
            write_json(output/'decisions.json',report)
            return report
    return run

def run_merge(task, w0, fresh, output_dir, llm, index, procedure='', params=None):
    _dev(task)
    from d4.common import digest
    params = params or load_params()
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True,exist_ok=True)
    fresh_label = 'A' if int(digest([task,params['seeds']['blind']])[-1],16)%2 else 'B'
    candidates = {}
    for label in ('A','B'):
        path = output_dir/f'candidate_{label}.xlsx'
        metadata_normalize(fresh if label == fresh_label else w0,path)
        candidates[label] = path
    # Candidate names have no source names. The adapter receives both files, D, and P.
    target = output_dir/'workbook.xlsx'
    receipt = llm.review(candidates['A'],target,{'candidate_A':str(candidates['A']),
        'candidate_B':str(candidates['B']),'D':[asdict(r) for r in index.records],
        'procedure':procedure,'instruction':'Reconcile both candidates against evidence, preserve correct work, submit one workbook.'})
    read(target,require_cache=False)
    report = {'task_id':task,'condition':'MERGE-AGENT','status':'OK', 'fresh_label':fresh_label,
              'candidate_hashes':{k:sha256(v) for k,v in candidates.items()}, 'output_hash':sha256(target),'receipt':receipt}
    write_json(output_dir/'decisions.json',report)
    return report

def verification_units(template, base, params=None):
    """Every populated answer-region or template-formula cell, grouped exactly as M."""
    masked = dict(base.cells)
    for key, cell in base.cells.items():
        t = template.cells.get(key)
        if t is None or t.value is None or t.formula:
            masked[key] = replace(cell,value='__D4_UNVERIFIED__',formula=None)
    empty = WorkbookView(base.sheets,masked,base.dimensions)
    comparison = align(template,empty,base,params=params)
    for block in comparison.blocks:
        block.changes = [replace(c,base_value=c.fresh_value,base_formula=c.fresh_formula) for c in block.changes]
    return comparison.blocks

def run_b2(task, template_path, w0, index, llm, recalculator, output_dir, blind_values=False, procedure='', params=None):
    from openpyxl import load_workbook
    _dev(task)
    params = params or load_params()
    condition = 'B2-LV-BLIND' if blind_values else 'B2-LV'
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output_dir) as tmp:
        tmp = Path(tmp)
        base = recalculator.recalc(w0,tmp/'base.xlsx')
        template = recalculator.recalc(template_path,tmp/'template.xlsx')
        units = verification_units(template,base,params)
        payloads = []
        for unit in units:
            row = {'block_id':unit.id,'labels':unit.labels,'periods':unit.periods,
                   'locations':[f'{c.sheet}!{c.base_cell}' for c in unit.changes]}
            if not blind_values:
                row['values'] = [c.base_value for c in unit.changes]
            payloads.append(row)
        conf = params['b2_lv']
        capacity = conf['units_per_batch']*conf['max_batches']
        context = {'D':[asdict(r) for r in index.records],'procedure':procedure}
        triage = llm.triage(payloads,context,capacity) if len(units)>capacity else [u.id for u in units]
        if not isinstance(triage,list) or len(set(triage))!=len(triage) or any(i not in {u.id for u in units} for i in triage):
            triage = []
        selected = triage[:capacity]
        byid = {u.id:u for u in units}
        selected_payload = [p for p in payloads if p['block_id'] in selected]
        logs, outcomes = [], {u.id:'UNRESOLVED' for u in units}
        proposals = load_workbook(tmp/'base.xlsx')
        try:
            for start in range(0,len(selected_payload),conf['units_per_batch']):
                batch = selected_payload[start:start+conf['units_per_batch']]
                answer = None
                for _ in range(1 if getattr(llm,'owns_retries',False) else params['adjudication']['attempts']):
                    try:
                        raw = llm.verify_local(batch,context)
                        raw = json.loads(raw) if isinstance(raw,str) else raw
                        ids = [p['block_id'] for p in batch]
                        if not isinstance(raw,list) or len(raw)!=len(ids) or any(not isinstance(r,dict) for r in raw) or {r.get('unit_id') for r in raw}!=set(ids):
                            raise ValueError('INVALID_LOCAL_BATCH')
                        answer = raw
                        break
                    except StopError: raise
                    except (ValueError,TypeError,KeyError): pass
                if answer is None:
                    continue
                for row in answer:
                    unit = byid[row['unit_id']]
                    outcome, reason, support = 'UNRESOLVED','',None
                    try:
                        if unit.ambiguous: raise ValueError('ALIGN_AMBIGUOUS')
                        validate_decision({**row,'forced_choice':'A','verdict':'A_SUPPORTED' if row.get('verdict')=='SUPPORTED' else 'CANNOT_DETERMINE'})
                        if row.get('verdict') == 'SUPPORTED':
                            outcome = 'ACCEPT'
                        elif row.get('verdict') == 'CONTRADICTED':
                            proposed = row['proposed_value']
                            if len(unit.changes)==1 and not isinstance(proposed,dict):
                                proposed = {f'{unit.changes[0].sheet}!{unit.changes[0].base_cell}':proposed}
                            locations = {f'{c.sheet}!{c.base_cell}' for c in unit.changes}
                            if not isinstance(proposed,dict) or set(proposed)!=locations:
                                raise ValueError('BLOCK_PROPOSAL_INCOMPLETE')
                            if any(isinstance(v,str) and v.startswith('=') for v in proposed.values()):
                                raise ValueError('PROPOSED_VALUE_MUST_BE_LITERAL')
                            adapted = {**row,'forced_choice':'B','verdict':'B_SUPPORTED'}
                            validate_decision(adapted)
                            payload = {'A':[{'value':c.base_value} for c in unit.changes],
                                       'B':[{'value':proposed[f'{c.sheet}!{c.base_cell}']} for c in unit.changes]}
                            support = check(adapted,unit,index,payload,llm.text_support)
                            if support.after == 'STRONG':
                                outcome = 'REPAIR'
                                for c in unit.changes:
                                    proposals[c.sheet][c.base_cell] = proposed[f'{c.sheet}!{c.base_cell}']
                        elif row.get('verdict') != 'CANNOT_DETERMINE':
                            raise ValueError('LOCAL_VERDICT_INVALID')
                    except (ValueError,TypeError,KeyError) as exc:
                        reason = str(exc)
                    outcomes[unit.id] = outcome
                    logs.append({'block_id':unit.id,'decision':outcome,'raw':row,'reason':reason,
                                 'evidence_check':asdict(support) if support else None})
            save(proposals,tmp/'proposal.xlsx')
            # Candidate values are patch sources; source positions are identical to W0.
            units = [replace(u,changes=[replace(c,fresh_cell=c.base_cell) for c in u.changes]) for u in units]
            outcomes, failures = apply_blocks(tmp/'base.xlsx',tmp/'proposal.xlsx',units,outcomes,output_dir/'workbook.xlsx',recalculator)
            if all(v!='REPAIR' for v in outcomes.values()):
                shutil.copyfile(w0,output_dir/'workbook.xlsx')
        finally:
            proposals.close()
        report = {'task_id':task,'condition':condition,'status':'OK','label':workbook_label(outcomes.values()),
                  'coverage':{'verified':len(selected),'total':len(units),'fraction':len(selected)/len(units) if units else None},
                  'triage':triage,'decisions':logs,'outcomes':outcomes,'patch_failures':failures,
                  'budget_calibrated':False,'output_hash':sha256(output_dir/'workbook.xlsx')}
    write_json(output_dir/'decisions.json',report)
    return report

run_b5=_fail_closed(run_b5,'w0','B5')
run_merge=_fail_closed(run_merge,'w0','MERGE-AGENT')
run_b2=_fail_closed(run_b2,'w0','B2-LV')
run_passthrough=_fail_closed(run_passthrough,'source','PASSTHROUGH')
