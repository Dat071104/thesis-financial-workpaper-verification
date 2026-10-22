"""Offline numeric usage projection only. Never emits trajectory messages/outcomes."""
import csv, gzip, hashlib, json, math, re, statistics, sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent
REVIEW = Path(r'D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\W2\review_inspection.csv')
COMP = Path(r'D:\GRADUATION_THESIS\FAB_P0_2026-10-06\A1_REPLAY\data_completion')
PRICES = OUT.parent / 'PRICES' / 'prices_snapshot.json'
FIELDS = ['workload','model','setting','task_id','attempt','prompt_tokens','cached_tokens','completion_tokens','model_calls','cost_usd','max_prompt_tokens','luna_base_usd','luna_tiered_usd','source_sha256','source']
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def num(v): return None if v in (None,'') else float(v)
def q90(v):
    a=sorted(v); pos=(len(a)-1)*.9; lo=int(pos); hi=math.ceil(pos)
    return a[lo]+(a[hi]-a[lo])*(pos-lo)

price=json.loads(PRICES.read_text(encoding='utf-8'))['models']['openai/gpt-6-luna']['pricing']
def reprice(p,c,o,tier=False):
    pr=price
    if tier:
        for override in sorted(price.get('overrides',[]),key=lambda x:x['min_prompt_tokens']):
            if p>=override['min_prompt_tokens']: pr={**price,**override}
    return (p-c)*float(pr['prompt'])+c*float(pr['input_cache_read'])+o*float(pr['completion'])

rows=[]
with REVIEW.open(encoding='utf-8-sig',newline='') as f:
    for raw in csv.DictReader(f):
        # Explicit projection: all command, replay, grading and outcome columns are discarded.
        p,c,o=(num(raw[k]) for k in ['prompt_tokens_sum','cached_tokens_sum','completion_tokens_sum'])
        maxp=num(raw['max_prompt_tokens'])
        rows.append(dict(workload='review',model=raw['model'],setting=raw['effort'],task_id=raw['task'],attempt=raw['attempt'],prompt_tokens=p,cached_tokens=c,completion_tokens=o,model_calls=num(raw['model_calls']),cost_usd=num(raw['cost_usd']),max_prompt_tokens=maxp,luna_base_usd=reprice(p,c,o),luna_tiered_usd='',source_sha256=digest(REVIEW),source=str(REVIEW)))

decoder=json.JSONDecoder()
pattern=re.compile(r'(?<!\\)"metrics"\s*:\s*\{')
source_receipts=[]
for path in sorted(COMP.rglob('trajectory.json.gz')):
    model,setting,task,attempt=path.relative_to(COMP).parts[:4]
    # Decode only numeric metrics objects; messages and observations are never parsed or emitted.
    raw=gzip.decompress(path.read_bytes()).decode('utf-8')
    metrics=[]
    for match in pattern.finditer(raw):
        obj,_=decoder.raw_decode(raw,match.end()-1)
        if not all(k in obj for k in ['prompt_tokens','completion_tokens','cached_tokens']): continue
        metrics.append({k:num(obj.get(k)) for k in ['prompt_tokens','cached_tokens','completion_tokens','cost_usd']})
    if not metrics: raise ValueError('No numeric call metrics in '+str(path))
    p=sum(x['prompt_tokens'] for x in metrics); c=sum(x['cached_tokens'] for x in metrics); o=sum(x['completion_tokens'] for x in metrics)
    cost=None if any(x['cost_usd'] is None for x in metrics) else sum(x['cost_usd'] for x in metrics)
    h=digest(path)
    rows.append(dict(workload='completion',model=model,setting=setting,task_id=task,attempt=attempt,prompt_tokens=p,cached_tokens=c,completion_tokens=o,model_calls=len(metrics),cost_usd=cost,max_prompt_tokens=max(x['prompt_tokens'] for x in metrics),luna_base_usd=sum(reprice(x['prompt_tokens'],x['cached_tokens'],x['completion_tokens']) for x in metrics),luna_tiered_usd=sum(reprice(x['prompt_tokens'],x['cached_tokens'],x['completion_tokens'],True) for x in metrics),source_sha256=h,source=str(path)))

with (OUT/'usage_projection.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
groups=defaultdict(list)
for row in rows: groups[(row['workload'],row['model'],row['setting'])].append(row)
summary=[]
for (workload,model,setting), rs in sorted(groups.items()):
    s=dict(workload=workload,model=model,setting=setting,n_runs=len(rs),cost_known_runs=sum(x['cost_usd'] is not None for x in rs),label='V')
    for metric in ['prompt_tokens','cached_tokens','completion_tokens','model_calls','cost_usd']:
        vs=[x[metric] for x in rs if x[metric] is not None]
        s[metric+'_median']=statistics.median(vs) if vs else ''
        if metric!='model_calls': s[metric+'_mean']=statistics.mean(vs) if vs else ''
        if metric=='cost_usd': s[metric+'_p90']=q90(vs) if vs else ''
    summary.append(s)
with (OUT/'token_profile.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(summary[0]));w.writeheader();w.writerows(summary)

stamp=datetime.now(timezone.utc).isoformat()
lines=[f'Generated: {stamp}','Author: controller (gpt-6.1-sol, effort max)','Files produced: numeric CSV hashes are listed below; this report is hashed in PREP1/MANIFEST.sha256.','', '# Luna per-run estimate','', 'Label: INFERENCE. Re-pricing observed FAB token profiles does not predict Luna behavior, call counts, reasoning usage or reliability; E0 must measure those.','',f"V: Public base prices are input ${float(price['prompt'])*1e6:g}/M, output ${float(price['completion'])*1e6:g}/M, cached-read ${float(price['input_cache_read'])*1e6:g}/M. Source: PRICES/prices_snapshot.json; https://openrouter.ai/api/v1/models.",'','INFERENCE: Cost = (prompt − cached) × input + cached × cache-read + completion × output. Prompt includes cached tokens, confirmed in FAB agent.py:118–130. No extra cache-write, request, tool or search fees are inferred. Empty request price is unknown, not zero.','', 'V: The public snapshot contains a 272000-prompt-token tariff override (input $0.20/M, output $0.75/M, cached-read $0.02/M). Completion projection preserves each call and applies this threshold per call; review_inspection.csv only provides aggregate totals and max prompt, so its base re-price is a lower-tier scenario, not a proven billed cost.','', '| workload | model | setting | runs | median base USD | mean base USD | p90 base USD | median tiered USD |','|---|---|---|---:|---:|---:|---:|---:|']
selected=[]
for key,rs in sorted(groups.items()):
    if not any(m in key[1] for m in ['gpt-5.6-terra','gpt-5.6-sol','claude-opus-5-5']):continue
    vals=[r['luna_base_usd'] for r in rs];tiers=[r['luna_tiered_usd'] for r in rs if r['luna_tiered_usd']!='']
    selected.extend(vals)
    tier=f'{statistics.median(tiers):.6f}' if tiers else 'NOT VERIFIED (aggregate only)'
    lines.append(f'| {key[0]} | {key[1]} | {key[2]} | {len(rs)} | {statistics.median(vals):.6f} | {statistics.mean(vals):.6f} | {q90(vals):.6f} | {tier} |')
lines+=['',f'INFERENCE: Selected individual-run base-price span ${min(selected):.6f}–${max(selected):.6f}; this is an observed-profile scenario span, not a confidence interval or a spending cap.','', '## Processing receipts','',f'V: Python {sys.version.split()[0]}; script SHA256 {digest(Path(__file__))}; review CSV SHA256 {digest(REVIEW)}; price snapshot SHA256 {digest(PRICES)}.',f'V: {len(rows)} projected runs; {len(summary)} model × setting × workload groups. No pass/fail, score, transition, workbook value or command text is emitted. Completion JSON input is scanned for numeric metrics only; no rubric files or judge outputs are opened. A schema-key inspection preceded this projection and emitted field names only.','', 'V: p90 uses linear interpolation at index (n−1)×0.9. Missing per-call costs make the entire run cost unknown; costs are summarized only over known runs, with denominator recorded. This script needs no API calls or imports beyond the Python standard library.']
for name in ['usage_projection.csv','token_profile.csv']:
    lines.append(f'Files produced: {name} sha256={digest(OUT/name)}')
(OUT/'luna_estimate.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'runs':len(rows),'groups':len(summary),'outputs':['usage_projection.csv','token_profile.csv','luna_estimate.md']}))
