"""Fail closed when producing READY_FOR_API and its delivery manifest."""
from pathlib import Path
import csv
import json
import re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from d4.common import sha256,digest,write_json
from d4.cli.bundle import DEV_NAMES

root=Path(__file__).resolve().parents[1]
build=root/'build'
first,second=build/'B0_PROOF_RUN1',build/'B0_PROOF_RUN2'
def load(path): return json.loads(path.read_text(encoding='utf-8-sig'))
freeze=load(build/'SOURCE_FREEZE_B0.json')
assert all(sha256(root/path)==checksum for path,checksum in freeze['files'].items()),'Source changed after freeze'
def tree(folder):
    return {p.relative_to(folder).as_posix():sha256(p) for p in sorted(folder.rglob('*')) if p.is_file()}
hash1,hash2=tree(first),tree(second)
differences=sorted(k for k in set(hash1)|set(hash2) if hash1.get(k)!=hash2.get(k))
proof={'status':'PASS' if hash1 and not differences else 'FAIL','files':len(hash1),
       'first_tree_sha256':digest(hash1),'second_tree_sha256':digest(hash2),'differences':differences,
       'source_tree_sha256':freeze['source_tree_sha256'],'cache':'Hash- and runtime-bound LibreOffice cache shared between runs; native recalculation determinism also tested on synthetic fixtures.'}
write_json(build/'DETERMINISM_PROOF_B0.json',proof)
assert proof['status']=='PASS','Deterministic rerun mismatch'
suite=load(first/'SUITE_REPORT.json')
assert suite['task_count']==len(DEV_NAMES) and all(r['status']=='OK' for r in suite['reports']),'Mock pipeline incomplete'
b3=[r for r in suite['reports'] if r['condition']=='B3']
assert len(b3)==len(DEV_NAMES) and all(r['planted']>0 and r['fixed']==r['planted'] and r['clean_unchanged'] for r in b3),'B3 gate failed'
bad=[r for r in suite['reports'] if r['condition'].startswith('BAD-')]
assert len(bad)==4*len(DEV_NAMES) and all(r['label']=='ESCALATE' for r in bad),'Malformed answer safety failed'
test_text=(build/'pytest_B0_RELEASE.txt').read_text(encoding='utf-8')
assert 'failed' not in test_text and 'ERROR' not in test_text and re.search(r'\d+ passed',test_text),'Pytest not green'
tests=re.findall(r'(\d+) passed',test_text)[-1]
assert load(build/'GREP_PROOF_B0.json')['status']=='PASS','Boundary proof failed'
assert load(build/'NATIVE_DETERMINISM_B0.json')['status']=='PASS','Uncached native fixture determinism failed'
coverage=load(build/'synthetic/CI_COVERAGE.json')
assert coverage['coverage_pass'],'Synthetic CI coverage failed'
extraction=load(first/'extract_coverage.json')
planted=sum(r['planted'] for r in b3)
alignment=load(first/'ALIGNMENT_PACKET.json')
evidence=load(first/'EVIDENCE_PACKET.json')

b3_lines=['# B3 DEV arithmetic report','',
    f"All {planted} planted arithmetic faults were fixed across eight DEV tasks. Both formula restoration and displayed-value agreement were checked. Seed20261009.",'',
    '| Task | Planted | Fixed | Clean second pass unchanged |','| --- | ---: | ---: | --- |']
for r in b3:
    b3_lines.append(f"| {r['task_id']} | {r['planted']} | {r['fixed']} | {r['clean_unchanged']} |")
b3_lines+=['','B3 receives T and the workbook, never the injector log. Hand-constructed tests independently cover footing, cross-footing, cross-sheet arithmetic, equivalent formulas, clean preservation, and masked errors requiring repeated recalculation.',
           'An original W0 may already contain arithmetic errors. The clean second-pass check is on B3\'s arithmetic-clean output; separate hand-constructed fixtures establish the no-change behavior on known clean inputs. This is not a rubric-based correctness claim.']
(build/'B3_REPORT_B0.md').write_text('\n'.join(b3_lines)+'\n',encoding='utf-8')
coverage_md=f'''# DEV extraction coverage

Certified shared binder: manufacturing_v1_01. Files readable: {extraction['files']-extraction['unreadable_files']}/{extraction['files']}. Records: {extraction['records']}. Unreadable files: {extraction['unreadable_files']}.

The index preserves exact source file, sheet/page, cell/line addresses. XLSX row/column/title context is inferred deterministically; it still requires the planned evidence-scope audit. Cached formula availability and semantic completeness are not established by a readability count. Every extraction failure, including empty/scanned PDF pages, would be listed in extract_coverage.json. The delivered run has no failures.
'''
(build/'extract_coverage_DEV.md').write_text(coverage_md,encoding='utf-8')

ready=f'''# READY_FOR_API

Status: READY_FOR_API for PhaseB0 only. Experiment API spend: $0. No PhaseB1 call was attempted.

## Done

- {tests} builder-authored tests pass, including real LibreOffice7.4.7.2 recalculation and rollback, malformed answers, independent arithmetic examples, and transport mocks.
- The clean28b export was certified: eight DEV tasks, eight W0s, a shared190-file binder; no evaluator artifact entered the builder context.
- M, M_R, B4E, B0/B1-NEW/FRESH mocks, B2-LV, B2-LV-BLIND, MERGE-AGENT, B5-r2/r3 and B3 run on all eight tasks. All32 malformed-response runs escalate safely.
- Two full runs produced identical hashes for {len(hash1)} artifacts. Source freeze: {freeze['source_tree_sha256']}.
- B3 fixed {planted}/{planted} planted faults. Known-clean synthetic workbooks remain byte-identical; each DEV arithmetic-clean output is stable on a second pass.
- VALUE/COMPUTED/TEXT contracts, swap-and-agree, independent TEXT/BLIND session interfaces, offline policies, analysis, audit sampling, spend admission and tuning admission are implemented.
- Synthetic95% CI coverage is {coverage['coverage']:.3f} over {coverage['repetitions']} simulations, above0.93. Sign-flip, inversion, bootstrap, IUT labels, Holm and synthetic G-POWER code are delivered. G2 is reference config only and is not implemented.
- Static proof finds network imports and environment-key access only in llm/client.py; B0 uses no real transport. Keys and .env files were not read.

## Not done: B1 and later

- No real LLM efficacy, cost table, B2/B5 budget calibration, human alignment/evidence grades, or actual BLIND-CHECK accuracy has been measured.
- The mock alignment packet has {alignment['available']} available blocks; the required50-block actual audit awaits E2 contrasts. The mock repair packet has {evidence['available']} items; it cannot be presented as a completed human evidence audit.
- T0's audited E2 DEV outputs, exact generation/token settings, official FAB review harness adapter and the owner's funded D4-BUILD authorization are still required. No genuine FRESH run was generated or replaced.
- The final-design G-POWER run needs the later analyst's permitted aggregate inputs and family-specific assumptions. The present numbers are synthetic validation only.
- Partner black-box tests, milestone review, demo and partner file list are independent work. PARAMS_SNAPSHOT_B0 is an input to the SV2 pre-grade snapshot, not a completed partner receipt.

## Known issues and engineering choices

See DEVIATIONS.md for every recorded ambiguity and choice: header/key inference needs human audit; duplicate order and unsupported dependencies escalate; occupied row insertion/deletion is conservative; malformed addresses escalate; arithmetic masking is handled by repeated recalculation; repair-only samples do not identify false rejection; Windows LibreOffice still needs comparison in FAB's runtime. Common-mode errors never create discrepancies, so ACCEPT_SCOPED is not a correctness certificate.

## Evidence

pytest_B0_RELEASE.txt; EXPORT_CERTIFICATION_28B.json; DETERMINISM_PROOF_B0.json; B3_REPORT_B0.md; synthetic/CI_COVERAGE.json; GREP_PROOF_B0.json; PARAMS_SNAPSHOT_B0.json; ACCESS_LOG.csv; MANIFEST_B0.csv.
'''
(build/'READY_FOR_API.md').write_text(ready,encoding='utf-8')

report=f'''# PhaseB0 milestone report, 2026-10-22

1. Status: READY_FOR_API, DEV-only mock build completed; PhaseB1 not entered.

2. Checklist:

| Item | Status | Evidence |
| --- | --- | --- |
| Frozen23 hash and28a ruling | Done | STOP.md (historical), DEVIATIONS.md |
| Dedicated worktree; main preserved | Done | RUNBOOK_B0.md |
| Fresh28b export and root certification | Done | EXPORT_RECEIPT_B0.json; EXPORT_CERTIFICATION_28B.json |
| Deterministic core and tests | Done, {tests} passed | pytest_B0_RELEASE.txt |
| Eight-task mock suite, every condition | Done | B0_PROOF_RUN1/SUITE_REPORT.json |
| Malformed answers | Done,32 safe escalations | B0_PROOF_RUN1/SUITE_REPORT.json |
| Byte-identical rerun | Done, {len(hash1)} artifacts | DETERMINISM_PROOF_B0.json |
| B3 planted faults | Done, {planted}/{planted} | B3_REPORT_B0.md |
| Synthetic CI coverage | Done, {coverage['coverage']:.3f} | synthetic/CI_COVERAGE.json |
| API, spend and tuning admission mocks | Done | tests/test_client_ledger.py; tests/test_fail_closed.py |
| Source boundary and parameter snapshot | Done | GREP_PROOF_B0.json; PARAMS_SNAPSHOT_B0.json |
| Actual human audits and real costs | Not done; B1 | READY_FOR_API.md |

3. Deviations: DEVIATIONS.md. Superseded thresholds were resolved by28a;28b authorized ordinary content keywords and the shared DEV binder. The export governance-read scope incident is explicitly retained. No hidden evaluation artifact was admitted.

4. Costs: $0 experiment API spend. Tooling downloads and subscription/runtime orchestration are not represented as measured experiment API spend. Mock transport charges are synthetic test data.

5. Open questions for Claude: confirm the final B2-LV-BLIND real prompt and T0 token pin; supply the official harness adapter and permitted E2 export; define the rejected-block sample for false-reject reporting; provide final-design planning assumptions and the partner file list before its grading receipt. No question blocks the completed B0 mock milestone.

6. Manifest: build/MANIFEST_B0.csv. Parameter/prompt/decision-code snapshot: build/PARAMS_SNAPSHOT_B0.json. Independent reviewers must use a fresh context; this builder has not reviewed its own build.
'''
(build/'REPORT_READY_FOR_API_2026-10-22.md').write_text(report,encoding='utf-8')
ledger='reservation_id,phase,state,ceiling_usd,generation_id,actual_cost_usd\n'
(build/'SPEND_LEDGER_B0.csv').write_text(ledger,encoding='utf-8')

deliver=[p for p in (root/'src').rglob('*') if p.is_file() and p.suffix in ('.py','.yaml','.md')]
deliver += [p for p in (root/'tests').rglob('*') if p.is_file() and '__pycache__' not in p.parts]
deliver += [root/'pyproject.toml',root/'pytest.ini']
deliver += [p for p in build.iterdir() if p.is_file() and p.suffix in ('.md','.csv','.json','.py','.txt','.log') and
            p.name not in ('MANIFEST_B0.csv',) and not p.name.startswith(('stage_', 'diagnose_', 'dev_', 'pytest_B0_working'))]
deliver += [p for p in (build/'synthetic').iterdir() if p.is_file()]
deliver += [p for p in first.rglob('*') if p.is_file()]
with (build/'MANIFEST_B0.csv').open('w',encoding='utf-8',newline='') as handle:
    writer=csv.writer(handle);writer.writerow(['path','sha256','bytes'])
    for p in sorted(set(deliver)):
        writer.writerow([p.relative_to(root).as_posix(),sha256(p),p.stat().st_size])
print(json.dumps({'status':'READY_FOR_API','tests':int(tests),'artifacts_identical':len(hash1),
                  'b3_fixed':planted,'coverage':coverage['coverage'],'api_spend':'0'},indent=2))
