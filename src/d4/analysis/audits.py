"""Build-side DEV audit packets; no evaluator criteria, verdicts, or labels are read."""
from collections import defaultdict
from pathlib import Path
import csv
import random
from scipy.stats import beta

from d4.common import load_params, digest, write_json

def alignment_packet(task_blocks,output,params=None):
    params=params or load_params()
    pool=sorted(task_blocks,key=lambda r:(r['task_id'],r['block_id']))
    count=params['audits']['alignment_blocks']
    selected=random.Random(params['seeds']['alignment_audit']).sample(pool,min(count,len(pool)))
    packet=[]
    for row in selected:
        packet.append({'item_id':digest([row['task_id'],row['block_id'],'alignment'])[:16],
                       **row,'label':''})
    write_json(output,{'kind':'ALIGNMENT_BY_D','seed':params['seeds']['alignment_audit'],
                       'target':params['audits']['alignment_min'],'requested':count,'available':len(pool),'sample':packet,
                       'status':'READY' if len(pool)>=count else 'INSUFFICIENT_BLOCKS'})
    return packet

def evidence_packet(repairs,output,params=None):
    params=params or load_params()
    strata=defaultdict(list)
    for row in repairs:
        if row.get('decision')=='REPAIR':
            strata[row['evidence_type']].append(row)
    rng=random.Random(params['seeds']['alignment_audit'])
    for rows in strata.values():
        rows.sort(key=lambda r:(r['task_id'],r['block_id']))
        rng.shuffle(rows)
    selected=[]
    count=params['audits']['evidence_repairs']
    while len(selected)<count and any(strata.values()):
        for kind in sorted(strata):
            if strata[kind] and len(selected)<count:
                selected.append(strata[kind].pop())
    # Remove condition and adjudicator claims from grader view; labels join by item_id later.
    packet=[]
    for row in selected:
        packet.append({'item_id':digest([row['task_id'],row['block_id'],'evidence'])[:16],
                       'locations':row.get('locations',[]),'before':row.get('before',[]),'after':row.get('after',[]),
                       'citations':row.get('citations',[]),'evidence_type':row['evidence_type'],
                       'scope':row.get('scope','unknown'),'support_label':'','false_reject_label':''})
    write_json(output,{'kind':'EVIDENCE_BY_D','graders':2,'requested':count,'available':len(packet),'sample':packet,
                       'status':'READY' if len(packet)==count else 'ALL_AVAILABLE_FEWER_THAN_30'})
    return packet

def binomial_interval(successes,total,confidence=None):
    confidence=load_params()['audits']['confidence'] if confidence is None else confidence
    if total<=0: return {'lower':None,'upper':None,'n':0}
    alpha=1-confidence
    lower=0. if successes==0 else float(beta.ppf(alpha/2,successes,total-successes+1))
    upper=1. if successes==total else float(beta.ppf(1-alpha/2,successes+1,total-successes))
    return {'lower':lower,'upper':upper,'n':total}

def blind_check_report(rows):
    guesses=[r for r in rows if 'fresh_guess' in r]
    valid=[r for r in guesses if r.get('fresh_guess') in ('A','B') and r.get('fresh_label') in ('A','B')]
    expected=len({(r.get('phase'),r.get('block_id')) for r in rows if r.get('fresh_label') in ('A','B')})
    successes=sum(r['fresh_guess']==r['fresh_label'] for r in valid)
    phases=defaultdict(list)
    for row in rows:
        if row.get('forced_choice') in ('A','B'):
            phases[row.get('phase','unknown')].append(row['forced_choice']=='A')
    return {'accuracy':successes/len(valid) if valid else None,'ci':binomial_interval(successes,len(valid)),
            'p_choose_A_by_phase':{phase:sum(values)/len(values) for phase,values in sorted(phases.items())},
            'invalid_or_missing':max(expected,len(guesses))-len(valid),'requested_blocks':expected,'synthetic_or_mock':True}

def scope_error_rates(labels):
    grouped=defaultdict(list)
    for row in labels:
        if row.get('support_label') not in ('SUPPORTED','UNSUPPORTED'):
            raise ValueError('HUMAN_LABEL_SCHEMA_INVALID')
        grouped[row['scope']].append(row)
    output={}
    for scope,rows in sorted(grouped.items()):
        good=[r for r in rows if r['support_label']=='SUPPORTED']
        bad=[r for r in rows if r['support_label']=='UNSUPPORTED']
        output[scope]={'false_reject':sum(not r['gate_passed'] for r in good)/len(good) if good else None,
                       'false_support':sum(r['gate_passed'] for r in bad)/len(bad) if bad else None,
                       'supported_n':len(good),'unsupported_n':len(bad)}
    return output
