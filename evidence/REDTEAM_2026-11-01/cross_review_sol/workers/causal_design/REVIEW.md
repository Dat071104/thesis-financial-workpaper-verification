Generated: 2026-11-01T13:29:29+07:00
Author: bounded causal-design reviewer (gpt-6.1-sol, effort max)
Files produced: REVIEW.md; its external digest is in REVIEW.sha256; MANIFEST.sha256 covers both files. No self-referential hash is embedded.

# Independent review: RP-1, RP-3, RP-9, RP-12

**Overall: MODIFY, confidence H.** [I] Preserve the lean budget and feasibility gates, but replace the merged factorial with one identifiable visibility contrast. Exact gold is useful; it does not resolve an ambiguous treatment, altered-evidence truth, model confounding, or selective reporting.

**Evidence notation:** [V] directly observed document text, not independently verified implementation; [R] another author's factual report; [I] inference/recommendation. Paths below are relative to `evidence/REDTEAM_2026-11-01/`: **P** = `plans/03_MASTER_PLAN_v3_LEAN.md`; **RP** = `02_REVIEW_POINTS.md`; **D** = `01_DECISIONS_REGISTER.md`; **A** = `round3/panel_r3_02_study2_architect.md`. No method/harness code, hidden evaluation material, experiments, or paid endpoints were inspected. Novelty and literature collision remain **NOT VERIFIED**.

## Assigned decisions

**RP-1 — MODIFY; H.** [V] K4-D depends on S1–S4; K4-L additionally requires KC1/KC2 (P:109–114, 299–322). [I] Keep technical validity, budget, and dated effort gates, but make the planned minimum a small paired LLM experiment conditional on gold/pack validity and measured affordability, rather than on obtaining an interesting accuracy window. Prioritize that pair over a ladder, certificate, human arm, or bridge. If the technical spike fails, stop without promising exact-gold results.

[I] K4-D can support a defensible undergraduate engineering contribution **alongside Study 1**: a documented defect taxonomy, independently derived gold/pack checks, frozen held-out decoys and legitimate controls, matched before/after checker results, and a reproducible demonstration students can explain. It cannot establish that hiding drafts improves LLM review, characterize model diversity, or validate agent-level audit quality. A suite written to match the repaired rules is regression evidence; held-out counterexamples are needed for a broader robustness claim. “$0” refers to API expenditure, not student or builder hours. [V] The plan already limits scope to component tests (P:334–337); its ≥220-decoy suite is specified at P:285–287. Committee grades cannot be inferred from this packet.

**RP-3 — MODIFY; H.** [I] Use unmodified, evidence-complete packs and **free numeric answers or ABSTAIN** for the primary. Hidden prompts contain neither the draft value nor two answer candidates; visible prompts add only a registered incorrect draft statement. Run isolated calls with the same evidence order, randomized scheduling, and no shared conversation state. This estimates the total effect of showing an incorrect proposal; it does not by itself prove a psychological anchoring mechanism.

[I] Define positive harm explicitly: **H = P(correct | hidden) − P(correct | visible)**, conditional on the frozen naturally wrong-draft cohort and the two named reviewers. The current visible-minus-hidden expression is negative when visibility harms accuracy (P:263). Average the two reviewer differences within each binder, then estimate H across binders; show model-specific estimates descriptively. Freeze abstention, parse-failure, numeric-tolerance, and missing-call handling before outcomes; refusal is a behavioral outcome, while exhausted infrastructure failures remain missing with denominators. Remove the headline “visibility, not family” (P:269–272). A nonsignificant family contrast cannot establish equivalence.

**RP-9 — MODIFY; H.** [V] Preparers are deliberately weak; selection requires discordant outputs (RP:250–256; A:49). [I] Conditioning on their errors does **not** invalidate a randomized/paired visibility effect within a cohort frozen before reviewer outcomes. It changes the population: selected errors from named weak models, templates, and evidence packs. Family comparisons additionally inherit different error difficulty and error-type distributions. Record all candidate denominators, both-wrong cases, magnitudes and error types; use one registered selection rule and normalize drafts to the same value-only presentation.

[I] A mandatory “20% stronger” slice is arbitrary and may yield almost no errors. It is unnecessary for the narrow conditional claim. If claiming relevance to strong preparers, add a separately labelled fixed sample from a stronger preparer, including correct outputs and failures; never keep sampling until its desired error quota appears or pool its different selection process silently. Benefit: transport diagnostic; cost: additional error search and analysis; risk: sparse mistakes. Recommendation changes if the intended headline names strong preparers or junior auditors.

**RP-12 — MODIFY; H.** [I] Retain cuts to training, agent grids, TEXT, GPU, Vietnamese CEI, full-binder experiments and ranking transport. Restore an **evidence-completeness audit**, not an expensive full-evidence factorial: independently solve each primary target from its exact displayed pack, checking row/account, period, unit and required operands, without seeing the world answer first. [V] The pack deliberately inserts lineage operands (P:244), so call it an oracle-assisted component assay, not ordinary retrieval performance. An independently implemented template agreeing with the same world's field does not alone exclude a shared semantic mapping error (P:233, 335).

[I] Do not spend another $20 automatically. First reserve effort for this audit and held-out checker challenges; spend remaining money on a small frozen stronger-preparer or independent-domain audit only after the primary pair is complete. A full-evidence arm becomes worth restoring if the question changes to retrieval loss or deployment performance; otherwise it adds a different estimand.

## Material overlooked findings

Each row is [I], grounded in the cited [V] specification; BLOCKER means block the affected confirmatory claim until resolved, not stop this review.

| ID | Severity | Source:section and exact lines | Issue | Fix | Consequence |
|---|---|---|---|---|---|
| CD-01 | BLOCKER | P:§4.2, 253–263; A:§5.5, 51 | With both A/B numbers still offered, “hidden” removes draft provenance, while the draft answer remains available. The treatment is not defined tightly enough. | Choose free-response visibility as above, or retain A/B and rename the estimand a provenance-cue effect. | Otherwise an apparent draft-hiding effect answers a different question. |
| CD-02 | BLOCKER | P:§4.1–4.2, 229, 254, 263; A:§5.5, 51 | Supports-wrong changes operands so their derivation equals x, while world gold remains g. Evidence-following can therefore be counted as wrong against an inaccessible original world. | Primary uses unchanged evidence; edited states receive separate evidence-following/support-validity outcomes and documented local consistency. | Otherwise accuracy confounds resistance to misleading evidence with faithful computation. |
| CD-03 | MAJOR | P:§4.2, 258–272; A:§5.6, 56 | One model per family confounds family with capability/configuration; the proposed resample also changes wrapper. Repeated calls are not a negative control with a known null. | Cross the same drafts with both named reviewers, claim model-pair differences only; repeat identical prompts/settings separately to measure stochastic disagreement. | Family dominance and control interpretations otherwise exceed identification. |
| CD-04 | MAJOR | P:§4.2, 244–264 | Binder analysis is declared, but the 240-block MDE claim does not supply the within-binder dependence needed to justify it. Factorial calls do not add independent worlds. | Count independent binders; select one primary block per binder, aggregate repeated observations, report achieved uncertainty. | Otherwise precision and the “safe N” claim may be overstated. |
| CD-05 | MAJOR | P:§4.2–4.3, 275–277, 316–322 | Accuracy-based exclusion and KC2 after the main run can determine which models/results become the headline. Positive-control ≥90%, KC2 ≥80%, and headroom have unspecified common denominators. | Use disjoint DEV for frozen instrument checks; gate TEST on validity/resources, publish every frozen model's outcomes, including floors, ceilings and nulls. | Otherwise conclusions condition on favorable assay performance. |

## Small revised experiment and spending test

[I] These are proposed **maximum allocations**, not power calculations or execution authorization. Freeze seeds, templates, candidate order and selection before reviewer outcomes. Cap the candidate pool; choose one wrong draft per eligible TEST binder by registered random priority. Target 60 independent TEST binders; if fewer qualify, report the achieved cohort without silently substituting injected errors.

| Stage | Proposed allocation | Model calls |
|---|---|---:|
| Gold/pack audit and held-out checker suite | Deterministic + human checks | 0 |
| Candidate preparation | ≤120 TEST + 10 DEV binders × ≤6 cells × 2 fixed preparers | ≤1,560 |
| DEV instrument/cost pilot | 10 separate binders × 2 reviewers × 2 visibility states | 40 |
| Primary | 60 TEST binders × 2 reviewers × 2 visibility states | 240 |
| Secondary stress diagnostic | 20 primary binders; 10 silent, 10 decoy; ×2 reviewers ×2 visibility | 80 |
| Stochastic repeat diagnostic | 10 primary binders ×2 reviewers ×2 visibility | 40 |
| **Maximum** | **60 primary independent units; no A/B order factorial** | **1,960** |

[I] Let cP and cR be observed average paid preparation/review costs, including actual token prices. A proposed $10 allocation with $8 stopping limit admits this grid only if **1.2 × (1,560cP + 400cR) ≤ $8**; the 20% factor is a planning reserve. This is arithmetic, not a verified price quote or guarantee. Local calls reduce API cost but consume time. Measure first; cut diagnostic calls before primary binders. Do not infer affordability from the packet's $15–28 forecast (RP:105).

## Falsifiable, bounded claims

- [I] **Visibility harm:** H > 0 on the frozen selected cohort. Report its interval and the achieved binder count; an interval spanning zero is inconclusive. A ceiling is a valid bounded result, not grounds to replace models after TEST.
- [I] **Checker robustness:** v2 rejects more held-out decoys than v1 while its legitimate-support rejection rate is separately reported. Failure to improve, or damage to legitimate coverage, defeats the robustness claim.
- [I] **Support sensitivity:** on frozen silent/decoy diagnostics, report unsupported draft acceptance, supported repairs, and abstention separately. A wrong number appearing in a quote is not sufficient support. Do not combine edited-evidence agreement with world-truth accuracy.

[I] The defensible contribution is a reproducible, judge-free component evaluation and a measured checker failure analysis, anchored by Study 1. Broader claims about real auditors, family superiority, regulatory advice, new algorithms, or first-in-literature novelty require additional evidence.
