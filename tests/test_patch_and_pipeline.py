from pathlib import Path
import pytest
from openpyxl import load_workbook
from d4.align import align,blind,Block,Change
from d4.workbook import read,save
from d4.common import sha256,canonical
from d4.patch import decide,workbook_label,apply_blocks,offline_ablation
from d4.extract import EvidenceIndex,Record
from d4.llm.mock import MockLLM
from d4.arms import run_eir
from d4.baselines import run_b3,inject,run_b2,run_merge,run_b5

@pytest.mark.parametrize('choice,level,swap,verdict,outcome',[
 ('A','NONE',False,'CANNOT_DETERMINE','ACCEPT'),('B','STRONG',True,'B_SUPPORTED','REPAIR'),
 ('B','WEAK',True,'B_SUPPORTED','UNRESOLVED'),('B','STRONG',False,'B_SUPPORTED','UNRESOLVED'),
 ('B','STRONG',True,'A_SUPPORTED','UNRESOLVED')])
def test_decision_table(choice,level,swap,verdict,outcome):
    assert decide({'forced_choice':choice,'verdict':verdict},'B',level,swap)==outcome

@pytest.mark.parametrize('decisions,label',[([], 'ACCEPT_SCOPED'),(['ACCEPT'],'ACCEPT_SCOPED'),
 (['ACCEPT','REPAIR'],'REPAIR'),(['REPAIR','UNRESOLVED'],'ESCALATE')])
def test_workbook_table(decisions,label): assert workbook_label(decisions)==label

@pytest.mark.recalc
def test_transactional_repair_and_rollback(pair,tmp_path,recalc):
    template,base,fresh=pair
    original=sha256(base)
    comparison=align(read(template),read(base),read(fresh))
    decisions={b.id:'REPAIR' for b in comparison.blocks}
    outcomes,failures=apply_blocks(base,fresh,comparison.blocks,decisions,tmp_path/'fixed.xlsx',recalc)
    assert not failures and set(outcomes.values())=={'REPAIR'}
    assert read(tmp_path/'fixed.xlsx').cell('Work','B2').value==15
    assert sha256(base)==original
    workbook=load_workbook(fresh)
    workbook['Work']['B2']='=#REF!'
    save(workbook,tmp_path/'broken.xlsx')
    outcomes,failures=apply_blocks(base,tmp_path/'broken.xlsx',comparison.blocks,decisions,tmp_path/'rollback.xlsx',recalc)
    assert set(outcomes.values())=={'UNRESOLVED'} and failures
    assert sha256(tmp_path/'rollback.xlsx')==original

@pytest.mark.recalc
@pytest.mark.parametrize('mode',['invalid_json','missing_choice','missing_citation','wrong_file'])
def test_bad_answers_never_change_workbook(pair,tmp_path,recalc,mode):
    template,base,fresh=pair
    report=run_eir('manufacturing_v1_01_cash',template,base,fresh,EvidenceIndex(),MockLLM(mode),recalc,tmp_path/mode)
    assert report['status']=='OK' and report['label']=='ESCALATE'
    assert all(d['decision']!='REPAIR' for d in report['decisions'])
    assert sha256(tmp_path/mode/'workbook.xlsx')==sha256(base)

@pytest.mark.recalc
def test_b3_injected_all_fixed_and_clean_unchanged(pair,tmp_path,recalc):
    template,base,_=pair
    clean=run_b3(template,base,tmp_path/'clean.xlsx',recalc)
    assert not clean['repairs'] and sha256(base)==sha256(tmp_path/'clean.xlsx')
    log=inject(template,base,tmp_path/'injected.xlsx',recalc)
    report=run_b3(template,tmp_path/'injected.xlsx',tmp_path/'corrected.xlsx',recalc)
    before,after=read(base),read(tmp_path/'corrected.xlsx')
    assert log and len(report['repairs'])==len(log)
    assert all(before.cell(r['sheet'],r['cell']).value==after.cell(r['sheet'],r['cell']).value for r in log)

@pytest.mark.recalc
def test_all_baseline_paths_and_no_d_boundary(pair,tmp_path,recalc):
    template,base,fresh=pair
    index=EvidenceIndex([Record('D.txt','1','1','Cash 15')])
    for condition in ('M','M_R','B4E'):
        llm=MockLLM()
        report=run_eir('manufacturing_v1_01_cash',template,base,fresh,index,llm,recalc,tmp_path/condition,condition,b1_path=base)
        assert report['status']=='OK'
        if condition=='M_R': assert report['metric_reference_hash']==sha256(base)
        if condition=='B4E':
            assert all('D' not in c['payload'].get('context',{}) for c in llm.calls if c['session']=='adjudication')
    for blind_values in (False,True):
        llm=MockLLM()
        report=run_b2('manufacturing_v1_01_cash',template,base,index,llm,recalc,tmp_path/f'local{blind_values}',blind_values)
        assert report['status']=='OK' and report['coverage']['verified']>0
        if blind_values:
            for call in llm.calls:
                if call['session'] in ('triage','local_verification'):
                    assert all('values' not in u for u in call['payload']['units'])
    assert run_b5('manufacturing_v1_01_cash',base,tmp_path/'chain',MockLLM())['outputs'].keys()=={'r2','r3'}
    assert run_merge('manufacturing_v1_01_cash',base,fresh,tmp_path/'merge',MockLLM(),index)['status']=='OK'

def test_offline_pure_and_ambiguous_preserved():
    rows=[{'block_id':'x','forced_choice':'B','fresh_label':'B','evidence_before':'STRONG','verdict':'B_SUPPORTED',
           'self_confidence':'LOW','condition':'B4E'}]
    prior=canonical(rows)
    assert offline_ablation(rows,'ABL-NOGATE')[0]['decision']=='REPAIR'
    assert offline_ablation(rows,'ABL-NOCHECK')[0]['decision']=='REPAIR'
    assert offline_ablation(rows,'ABL-SELFCONF')[0]['decision']=='UNRESOLVED'
    assert offline_ablation(rows,'NAIVE-MERGE')[0]['decision']=='REPAIR'
    assert canonical(rows)==prior
