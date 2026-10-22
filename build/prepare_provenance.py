"""Record B0 source freeze and consolidate audited governance/export accesses."""
from pathlib import Path
import csv
import datetime
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from d4.common import write_json,sha256,digest

root=Path(__file__).resolve().parents[1]
files=sorted(p for p in (root/'src/d4').rglob('*') if p.is_file() and p.suffix in ('.py','.yaml','.md'))
hashes={p.relative_to(root).as_posix():sha256(p) for p in files}
write_json(root/'build/SOURCE_FREEZE_B0.json',{'phase':'B0','source_tree_sha256':digest(hashes),'files':hashes})
write_json(root/'build/PARAMS_SNAPSHOT_B0.json',{'version':2,'params_sha256':sha256(root/'src/d4/params.yaml'),
    'prompts':{k:v for k,v in hashes.items() if '/prompts/' in k},
    'decision_rule_code':{k:v for k,v in hashes.items() if k.endswith('.py')},'source_tree_sha256':digest(hashes),
    'SV2_PREGRADE_SNAPSHOT_input':True,'partner_file_list':'Not yet supplied; partner tests/demo are independent.',
    'human_grading_received_by_builder':False})
log=root/'build/ACCESS_LOG.csv'
with log.open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))
fields=['ts','path','purpose','what_was_read']
seen={tuple(r.get(k,'') for k in fields) for r in rows}
for name in ('ACCESS_LOG_R_EXPORT.csv','ACCESS_LOG_R_EXPORT_FRESH.csv','ACCESS_LOG_R_EXPORT_28B.csv'):
    path=root/'build'/name
    if path.exists():
        with path.open(encoding='utf-8-sig',newline='') as f:
            for row in csv.DictReader(f):
                normalized={k:row.get(k,'') for k in fields}
                key=tuple(normalized[k] for k in fields)
                if key not in seen:
                    rows.append(normalized);seen.add(key)
extra=[
 ('docs/rulings/','Authorized governance inventory','Directory names only; no reviews or forbidden data searched'),
 (str(root/'build/EXPORT_RECEIPT_B0.json'),'Certify ruling28b export','Receipt metadata and hashes;1568 admitted files,238 distinct source files,8 DEV tasks'),
 (str(root/'build/EXPORT_CERTIFICATION_28B.json'),'Root independent export rescan','Hashes and content counts only; ordinary termsINFO, rubric/tests blocking'),
 (str(root/'pyproject.toml'),'Builder-authored package configuration','Full authored configuration; no pre-existing secrets/configuration read'),
 ('https://downloadarchive.documentfoundation.org/libreoffice/old/7.4.7.2/win/x86_64/','Owner28a tooling-only browser lookup','Web tool returned unavailable; no method-design source read'),
]
for path,purpose,what in extra:
    if not any(r.get('path')==path and r.get('purpose')==purpose for r in rows):
        rows.append(dict(ts=datetime.datetime.now(datetime.timezone.utc).isoformat(),path=path,purpose=purpose,what_was_read=what))
with log.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields)
    writer.writeheader();writer.writerows({k:r.get(k,'') for k in fields} for r in rows)
print('Source freeze',digest(hashes),'access rows',len(rows))
