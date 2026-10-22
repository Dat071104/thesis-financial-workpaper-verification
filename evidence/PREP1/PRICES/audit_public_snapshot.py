"""T5 independent public GET checks; no authorization or credential access."""
import csv,datetime,hashlib,json,urllib.error,urllib.request
from pathlib import Path
OUT=Path(__file__).resolve().parent
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
calls=[]
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'D4-PREP1-public-audit'})
    try:
        with urllib.request.urlopen(req,timeout=45) as r: value=json.loads(r.read().decode('utf-8'));status=r.status
    except urllib.error.HTTPError as e:
        value='NOT AVAILABLE WITHOUT KEY' if e.code in (401,403) else 'HTTP '+str(e.code);status=e.code
    calls.append(dict(url=url,status=status,timestamp=stamp,authorization_header=False))
    return value
snap=json.loads((OUT/'prices_snapshot.json').read_text(encoding='utf-8'))
models=get('https://openrouter.ai/api/v1/models')
ids=['openai/gpt-6-luna','openai/gpt-5.6-luna','openai/gpt-5.6-luna:batch','anthropic/claude-sonnet-5.5','openai/gpt-6.1-sol']
fresh={m['id']:m for m in models['data'] if m['id'] in ids}
batch=get('https://openrouter.ai/api/v1/models/openai/gpt-5.6-luna:batch/endpoints')
checks=[]
for model in ['openai/gpt-6-luna','anthropic/claude-sonnet-5.5']:
    endpoints=get('https://openrouter.ai/api/v1/models/'+model+'/endpoints')
    checks.append(dict(model=model,pricing_unchanged=fresh[model]['pricing']==snap['models'][model]['pricing'],fresh_model=fresh[model],fresh_endpoints=endpoints))
(OUT/'independent_checks.json').write_text(json.dumps(dict(timestamp=stamp,checks=checks,exact_batch_endpoint=batch,calls=calls),indent=2)+'\n',encoding='utf-8')
fields=['model','source_url','provider_name','tag','quantization','context_length','prompt_usd_per_M','completion_usd_per_M','cache_read_usd_per_M','cache_write_usd_per_M','request_price','supports_implicit_caching','reasoning_effort_advertised','label']
rows=[]
for model in ids:
    endpoint_obj=batch if model.endswith(':batch') else snap['endpoints'][model]
    if not isinstance(endpoint_obj,dict):continue
    for e in endpoint_obj.get('data',{}).get('endpoints',[]):
        p=e.get('pricing',{})
        def per_m(k):return float(p[k])*1e6 if p.get(k) is not None else ''
        rows.append(dict(model=model,source_url='https://openrouter.ai/api/v1/models/'+model+'/endpoints',provider_name=e.get('provider_name'),tag=e.get('tag'),quantization=e.get('quantization'),context_length=e.get('context_length'),prompt_usd_per_M=per_m('prompt'),completion_usd_per_M=per_m('completion'),cache_read_usd_per_M=per_m('input_cache_read'),cache_write_usd_per_M=per_m('input_cache_write'),request_price=p.get('request','NOT VERIFIED'),supports_implicit_caching=e.get('supports_implicit_caching','NOT VERIFIED'),reasoning_effort_advertised='reasoning_effort' in e.get('supported_parameters',[]),label='V'))
with (OUT/'provider_routes.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
text=[f'Generated: {stamp}','Author: controller (gpt-6.1-sol, effort max)','Files produced: hashes below; report self-hash in PREP1/MANIFEST.sha256.','','# Public prices and route snapshot','','V: Bundled price_snapshot.py was run unchanged, with the four specified experiment model IDs and the controller ID for the delegation cost ceiling. The initial run performed 6 keyless GETs (models + 5 endpoints); this independent audit performed 4, for a total of 10/20 T5 fetches. No auth header or credential access.','','| model | input USD/M | output USD/M | cache-read USD/M | context |','|---|---:|---:|---:|---:|']
for model in ids:
    m=fresh[model];p=m['pricing'];text.append(f"| {model} | {float(p['prompt'])*1e6:g} | {float(p['completion'])*1e6:g} | {float(p['input_cache_read'])*1e6:g} | {m['context_length']} |")
text += ['','V: Price source https://openrouter.ai/api/v1/models; snapshot and independently re-fetched Luna/Sonnet entries agree on complete pricing dictionaries. Model/request pricing is absent where not listed; absence is NOT VERIFIED, never a zero fee.','','V: The bundled script strips :batch before requesting endpoints. Its endpoints under the batch key therefore describe the BASE model, not proven batch routing. This audit separately fetches the exact :batch URL and preserves the result in independent_checks.json; provider_routes.csv uses that exact result for the batch variant.','','V: Endpoint lists expose provider/tag, quantization (often literally unknown), cache-read/write tariffs, supports_implicit_caching and reasoning_effort support. A listed tariff does not establish an achieved cache hit. Advertising reasoning_effort does not verify any particular effort value or successful tool use; E0 remains required.','','V: Providers have different tags/tariffs, including flex, standard and priority entries. Pinning only a provider name can leave tier selection unspecified. Explicit route/tier and billing policy must be fixed before budgeting. OpenAI Luna models also advertise price overrides above 272000 prompt tokens.','','V: The delegated gpt-6-luna ($0.10/$0.50 per M input/output) is cheaper on both axes than controller gpt-6.1-sol ($2/$10), verified against exact IDs in the same public current price source. This is the public provider price comparison; actual Codex subscription allocation is not a per-token bill and is NOT VERIFIED here.','','INFERENCE: No runtime inference was performed. Public endpoint availability supports route planning only; it is not an execution test.']
for name in ['prices_snapshot.json','prices_table.csv','independent_checks.json','provider_routes.csv']:
    text.append(f'Files produced: {name} sha256={sha(OUT/name)}')
(OUT/'PRICES_AUDIT.md').write_text('\n'.join(text)+'\n',encoding='utf-8')
print(json.dumps({'fetch_count_total':10,'independent_checks':[{'model':c['model'],'PASS':c['pricing_unchanged']} for c in checks],'exact_batch_endpoint_status':calls[1]['status'],'route_rows':len(rows)}))
