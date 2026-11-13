"""Finalize text handoff and verify worker receipts; offline except optional legal helper."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
from hashlib import sha256
import json
import re

ROOT = Path(__file__).resolve().parent
EXPECTED = {
    'causal_design': 'e134ea4ae66cc707c404ffad2c7d7edffd2e0a7f7313079ac81e36cee79f6efb',
    'measurement': '24aaa2b9eb6dae9b8edd92858b0e70676f6bf34682eea483cddfc321ac040021',
    'domain_rq4': '44a83648679205074008b26a86ba4884b2300dd2199babc3358bdb819a4f9713',
    'delivery_integrity': '27667ba4feb7ee4d3ebcb7f9606ec7334abe6f2c8c9f97362f85bb36d2e8ca72',
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    timestamp = datetime.now(timezone(timedelta(hours=7))).isoformat(timespec='seconds')
    manifest_rows = 0
    worker_checks = {}
    for name, expected in EXPECTED.items():
        folder = ROOT / 'workers' / name
        report = folder / 'REVIEW.md'
        assert digest(report) == expected, (name, 'report differs from final worker receipt')
        rows = (folder / 'MANIFEST.sha256').read_text(encoding='utf-8').splitlines()
        for row in rows:
            h, rel = row.split(' *', 1)
            p = (folder / rel).resolve()
            assert folder.resolve() in p.parents, 'manifest path escape'
            assert digest(p) == h, (name, rel, 'hash mismatch')
            manifest_rows += 1
        worker_checks[name] = {'report_sha256': expected, 'manifest_rows_verified': len(rows)}

    for p in ROOT.glob('*.md'):
        if p.name == 'CROSS_REVIEW_SOL_BUNDLE.md':
            continue
        body = p.read_text(encoding='utf-8')
        if body.startswith('Generated: pending final receipt'):
            body = body.replace('Generated: pending final receipt', 'Generated: '+timestamp, 1)
            p.write_text(body, encoding='utf-8', newline='\n')

    review = (ROOT / '01_CROSS_REVIEW_SOL.md').read_text(encoding='utf-8')
    points = re.findall(r'^## RP-(\d+)\s', review, re.M)
    assert sorted(map(int, points)) == list(range(1,13)), points
    assert len(review.split()) <= 2500
    assert len(set(re.findall(r'\| SOL-(\d+) \|', review))) <= 5
    plan = (ROOT / '02_ADVANCED_PLAN_v4_PROPOSED.md').read_text(encoding='utf-8')
    assert '$100' in plan and '265' in plan and '46 Vietnamese' in plan and '1,960' in plan
    assert '110–130' in plan and 'students' in plan
    assert (ROOT / 'NUMBERS.json').read_bytes() == (ROOT / 'workers/measurement/NUMBERS.json').read_bytes()
    assert digest(ROOT / 'inputs/CROSS_REVIEW_BUNDLE_v3.md') == '4639069026abc4a72b6e600fb60219f9aab22c1a978b1c10b4d78e4fdb9dc105'
    checks = json.loads((ROOT / 'VERIFICATION_NUMBERS.json').read_text(encoding='utf-8'))
    assert all(checks['arithmetic_assertions'].values())
    assert checks['v4_envelope_total'] == 100 and checks['v4_hours_per_student'] == 265
    assert checks['v4_rq4_cases'] == 46 and checks['v4_minimal_study2_calls'] == 1960

    parts = ['00_START_HERE.md','01_CROSS_REVIEW_SOL.md','02_ADVANCED_PLAN_v4_PROPOSED.md',
             '03_DECISION_DELTAS.md','04_VERIFICATION.md','05_HUMAN_OPEN_WEIGHT_HANDOFF.md',
             'PRIMARY_SOURCE_CHECKS.md','inputs/CROSS_REVIEW_BUNDLE_v3.md']
    bundle = ['Generated: '+timestamp, 'Author: Codex root coordinator',
              'Files produced: this single-file handoff; external final-byte hash in RECEIPTS.json and MANIFEST.sha256.',
              '', '# Single-file handoff: GPT review, v4 proposal and original v3',
              '', 'The final section is the unchanged historical source packet. Its reported facts and persona claims are not newly verified outcomes or human approvals. The preceding review and v4 record the corrections.', '']
    for rel in parts:
        bundle.extend(['\n---\n', '# Included file: '+rel, '', (ROOT / rel).read_text(encoding='utf-8')])
    (ROOT / 'CROSS_REVIEW_SOL_BUNDLE.md').write_text('\n'.join(bundle), encoding='utf-8', newline='\n')

    allowed = {'.md','.json','.csv','.py','.sha256'}
    files = sorted(p for p in ROOT.rglob('*') if p.is_file() and p.name not in {'MANIFEST.sha256','RECEIPTS.json'})
    for p in files:
        assert p.stat().st_size < 5*1024*1024, p
        assert p.suffix in allowed, p
        p.read_text(encoding='utf-8')
    receipt = {
        'generated_at': timestamp,
        'deliverable_verdict': 'PASS WITH ISSUES: completed advisory review; new scientific work not executed or approved',
        'worker_checks': worker_checks,
        'worker_manifest_rows_verified': manifest_rows,
        'root_report_word_count': len(review.split()),
        'root_plan_word_count': len(plan.split()),
        'single_file_bundle_bytes': (ROOT/'CROSS_REVIEW_SOL_BUNDLE.md').stat().st_size,
        'original_packet_and_zip_unchanged': checks['original_packet_and_zip_unchanged'],
        'files_sha256': {p.relative_to(ROOT).as_posix(): digest(p) for p in files},
        'receipt_policy': 'Self hash and root manifest omitted; manifest covers receipt and all files. Nested worker manifests separately verified.',
        'not_performed': ['experimental provider calls','cloud provisioning','human or open-weight review','T0 execution/rulings','sealed evaluation access','source/preregistration edits','external messages','commit','push']
    }
    (ROOT/'RECEIPTS.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({k:receipt[k] for k in ['generated_at','worker_manifest_rows_verified','root_report_word_count','root_plan_word_count','single_file_bundle_bytes','original_packet_and_zip_unchanged']},indent=2))


if __name__ == '__main__':
    main()
