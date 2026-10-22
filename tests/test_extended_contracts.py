from pathlib import Path
import copy
import json
import pytest
from openpyxl import Workbook,load_workbook
from d4.common import load_params,sha256
from d4.workbook import save,read
from d4.align import align,blind
from d4.llm.mock import MockLLM
from d4.arms import run_eir
from d4.baselines import run_b3,inject,run_b2
from d4.extract import EvidenceIndex,Record
from d4.llm.client import Client,SessionAdapter,HTTPResponse
from d4.llm.ledger import SpendLedger
from d4.analysis import sign_flip,inversion_ci
from d4.analysis.audits import alignment_packet,evidence_packet,scope_error_rates,blind_check_report

@pytest.mark.recalc
def test_supported_repair_agrees_in_both_orders(pair,tmp_path,recalc):
    template,base,fresh=pair
    citation={'file':'source.txt','page_or_sheet':'1','cell_or_line':'1','quote':'Cash 15 Total 35'}
    class Supported(MockLLM):
        def adjudicate(self,blocks,context):
            self._record('adjudication',{'blocks':blocks,'context':context})
            output=[]
            for block in blocks:
                choice=next(label for label in ('A','B') if any(str(c['value'])=='15' for c in block[label]))
                output.append({'block_id':block['block_id'],'forced_choice':choice,'verdict':choice+'_SUPPORTED',
                    'evidence_level':'STRONG','self_confidence':'HIGH','evidence_type':'VALUE','citations':[citation]})
            return output
    index=EvidenceIndex([Record('source.txt','1','1','Cash 15 Total 35',kind='text')])
    report=run_eir('manufacturing_v1_01_cash',template,base,fresh,index,Supported(),recalc,tmp_path/'supported')
    assert report['status']=='OK' and report['label']=='REPAIR'
    assert read(tmp_path/'supported/workbook.xlsx').cell('Work','B2').value==15

@pytest.mark.recalc
def test_b2_can_propose_a_third_value(pair,tmp_path,recalc):
    template,base,_=pair
    class Local(MockLLM):
        def verify_local(self,units,context):
            return [{'unit_id':u['block_id'],'verdict':'CONTRADICTED','proposed_value':{location: {'Work!B2':17,'Work!B3':20,'Work!B4':37}[location] for location in u['locations']},
                     'evidence_level':'STRONG','self_confidence':'HIGH','evidence_type':'VALUE',
                     'citations':[{'file':'D.txt','page_or_sheet':'1','cell_or_line':'1','quote':'Cash 17 Debt 20 Total 37'}]} for u in units]
    index=EvidenceIndex([Record('D.txt','1','1','Cash 17 Debt 20 Total 37',kind='text')])
    report=run_b2('manufacturing_v1_01_cash',template,base,index,Local(),recalc,tmp_path/'local')
    assert report['status']=='OK' and report['label']=='REPAIR'
    assert read(tmp_path/'local/workbook.xlsx').cell('Work','B2').value==17

@pytest.mark.recalc
def test_b3_three_arithmetic_fault_types_and_equivalent_formula(tmp_path,recalc):
    wb=Workbook();wb.active.title='Detail'
    for coord,value in {'A1':1,'B1':2,'C1':'=SUM(A1:B1)','A2':3,'B2':4,'C2':'=SUM(A2:B2)',
                        'A3':'=SUM(A1:A2)','B3':'=A3*2'}.items(): wb['Detail'][coord]=value
    wb.create_sheet('Lead')['A1']='=Detail!C1+Detail!C2'
    save(wb,tmp_path/'template.xlsx')
    recalc.recalc(tmp_path/'template.xlsx',tmp_path/'clean.xlsx')
    planted=inject(tmp_path/'template.xlsx',tmp_path/'clean.xlsx',tmp_path/'injected.xlsx',recalc)
    assert {'footing','cross_footing','formula','cross_sheet'}<={r['kind'] for r in planted}
    run_b3(tmp_path/'template.xlsx',tmp_path/'injected.xlsx',tmp_path/'corrected.xlsx',recalc)
    corrected=read(tmp_path/'corrected.xlsx')
    assert corrected.cell('Lead','A1').value==10 and corrected.cell('Detail','B3').value==8
    wb=load_workbook(tmp_path/'clean.xlsx');wb['Detail']['C1']='=A1+B1'
    save(wb,tmp_path/'equivalent-raw.xlsx');wb.close()
    recalc.recalc(tmp_path/'equivalent-raw.xlsx',tmp_path/'equivalent.xlsx')
    result=run_b3(tmp_path/'template.xlsx',tmp_path/'equivalent.xlsx',tmp_path/'same.xlsx',recalc)
    assert not result['repairs'] and sha256(tmp_path/'same.xlsx')==sha256(tmp_path/'equivalent.xlsx')

def test_session_adapter_has_one_retry_layer_and_no_history(tmp_path):
    calls=[]
    def transport(payload,key,timeout):
        calls.append(payload)
        return HTTPResponse(200,json.dumps({'id':str(len(calls)),'provider':'OpenAI','usage':{'cost':.001},
            'choices':[{'message':{'content':'{"choice":"A"}'},'finish_reason':'stop'}]}).encode())
    client=Client(SpendLedger(tmp_path/'ledger.sqlite','writer'),transport=transport)
    adapter=SessionAdapter(client,'.1')
    assert adapter.text_support('first',['a'],['b'])=='A'
    assert adapter.text_support('second',['c'],['d'])=='A'
    assert len(calls)==2 and all(len(c['messages'])==2 for c in calls)
    assert 'first' not in calls[1]['messages'][1]['content']

@pytest.mark.synthetic
def test_monte_carlo_branch_uses_required_draws():
    d=[1,-1]*8+[1];e=[2]*17
    a=sign_flip(d,e)
    assert not a['exact'] and a['flips']>=100000
    assert a==sign_flip(d,e)
    assert inversion_ci(d,e)==inversion_ci(d,e)

def test_audit_packets_deterministic_and_empty_samples_honest(tmp_path):
    rows=[{'task_id':'manufacturing_v1_01_cash','block_id':str(i),'condition':'M','changes':[]} for i in range(60)]
    a=alignment_packet(rows,tmp_path/'alignment1.json')
    b=alignment_packet(rows,tmp_path/'alignment2.json')
    assert a==b and len(a)==50
    assert evidence_packet([],tmp_path/'empty.json')==[]
    assert json.loads((tmp_path/'empty.json').read_text())['available']==0
    rates=scope_error_rates([{'scope':'same_page','support_label':'SUPPORTED','gate_passed':False},
                            {'scope':'same_page','support_label':'UNSUPPORTED','gate_passed':True}])
    assert rates['same_page']['false_reject']==1 and rates['same_page']['false_support']==1

def test_blind_report_distinguishes_choices_from_guess_failures():
    report=blind_check_report([{'phase':'M','block_id':'x','fresh_label':'A','forced_choice':'B'},
                              {'phase':'M','block_id':'x','fresh_label':'A','fresh_guess':'A'}])
    assert report['invalid_or_missing']==0 and report['accuracy']==1 and report['p_choose_A_by_phase']['M']==0

def test_cost_accounting_and_budget_selection():
    from d4.analysis.costs import full_costs,choose_b5_level,b2_budget_count
    result=full_costs({'fresh':.03,'b1':.02,'m_adjudication':.04,'mr_adjudication':.05,'merge':.06})
    assert str(result['M'])=='0.07' and str(result['M_R'])=='0.10'
    assert choose_b5_level([.10,.10],[.08,.08],[.14,.14])==2
    assert b2_budget_count(.10,.02,.03,10)==3
    with pytest.raises(ValueError): full_costs({'fresh':None})

@pytest.mark.recalc
def test_b3_recalculates_until_masked_errors_are_exposed(tmp_path,recalc):
    wb=Workbook();sheet=wb.active
    sheet['A1']=10;sheet['A2']='=A1*2';sheet['A3']='=A2+5'
    save(wb,tmp_path/'template.xlsx')
    sheet['A2']='=(A1*2)-3';sheet['A3']='=(A2+5)+3'
    save(wb,tmp_path/'broken-raw.xlsx');wb.close()
    recalc.recalc(tmp_path/'broken-raw.xlsx',tmp_path/'broken.xlsx')
    # A3 initially looks correct: the two arithmetic faults cancel.
    assert read(tmp_path/'broken.xlsx').cell('Sheet','A3').value==25
    result=run_b3(tmp_path/'template.xlsx',tmp_path/'broken.xlsx',tmp_path/'fixed.xlsx',recalc)
    view=read(tmp_path/'fixed.xlsx')
    assert view.cell('Sheet','A2').value==20 and view.cell('Sheet','A3').value==25
    assert view.cell('Sheet','A3').formula=='=A2+5'
    assert max(r['iteration'] for r in result['repairs'])>=2

def test_bundle_rejects_a_forged_root_before_reading_data(tmp_path):
    from d4.cli.bundle import Bundle
    from d4.common import StopError
    receipt=tmp_path/'receipt.json'
    receipt.write_text(json.dumps({'ruling':'28b','promotion':{'final_share_root':str(tmp_path/'outside')}}))
    with pytest.raises(StopError,match='OUTSIDE_APPROVED_SHARE'): Bundle(receipt)

def test_shared_d_payload_fingerprint_is_stable():
    from d4.common import digest
    index=EvidenceIndex([Record('D.txt','1','1','synthetic source')])
    assert index.payload is index.payload
    assert index.payload.sha256==digest(index.payload)

@pytest.mark.recalc
def test_b3_stops_safely_if_a_recalculation_makes_no_progress(tmp_path,recalc):
    import shutil
    wb=Workbook();wb.active['A1']=10;wb.active['A2']='=A1*2'
    save(wb,tmp_path/'template.xlsx')
    wb.active['A2']='=A1*2+3';save(wb,tmp_path/'raw-bad.xlsx');wb.close()
    recalc.recalc(tmp_path/'raw-bad.xlsx',tmp_path/'bad.xlsx')
    class NoProgress:
        def recalc(self,source,target):
            if Path(source).name.startswith('raw-'):
                shutil.copyfile(tmp_path/'bad.xlsx',target)
                return read(target)
            return recalc.recalc(source,target)
    result=run_b3(tmp_path/'template.xlsx',tmp_path/'bad.xlsx',tmp_path/'kept.xlsx',NoProgress())
    assert result['unresolved'] and sha256(tmp_path/'kept.xlsx')==sha256(tmp_path/'bad.xlsx')
