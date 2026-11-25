"""Offline audit of frozen DEV code. Outputs counts only, never answer keys.

No checker edits, model calls, new binders, or held-out checker execution.
"""
from collections import Counter, defaultdict
from copy import deepcopy
import csv
import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
PHASE = Path(__file__).resolve().parent
SNAPSHOT = PHASE / 'inputs' / 'spike_1576a8c'
DATA = Path('D:/GRADUATION_THESIS/d4-spike')
sys.path.insert(0, str(SNAPSHOT / 'src'))
from d4s2.checker_cases import load_dev_cases
from d4s2.checker_part_d import check_v1_adapter, check_v15, check_v2

cases = load_dev_cases(DATA)
checkers = {'v1': check_v1_adapter, 'v1.5': check_v15, 'v2': check_v2}
decisions = [{**{k: c[k] for k in ('case_id', 'pack_id', 'case_type', 'family', 'industry', 'truth', 'evidence_type')},
              'accepted': {name: checker(c) for name, checker in checkers.items()}}
             for c in cases]

def summarize(rows):
    result = {}
    for name in checkers:
        wrong = sum(not r['truth'] for r in rows)
        genuine = sum(r['truth'] for r in rows)
        fs = sum(not r['truth'] and r['accepted'][name] for r in rows)
        fr = sum(r['truth'] and not r['accepted'][name] for r in rows)
        result[name] = {'wrong_cases': wrong, 'genuine_cases': genuine,
                        'false_support': fs, 'false_reject': fr,
                        'false_support_rate': fs / wrong if wrong else None,
                        'false_reject_rate': fr / genuine if genuine else None}
    return result

recorded = json.loads((SNAPSHOT / 'build/spike/CHECKER_DEV.json').read_text())
observed = summarize(decisions)
count_keys = ('wrong_cases', 'genuine_cases', 'false_support', 'false_reject')
count_match = all(observed[n][k] == recorded['summary'][n][k] for n in checkers for k in count_keys)
by_pack = defaultdict(dict)
for c in cases:
    by_pack[c['pack_id']][c['case_type']] = c
wrong_columns = [v for v in by_pack.values() if 'wrong_column' in v]
changed_fields = Counter()
for v in wrong_columns:
    a,b = v['real_support'],v['wrong_column']
    changed_fields.update(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))
    clone = deepcopy(b)
    clone['expected_field'] = a['expected_field']
    # Replacing this one field restores the v1.5/v2 decision on supported cases.
    assert check_v1_adapter(a) == check_v1_adapter(b)

with (SNAPSHOT / 'build/spike/SOLVABILITY_PER_PACK.csv').open(newline='') as f:
    audit = {r['pack_id']:r for r in csv.DictReader(f) if r['run']=='SECONDARY_CR06'}
pack_class = Counter(audit[p]['class'] for p in by_pack)
ambiguous_ids = {p for p in by_pack if audit[p]['class']=='AMBIGUOUS'}
filtered = [r for r in decisions if r['pack_id'] not in ambiguous_ids]
heldout = json.loads((SNAPSHOT / 'build/spike/CHECKER_HELDOUT.json').read_text())
ht = heldout['by_case_type']['v1']
hs = heldout['summary']['v1']
heldout_without_wrong_column = {
    'source':'Arithmetic on committed aggregates only; no held-out code execution',
    'false_support': hs['false_support']-ht['wrong_column']['false_support'],
    'wrong_cases': hs['wrong_cases']-ht['wrong_column']['cases']}
heldout_without_wrong_column['rate'] = (heldout_without_wrong_column['false_support'] /
                                        heldout_without_wrong_column['wrong_cases'])
out = {
    'source_commit':'1576a8c847e57d2cedb97ca903161f3c3d15aae3',
    'dev_cases':len(cases), 'dev_packs':len(by_pack),
    'dev_summary_matches_committed_counts':count_match,
    'dev_summary':observed,
    'dev_by_evidence_type':{t:summarize([r for r in decisions if r['evidence_type']==t]) for t in ('VALUE','COMPUTED')},
    'wrong_column_pairs':len(wrong_columns),'wrong_column_changed_fields':dict(changed_fields),
    'dev_pack_solver_classes':dict(pack_class),
    'dev_cases_from_ambiguous_packs':sum(r['pack_id'] in ambiguous_ids for r in decisions),
    'dev_without_ambiguous_packs':summarize(filtered),
    'dev_without_wrong_column':summarize([r for r in decisions if r['case_type']!='wrong_column']),
    'heldout_without_wrong_column':heldout_without_wrong_column,
    'freeze_hash_checks':[],
}
freeze=json.loads((SNAPSHOT/'build/spike/CHECKER_FREEZE.json').read_text())
for name, entry in freeze['files'].items():
    actual=hashlib.sha256((SNAPSHOT/entry['path']).read_bytes()).hexdigest()
    out['freeze_hash_checks'].append({'name':name,'path':entry['path'],'match':actual==entry['sha256']})
(PHASE/'DEV_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
assert count_match
assert all(row['match'] for row in out['freeze_hash_checks'])
print(json.dumps(out,indent=2))
