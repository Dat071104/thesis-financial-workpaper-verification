"""Validate package hygiene, all nested receipts and exact frozen draw bytes."""
import hashlib,json,re
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'PREP1'
files=[p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.relative_to(ROOT).parts and '_handoff' not in p.relative_to(ROOT).parts]
bad=[]
for p in files:
    if p.name in ['.env','auth.json'] or p.name.startswith('.env.'):
        bad.append({'path':str(p.relative_to(ROOT)),'reason':'forbidden filename'});continue
    if p.stat().st_size>5000000:
        bad.append({'path':str(p.relative_to(ROOT)),'reason':'size'});continue
    try:s=p.read_text(encoding='utf-8-sig')
    except UnicodeError:
        bad.append({'path':str(p.relative_to(ROOT)),'reason':'non-UTF8'});continue
    if re.search(r'(?:gsk_|ghp_|github_pat_|sk-proj-)[A-Za-z0-9_\-]{20,}',s):
        bad.append({'path':str(p.relative_to(ROOT)),'reason':'possible secret pattern'})
draw='''import random
mfg = sorted(["manufacturing_v1_01", "manufacturing_v1_02", "manufacturing_v1_03"])
stf = sorted(["staffing_v1_01", "staffing_v1_02", "staffing_v1_03"])
rng = random.Random(20261007)
dev = rng.choice(mfg)
mfg_rest = [b for b in mfg if b != dev]
pilot = [rng.choice(mfg_rest), rng.choice(stf)]
final = [b for b in mfg_rest if b not in pilot] + [b for b in stf if b not in pilot]
'''
exact_draw=(OUT/'SPLIT'/'SPLIT_DRAW.py').read_bytes()==draw.encode('utf-8')
checks=[]
for manifest in [ROOT/'MANIFEST.sha256',*OUT.rglob('MANIFEST.sha256')]:
    for line in manifest.read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#'):continue
        expected,rel=line.split(' *',1);p=manifest.parent/rel
        actual=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'MISSING'
        checks.append({'manifest':str(manifest.relative_to(ROOT)),'path':rel,'status':'PASS' if expected.lower()==actual.lower() else 'FAIL'})
result=dict(generated=datetime.now(timezone.utc).isoformat(),files_checked=len(files),max_file_bytes=max(p.stat().st_size for p in files),problems=bad,exact_draw_bytes_match=exact_draw,manifest_checks=checks,status='PASS' if not bad and exact_draw and all(c['status']=='PASS' for c in checks) else 'FAIL')
(OUT/'REPO_HYGIENE_CHECK.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'status':result['status'],'files_checked':len(files),'max_file_bytes':result['max_file_bytes'],'exact_draw_bytes_match':exact_draw,'manifest_entries':len(checks),'problems':bad}))
assert result['status']=='PASS'
