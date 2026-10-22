"""Write the two controller deliverables. Reads only completed PREP1B text artifacts.
Run after session/rule receipts have been finalized. Does not change worker files.
"""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,json
REPO=Path(r'D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08')
ROOT=REPO/'PREP1B'
def sha(name):return hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
def header(files,stamp):
    return '\n'.join([f'Generated: {stamp}','Author: controller and independent verifier (gpt-6.1-sol, effort max)','Files produced:']+[f'- {n} sha256={sha(n)}' for n in files]+['- The hashes of these controller reports and every phase file are recorded in MANIFEST.sha256; the manifest excludes itself.',''])
def main():
    stamp=datetime.now(timezone(timedelta(hours=7))).isoformat()
    summary=json.loads((ROOT/'CONTROLLER_TEMPLATE_SUMMARY.json').read_text(encoding='utf-8'))
    report=header(['LIT_ADD/collision_addendum.csv','LIT_ADD/COMPONENT_MAP.md','AUG/AUG_FEASIBILITY.md','AUG/aug_counts.csv','AUG/AUG_DRAW.py','AUG/aug_draw_K123.json','EVID/EVID_REPORT.md','EVID/evid_sample.csv','EVID/EVID_EXTRACT.py','TEMPLATE/TEMPLATE_PROFILE.csv','TEMPLATE/TEMPLATE_REPORT.md','TEMPLATE/TEMPLATE_PROFILE.py','SKILLFIX/SKILL_PATCH_R11.md','SKILLFIX/STALE_REFERENCES.md','SESSION_RECEIPTS.json'],stamp)+'''
# PREP-1b report

[V] **Verdict: PREP-1b PASS WITH ISSUES.** All five task packages are delivered and the required independent verification checks pass. Unknown AUG recovery/fidelity and cost inputs remain explicit dependencies. No method, baseline, gate, or threshold was changed, and no experiment was run.

## Session and owner waiver

[V] **Waive only AGENTS neutral-V2 contract check (owner, PREP-1b)**. This exact waiver is recorded in SESSION_RECEIPTS.json. The workspace-root AGENTS instructions were ignored; no key rotation, provider request, or credential access was performed. Governing inputs were the addendum, the remaining executor contract, and the repository skills.

[V] No memory_summary or inherited project-memory block was present in the controller/worker task context; no persistent-memory retrieval or reuse occurred. [U] Persistent memory OFF is the owner/session configuration; no runtime setting switch was exposed to this controller. Workers received bounded briefs with fork_turns=none and no recursive spawning.

[V] Restart began 2026-10-09T00:46:32+07:00 (2026-10-08T17:46:32Z). The generated timestamp above marks completion of report assembly, within the three-hour limit. External provider/benchmark spend was $0. Five Luna workers were used, with at most four running concurrently; each subfolder had one writer. All inputs stayed read-only; only PREP1B and the final handoff ZIP were written. The observed-action/access audit and its limits are in CONTROLLER_RULES_CHECK.json.

## T1b — Collision addendum and component map

[V-pdf] **PASS.** The CSV contains nine required primary works, with the same ten columns as PREP-1. No SAME-METHOD full-chain hit was found in this bounded audit. This is not evidence that no such work exists, and it does not establish the value of the combination. H2 and the registered component contrasts remain the empirical tests.

[V] The search used 20 queries in total: 19 worker queries (five each in q9, q10, and q11; four discovery/cross-platform queries) and one controller publication-version query. Total fetch/find/open actions were 36, including unsuccessful requests. The controller reopened Huang et al., Universal Self-Consistency, and CRITIC as the seeded random sample; there were no SAME-METHOD rows to reopen. All three checks pass.

[V-pdf] The Cameron–Miller row was upgraded from a 2013 near-final author draft to the published JHR 2015 primary PDF. Its few-cluster advice is conditional; it does not certify D4's specific statistic. Source: https://cameron.econ.ucdavis.edu/research/Cameron_Miller_JHR_2015.pdf, VI.C.2–VI.C.3, printed pages 344–346. Publication/version handling and source requests are recorded in CONTROLLER_LIT_CHECK.json and LIT_ADD/session_receipts.json.

[V] COMPONENT_MAP.md gives prior coverage, registry baseline, and weakened novelty statement for C1–C6. Evidence-guided revision/preservation, citation methods, and multi-candidate selection have prior coverage; the map confines its remaining distinctions to the inspected works and never synthesizes partial papers into a full-chain collision.

## T8 — Augmentation feasibility

[V] **PASS WITH ISSUES.** Every one of the 22 FINAL tasks has 120 completion variants: 11 models, 15 model-effort cells, and eight attempts per cell. Total FINAL trajectories are 2,640; the full completion tree contains 5,400 trajectories. Three independently drawn FINAL tasks each recomputed to 120 variants and agreed with the worker counts and safe PREP-1 metadata projection.

[V] The inspected completion trajectory tree contains only gzipped JSON trajectories, with no separate workbook files. The two released Parquet catalogs have 45 task rows and 16 fields each, and no run-level final-artifact/model/effort/attempt field. Only footer schema names/types and row counts were read; no column data or outcome/rubric values were decoded. [NOT VERIFIED] Global binary-artifact absence, reconstruction from command replay, and equivalence of recovered completion workbooks are not established by this metadata inventory. This is a bounded observation, not a proof of recovery.

[V] A1's measured fidelity receipt is partial and review-only: 28 claude-opus-5-5 review runs; TRUSTED_A 9/28 (32.14%), TRUSTED_B 14/28 (50.00%), UNTRUSTED 5/28 (17.86%). Five write-command-count deviations and zero timeouts are recorded. These named tiers were not relabeled a completion clean rate. Median operational wall time was 37.5 seconds, total 1,472.4 seconds. Primary receipt: D:/GRADUATION_THESIS/FAB_P0_2026-10-06/A1_REPLAY/trust_cohort_partial.csv. [NOT VERIFIED] Completion-specific fidelity, failure classes, and timing remain unmeasured in the allowed receipts.

[V] AUG_DRAW.py reran read-only and reproduced the saved draw byte-for-byte. Seed is 20261014; K=1/2/3 are nested prefixes of 22/44/66 additions. [INFERENCE] The documented implementation samples model names uniformly with replacement, then available effort and unused attempt within that model. Exact task-run reuse is prevented. Replacement and within-model effort/attempt selection are not fully specified in the frozen source rule; the interpretation must be frozen before use, without outcome-based selection.

| K_aug | Additions | Replay hours, weak review-to-completion extrapolation | Known selected completion-median subtotal | Missing-cost draws |
|---:|---:|---:|---:|---:|
| 1 | 22 | 0.229 | $32.119302 | 0 |
| 2 | 44 | 0.458 | $85.069284 | 1 |
| 3 | 66 | 0.688 | $123.861790 | 3 |

[INFERENCE] Replay agent spend would be $0; host/Docker cost is unpriced. The hours transfer a review-only median and are not measured completion timings. New-completion subtotals use PREP-1 T7 medians, not current invoices or cost guarantees. Muse Spark has no median cost. K=2's known completion-only subtotal already exceeds the proposed $85 T3 cap before its unknown run and downstream review/judge work; the route cannot be budget-certified from these receipts.

## T9 — Evidence extractability (D only)

[V] **PASS WITH ISSUES.** Inventory matches exactly: 684 PDFs, 336 XLSX, three CSV, five TXT, and one DOCX, totaling 1,029 files across six binders. The reproducible sample used seed 20261009: 30 PDFs, five per binder, and ten XLSX workbooks with proportional allocation.

[V-pdf] All 65 sampled PDF pages yielded nonempty pypdf text. The sample had 19 linear-row files, six linewise-field files, and five mixed-layout files. Numeric patterns and selected garbling markers were reported per file; syntax counts do not prove lossless extraction or numeric meaning. Five controller re-extractions matched page, text-length, numeric-pattern, and source-hash metadata exactly.

[V] The ten XLSX samples cover 12 sheets. Some detail rows carry labels, dates, and values together; fiscal/report periods and entity context can instead be in title rows or column headings. A strict same-row VALUE-context check would reject valid-looking citations in those layouts. The artifact records header detection and manual context notes without copying source cell values or PDF text.

[INFERENCE] Deterministic quote/value-presence checks are feasible on the sampled text layers and cells. Their precision/coverage is not yet validated. Failure modes include wrapped PDF tables, image-only regions, flattening of column relationships, repeated values/entities/periods, header-only periods or labels, phone/year strings that resemble parenthesized negatives, and numeric/Unicode normalization. The phase did not implement a production evidence checker or prove semantic support. Existing DEV contract/gate audits remain necessary before freeze.

## T10 — Template profile (T only)

[V] **PASS WITH ISSUES.** All 45 completion templates were profiled, across 420 worksheets. Median inferred blank-input count is 1,253, formula count 75, label-cell count 406, and percent-formatted-cell count 12. Each CSV row includes sheets, answer-mask details, candidate keys, duplicate-label locations, scale declarations, percent formats, and formula-reference information.

[INFERENCE] **Median template-only B2-LV check-unit proxy: 102 components**, range 49–143. Components use same-row links and workbook-wide direct A1 formula dependencies. This is conditional on the inferred answer mask, not an actual W0 occupancy measurement or a guaranteed upper/lower bound. Removing nodes can split components; incomplete masks can omit units. Runtime B2-LV counts are NOT VERIFIED.

[V] One cross-sheet reference token was found and zero cross-sheet candidate-node edges; no unresolved formula tokens were observed by this parser. At least one candidate key column has duplicate labels in 43/45 templates; this does not prove that the eventual composite row key is ambiguous. No unit/scale declaration was detected by the bounded header/caption heuristic. The existing DEV alignment audit must validate the selected keys and masks.

[V] Three seeded random templates reprofiled exactly. The controller also reopened them independently to check all candidate blank addresses, total formulas, percent formats, sheet names, and same-row/A1 dependency component counts. A single report correction fixed malformed reproduction text, the runtime status label, and unsupported bound wording. No W0 workbook or rubric was opened.

## T11 — Proposed skill/reference fixes

[V] **PASS WITH ISSUES.** R11 is a proposed unified diff only. Claude-* reaches LiteLLM, not a direct Anthropic SDK branch. Model-name normalization is separate from client selection. Verified source: D:/GRADUATION_THESIS/FAB_GATE_M1_2026-10-05/repo/src/financial_audit_bench/llms.py:56–61, 69–74, 77–87, 118–119; cache-context check 105–107. The controller opened every cited line and the LF-extracted proposed diff passed git apply --check. No skill/source patch was applied.

[V] R12 found historical/supersession names rather than live stale A1 conditions in the requested corpus. The first alias scan missed space-separated naive merge/verify-then-revise at 03_PROMPT_SOL_PREP1_COORDINATOR.md:116; the one correction includes that frozen PREP-1 evaluation list and all alias matches. The old one-prompt B2 row in registry line 157 is explicitly a historical mapping. Current percentile bootstrap references are sensitivity-only.

[V] The precise R11 source citations are in SKILLFIX/session_receipts.json and repeated above; the proposed-diff Markdown itself contains only the patch. [V] STALE_REFERENCES.md says owner-directed disposition where the instruction actually came from the controller; this is a non-material wording issue, documented in the findings. The owner waiver remains limited to the neutral-V2 AGENTS check.

## Blockers and next-phase dependencies

[V] There is no blocker to handing off PREP-1b or drafting PREREG v2-A/B. [NOT VERIFIED] Conditional AUG prerequisites remain: completion workbook recovery/fidelity, an explicitly frozen effort/attempt/replacement draw rule, and complete affordable new-completion cost inputs. Review-only A1 receipts do not discharge the completion fidelity condition. Evidence context and template key/mask heuristics still require the already-registered DEV validation.

[V] Verification receipts are CONTROLLER_LIT_CHECK.json, CONTROLLER_AUG_CHECK.json, CONTROLLER_PDF_CHECK.json, CONTROLLER_TEMPLATE_CHECK.json, CONTROLLER_SKILLFIX_CHECK.json, and CONTROLLER_RULES_CHECK.json. No task remains UNVERIFIED after the accepted corrections. 01_SOL_FINDINGS.md lists the concrete outstanding issues. This phase ends at packaging; no E0, replay, grading, or next phase is started.
'''
    findings=header(['CONTROLLER_LIT_CHECK.json','CONTROLLER_AUG_CHECK.json','CONTROLLER_PDF_CHECK.json','CONTROLLER_TEMPLATE_CHECK.json','CONTROLLER_SKILLFIX_CHECK.json','CONTROLLER_RULES_CHECK.json'],stamp)+'''
# Sol findings and verification

[V] Findings concern readiness/evidence and report precision. No method, arm, gate, or threshold was changed. Proposed fixes below are for the authorized future stage; this phase only delivers facts and proposals.

ID | Severity | File:section | Issue | Concrete fix | Consequence
---|---|---|---|---|---
[PB01] | MAJOR | AUG/AUG_FEASIBILITY.md:Output artifact and replay evidence | Only partial review replay fidelity is measured; completion binary recovery/equivalence and completion fidelity/time are NOT VERIFIED. | In the already-authorized future container replay phase, produce completion-specific recovery/fidelity receipts before using source(1). Preserve failed recoveries rather than selecting by outcomes. | Review-only trust tiers cannot justify completion AUG equivalence.
[PB02] | MAJOR | AUG/AUG_DRAW.py:draw rule; plan:7.6 | Replacement and conditional effort/attempt selection are absent from the source rule; saved implementation is an explicit inference. | Freeze those details and the saved draw/script hashes in PREREG before any augmented grading. Do not choose or change the rule using FINAL outcomes. | The generated draw is reproducible but not yet a fully frozen sampling contract.
[PB03] | MAJOR | AUG/AUG_FEASIBILITY.md:Replay time and new-completion cost | Muse Spark cost is missing; K=2 known completion-only median subtotal is $85.069284 before one unknown run and downstream work, already above proposed T3 $85. | Use the documented selected-run subtotals plus explicit unknown-cost terms in T3 planning; resolve an affordable complete budget before the owner chooses the new-completion route. | A $50–85 complete AUG estimate is not supported by this draw's receipts; no cost guarantee can be made.
[PB04] | MAJOR | EVID/EVID_REPORT.md:Quote and VALUE-context feasibility; plan:2.3 | Labels/periods can be in header/title rows rather than value rows, and PDF rows may wrap/flatten. Presence alone does not establish support or lossless extraction. | Exercise the existing DEV evidence-contract/gate audit on the documented layouts and report rejection/coverage and false-support cases before freeze; keep context scope explicit. | A literal checker can reject supported values or match the wrong entity/period; extractability alone does not validate the gate.
[PB05] | MINOR | TEMPLATE/TEMPLATE_REPORT.md:Region and key heuristics | 43/45 templates contain duplicates in at least one candidate key column; the inferred answer mask and 102-unit proxy are not frozen runtime counts. | Validate selected composite keys, duplicate order, and masks through the existing DEV alignment audit; retain proxy labels in budgets until actual authorized runtime units are counted. | Candidate-column duplication can mislead alignment planning; template graph count is not a guaranteed bound.
[PB06] | MAJOR | .agents/skills/d4-fab-harness-facts/SKILL.md:Routing | The read-only skill still describes Claude as a direct Anthropic route, contrary to llms.py. | Apply SKILLFIX/SKILL_PATCH_R11.md only in a future authorized write phase. Verified llms.py lines are 56–61, 69–74, 77–87, 118–119. | Future executors may infer the wrong routing/caching/billing path if they trust the stale skill.
[PB07] | MINOR | SKILLFIX/STALE_REFERENCES.md:Expanded aliases; SKILL_PATCH_R11.md | The disposition is called owner-directed although it came from controller review; R11 source lines are located in the receipt rather than the patch Markdown. | Use controller-directed classification wording and place the already-verified source references outside the diff when polishing the report. Controller report repeats the source citations. | Authority provenance/report navigation could be misread; no baseline or owner decision is actually changed.
[PB08] | MINOR | LIT_ADD/COMPONENT_MAP.md:Result; plan:8.1 | The literature audit establishes component coverage and conditional few-cluster guidance, not method-combination value or validity/coverage of D4's specific statistic. | Keep H2/component contrasts as the empirical tests and retain the already-registered statistical simulation/review before freeze. Do not treat a literature absence or generic bootstrap reference as empirical validation. | A broader novelty or inference-validity claim would exceed the verified evidence.

## Independent verification table

Task | Required check | Initial result / return | Final result | Controller receipt
---|---|---|---|---
T1b | Reopen every SAME-METHOD row and three random others | PASS for zero SAME-METHOD rows plus Huang/USC/CRITIC; one supplemental published-version correction | PASS; final JHR 2015 source reopened independently; 20 queries/36 fetches total | CONTROLLER_LIT_CHECK.json
T8 | Recompute three random FINAL tasks; rerun AUG_DRAW.py | PASS; each sampled task has 120 variants | PASS; saved draw byte-identical; 22/44/66 nested additions; independent selected-cost subtotals agree | CONTROLLER_COUNTS_CHECK.json; CONTROLLER_AUG_CHECK.json
T9 | Re-extract five sampled PDFs | PASS | PASS; page/text-length/numeric-pattern/source-hash values match exactly | CONTROLLER_PDF_CHECK.json
T10 | Re-profile three random templates | First report check FAIL; returned once for reproduction text/status/proxy wording | PASS; complete CSV profiles match; independent raw blank/formula/percent/dependency checks agree | CONTROLLER_TEMPLATE_CHECK.json; CONTROLLER_RULES_CHECK.json
T11 | Open every cited llms.py line | First reference scan FAIL; returned once for historical aliases at03:116 | PASS; all source ranges verified, expanded reference scan agrees, proposed LF diff passes git apply --check | CONTROLLER_SKILLFIX_CHECK.json
Rules | Check spending, reads, writes, firewall, size/caps | PASS on observed operations and access receipts | PASS; no provider/Docker/replay/grading/W0/credential/outcome access; known protected input hashes unchanged; all phase files text and <=5MB | CONTROLLER_RULES_CHECK.json; SESSION_RECEIPTS.json

[V] T8 samples: manufacturing_v1_02_je_risk_testing, staffing_v1_02_revenue, staffing_v1_03_revenue. T10 samples: staffing_v1_03_je_completeness, manufacturing_v1_02_fixed_assets, staffing_v1_01_je_risk_testing. Selection seed was 20261009; PDF and literature samples are enumerated in their receipts.

[V] Controller-side verifier repairs were not worker-output defects: the CSV parser field limit was enlarged for the permitted large metadata field, and Windows-default CRLF was removed from the controller's extracted patch before git's LF check. The proposed worker diff was unchanged. Input/core files were not modified.

[V] The waiver remains exactly: **Waive only AGENTS neutral-V2 contract check (owner, PREP-1b)**. No hidden evaluator content, W0 workbook, credential, or provider was consulted. The access audit is based on observed tool operations and receipts, not an unconfigured filesystem-wide trace.

[V] No immediate handoff blocker. [NOT VERIFIED] AUG activation still needs completion-specific recovery/fidelity, frozen draw details, and complete affordable cost inputs. These are conditional prerequisites, not scientific outcomes from this phase.

**Verdict: PREP-1b PASS WITH ISSUES.**
'''
    (ROOT/'00_PREP1B_REPORT.md').write_text(report,encoding='utf-8',newline='\n')
    (ROOT/'01_SOL_FINDINGS.md').write_text(findings,encoding='utf-8',newline='\n')
    print(json.dumps({'generated':stamp,'verdict':'PREP-1b PASS WITH ISSUES','median_unit_proxy':summary['median_unit_proxy'],'files':['00_PREP1B_REPORT.md','01_SOL_FINDINGS.md']}))
if __name__=='__main__':main()
