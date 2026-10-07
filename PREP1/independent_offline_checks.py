"""Controller checks: hashes/counts only for rubric; no outcomes or workbook cells."""
import csv,hashlib,json,random,sys,tomllib
from datetime import datetime,timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent
FAB=Path(r'D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with (OUT/'DATA'/'pairing.csv').open(encoding='utf-8-sig',newline='') as f:pairs=list(csv.DictReader(f))
chosen=random.Random(20261008).sample(pairs,5)
pair_checks=[]
def rubric_hash(path):
    value=json.loads(path.read_bytes());value.pop('task_id',None)
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode('utf-8')).hexdigest()
for row in chosen:
    base=row['base_task'];review=row.get('review_task_id',base+'_review')
    actual=[sha(FAB/row['review_template_path']),sha(FAB/row['completion_template_path']),rubric_hash(FAB/'data'/'fab'/'review_tasks'/review/'tests'/'rubric.json'),rubric_hash(FAB/'data'/'fab'/'tasks'/base/'tests'/'rubric.json')]
    expected=[row[k] for k in ['review_template_sha256','completion_template_sha256','review_rubric_sha256_mod_task_id','completion_rubric_sha256_mod_task_id']]
    pair_checks.append(dict(review_task_id=review,template_hashes_match=actual[:2]==expected[:2],rubric_hashes_match=actual[2:]==expected[2:],template_equal=actual[0]==actual[1],rubric_equal_mod_task_id=actual[2]==actual[3],classification='HIDDEN-RUBRIC-DERIVED',status='PASS' if actual==expected else 'FAIL'))

# Exactly the requested draw, independently implemented from its literal prompt.
import random
mfg = sorted(['manufacturing_v1_01', 'manufacturing_v1_02', 'manufacturing_v1_03'])
stf = sorted(['staffing_v1_01', 'staffing_v1_02', 'staffing_v1_03'])
rng = random.Random(20261007)
dev = rng.choice(mfg)
mfg_rest = [b for b in mfg if b != dev]
pilot = [rng.choice(mfg_rest), rng.choice(stf)]
final = [b for b in mfg_rest if b not in pilot] + [b for b in stf if b not in pilot]
draw={'development':[dev],'pilot':pilot,'final':final}
manifest=json.loads((OUT/'SPLIT'/'SPLIT_MANIFEST_DRAFT.json').read_text(encoding='utf-8'))
taskids={};counts={}
for name,binders in draw.items():
    taskids[name]={b:{'completion':[],'review':[]} for b in binders}
    for catalog,setting in [('tasks','completion'),('review_tasks','review')]:
        for p in sorted((FAB/'data'/'fab'/catalog).glob('*/task.toml')):
            binder=tomllib.loads(p.read_text(encoding='utf-8'))['metadata']['binder']
            if binder in binders:taskids[name][binder][setting].append(p.parent.name)
    counts[name]=sum(len(v['review']) for v in taskids[name].values())
split_check=dict(python=sys.version.split()[0],binders=draw,counts=counts,binders_match=draw==manifest['binders'],taskids_match=taskids==manifest['taskids'],status='PASS' if draw==manifest['binders'] and taskids==manifest['taskids'] and list(counts.values())==[8,15,22] else 'FAIL')
refs=json.loads((OUT/'HARNESS'/'references.json').read_text(encoding='utf-8'))['references']
refchecks=[]
for ref in refs:
    p=Path(ref['path']);lines=p.read_text(encoding='utf-8').splitlines();a,b=ref['line_start'],ref['line_end']
    refchecks.append({**ref,'source_sha256':sha(p),'status':'PASS' if 1<=a<=b<=len(lines) else 'FAIL'})
result=dict(generated=datetime.now(timezone.utc).isoformat(),classification='HIDDEN-RUBRIC-DERIVED: T3 sample only; evaluator metadata',T3_sample_seed=20261008,T3_pair_checks=pair_checks,T4=split_check,T6_reference_checks=refchecks,T6_acceptance='Controller read all cited code spans in tool output; request-count, exact batch route and instruction-path corrections rechecked after the one allowed retry.')
(OUT/'INDEPENDENT_OFFLINE_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'T3_sample':{x['review_task_id']:x['status'] for x in pair_checks},'T4':split_check,'T6_ref_count':len(refchecks),'T6_all_valid':all(r['status']=='PASS' for r in refchecks)}))
