Generated: 2026-10-09T01:34:13.730386+07:00
Author: controller and independent verifier (gpt-6.1-sol, effort max)
Files produced:
- CONTROLLER_LIT_CHECK.json sha256=d6e72cb9e33a4ef4256d4536f9b59ab61702cebaddb7c4bba29b7801c090c817
- CONTROLLER_AUG_CHECK.json sha256=d6e86a4796cae8f851d54515fb9d1a01a34cce57561a0d2c128ec12cb55985bc
- CONTROLLER_PDF_CHECK.json sha256=4f95ff365096bc6aa1fd4347c929d58e53e046767c690a62156fa039c68ed9ac
- CONTROLLER_TEMPLATE_CHECK.json sha256=c26a9b75c2b1dbcbb9069fae278c94da47a67cb52f6449666341e236e2399799
- CONTROLLER_SKILLFIX_CHECK.json sha256=fda08bcee087d66f6c0270fcdc7a733cf88392daef2e84fd8d49ea8f3bc3ebcb
- CONTROLLER_RULES_CHECK.json sha256=b99374df7e918fb46f7189590b0cc1790241fc6a16e1074fc856393a90b3728b
- The hashes of these controller reports and every phase file are recorded in MANIFEST.sha256; the manifest excludes itself.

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
