"""Controller independent recomputation from the original numeric review CSV."""
import csv,hashlib,json,statistics
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SOURCE=Path(r'D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\W2\review_inspection.csv')
cols={'prompt_tokens':'prompt_tokens_sum','cached_tokens':'cached_tokens_sum','completion_tokens':'completion_tokens_sum','model_calls':'model_calls','cost_usd':'cost_usd'}
models=['gpt-5.6-terra','gpt-5.6-sol']
source={m:[] for m in models}
with SOURCE.open(encoding='utf-8-sig',newline='') as f:
    for r in csv.DictReader(f):
        if r['model'] in source:source[r['model']].append({k:float(r[v]) if r[v] else None for k,v in cols.items()})
with (ROOT/'COST'/'token_profile.csv').open(encoding='utf-8',newline='') as f:
    outputs={r['model']:r for r in csv.DictReader(f) if r['workload']=='review' and r['model'] in models}
checks=[]
for m in models:
    for metric in cols:
        vals=[r[metric] for r in source[m] if r[metric] is not None]
        actual=statistics.median(vals);reported=float(outputs[m][metric+'_median'])
        checks.append(dict(model=m,metric=metric,source_n=len(vals),recomputed_median=actual,reported_median=reported,status='PASS' if abs(actual-reported)<1e-10 else 'FAIL'))
result=dict(generated=datetime.now(timezone.utc).isoformat(),source=str(SOURCE),source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),checks=checks,status='PASS' if all(c['status']=='PASS' for c in checks) else 'FAIL')
(ROOT/'T7_INDEPENDENT_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
