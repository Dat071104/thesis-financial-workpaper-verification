# Panel 08: Methodologist / Statistician report

Labels: VERIFIED = checked on disk or a primary page; REPORTED = secondary; INFERENCE = my estimate or derivation.

## 1. Verdict
Process rigor (frozen prereg, firewall, ledger, snapshot receipts) is well above student norm, but the inferential core is thin: about 34 failing criteria in DEV+PILOT and about 34 in FINAL (INFERENCE from `docs/plan/01` §8.2), 22 FINAL tasks, 3 FINAL binders. Every confirmatory claim is underpowered by the plan's own table, and L1-L3 as drafted would give wide, model-dependent intervals. T0 should deliver G1, judge-only E2 and replay tables by 11/16 (about 70%), but a human-validated G2 decision by then is about 40% (INFERENCE): latency is STOP/resume cycles and human waves, not compute.

## 2. Weaknesses, ranked
1. **FATAL for the headline "certified repair at alpha = 0.05" (L2).** 15-23 calibration tasks from 3 binders cannot certify it (3D), and a binder-level split is not an exchangeable random split. MAJOR if recast as a procedure paper.
2. **MAJOR: latency-bound schedule.** VERIFIED (`CHECKPOINT.json`, `HEARTBEAT.log`, `QUESTIONS\`): S4 in progress, S5 slots 0/69, S = $1.30, resume_count 15, Docker engine unreachable at resumes 8 and 11. Idle gaps after STOPs were about 4.2 h (Q004), 4.7 h (Q005), 7 h (Q006). Q001-Q006 came in 2 days; rulings R1-R17 in 3.5. One STOP idles every lane.
3. **MAJOR: G2 is likely INCONCLUSIVE, then "Claude rules".** With about 34 errors, Ĥ_CR ≥ 0.05 is about 2 net criteria; FSRM ≥ 5 on ≥ 3 tasks and LB80 > 0 are noise-sensitive. A discretionary ruling is itself a forking path.
4. **MAJOR: the forking-paths window closes when the T0 package is opened (~11/14).** v2-C is unfrozen, so this is still fixable.
5. **MAJOR: L1 "ceiling" is not point-identified** (3C). The both-miss cells that define blind spots are never human-checked (G2 CTRL is 20 items), so judge false-FAILs masquerade as reviewer blind spots.
6. **MAJOR: replay selection bias.** `REPLAY_OK_FULL` conditions on a post-treatment variable. The §4.1 Manski bounds cover CR/KR, not correlations.
7. **MAJOR: L3 confounded and underpowered (3E); L4 pooling invalid (3F).**
8. **MINOR: G1(c) discriminates weakly.** CP 80% lower bound for 24/30 = 0.713 (computed). P(pass) is 0.35 at true agreement 0.75, 0.61 at 0.80, 0.85 at 0.85.
9. **MINOR: NIM_KR = 2 pp is about 4-5 of about 227 correct criteria.** With 22 clusters, UB(ΔKR) ≤ 2 pp may need M* to reduce corruption vs B1-NEW (INFERENCE). Simulate before freezing v2-C.
10. **MINOR: luna judge and luna backbone share a family.** Contrasts partly cancel it; absolute CR/KR do not.

## 3. Fixes and designs

### 3A. Critical path (Job 1)
Machine time if uninterrupted (INFERENCE from observed pace: 525 votes in about 4.4 h for DEV+PILOT; FINAL part about 1.1 h on relaunch): PRE-2 2-4 h; B0-REJUDGE 2-4 h; S5 (69 runs, ≤2 containers, ≤30 min each) 9-17 h plus retries; E2 judge (about 1,590 requests) 5-12 h; 230 replays unmeasured, guess 3-10 h; E1b grading 4-14 h. That is 2-3 calendar days; add 4-8 more STOPs (S5, S7, S8 are untested paths) at about 5 h idle each, so 1-2 days more.

**Do now, as numbered rulings, with no change to `23` or `25`:**
- **Lane independence.** An open question in one lane (R-EVAL, R0 agents, R-AUDIT replay) does not halt the others. STOP stays campaign-wide only for key, ledger or firewall issues.
- **Launch S5 and S7 now,** without waiting for PRE-2 (the prompt allows it).
- **Release CALIB once the cohort exists.** It does not depend on B0-REJUDGE.
- **Compute G1(a)/(b) now** if the frozen text allows reading them from PRE-1 aggregates. PRE1-R is the biggest branch (about 6 h plus a full rebuild).
- **Pre-answer STOP classes:** agent timeout, INFRA_FAIL, replay mismatch, unreadable xlsx, Docker down. Disable sleep and Windows Update; cap Docker memory; run at most 1 replay container beside 2 agent containers.
- **Pre-book humans.** CALIB 1 h; G1C 2-3 h; G2 likely 3-5 h each (error cohort about 34, so FB and BF are probably census); reconcile 2 x 2 h. Log minutes per item on CALIB.

| Dates | Milestone |
|---|---|
| 11/01-02 | PRE-2, S5, S7 start; G1(a)/(b) |
| 11/03-04 | B0-REJUDGE; worksheet; CALIB out |
| 11/05-07 | CALIB scored; G1C labels + reconcile |
| 11/06-09 | S5 done; E2 judging |
| 11/09-10 | Judge-2; G2 packets |
| 11/10-13 | G2 labels + reconcile |
| 11/13-16 | S10, S11, S12 |
| 11/16-18 | Claude ruling, Report #1, deck |

Float is 1-2 days; PRE1-R or a Docker outage consumes it.

**Minimum viable midterm if S10 slips.**
- **Tier A (no humans):** G1(a)/(b); δ_noise and flip rates; the B0-REJUDGE noise floor; luna B1-NEW CR/KR and FFP with judge-only labels, stamped "non-gate preview, unvalidated by humans"; DEV replay-fidelity tiers; ledger and receipts.
- **Tier B:** adds CALIB + G1(c).
- **Tier C:** the G2 gate. Never state GO or NO-GO from judge-only numbers.

### 3B. Registering new analyses without forking paths
- **Pre-package addendum (urgent).** Write `PREREG-L` before the T0 package is opened; hash and commit it, and email the hash to the professor as a timestamp. It fixes estimands, estimators, seeds, exclusions and tables for L1 and the L2 protocol, using only the CSVs `23` §9 already emits. Anything written after opening is exploratory.
- **v2-C tiers.** C = confirmatory (H1, H2, fixed-sequence). S = secondary: registered estimators, CIs only, no alpha spent. X = exploratory: labelled post hoc, no inference, with a count of analyses examined. Unregistered analyses default to X.
- **Closed post-INCONCLUSIVE menu** (narrow P5, pre-listed augmentation, stop) instead of "Claude rules".
- **Blind-analyst run.** Freeze and hash code; test on synthetic and DEV data; run once on PILOT inside the evaluator role; log access.
- **Robustness grid.** Pre-list alternative scores and cohorts; report all.
- **FINAL opens once;** L1 and L2 FINAL analyses are registered inside that opening.
- Preregistration alone does not stop result-neutral forks (REPORTED).

### 3C. L1: blind-spot ceiling
- **Identification.** With 2 repeats, E[p] and E[p²] of the per-error miss probability are identified, if repeats are independent given the instance (untestable). Han: R repeats give R moments; the ceiling is ill-posed (VERIFIED). My derivation (INFERENCE): the atom at p = 1 satisfies a ≤ Var(p)/E[(1−p)²], lower bound 0. Report that identified upper bound; beta-binomial or NPMLE fits are model-dependent sensitivities.
- **Precision.** With about 34 errors, SE of test-retest κ is about 0.15-0.2 (INFERENCE); pool across the 10 reviewers.
- **FINAL R = 2** may feed L1 only if registered in v2-C.
- **Judge-error correction.** Human-audit a random 30-40 both-miss items per binder; apply Rogan-Gladen with CI (about 2-3 h per grader).
- **Replay anchor ($0 replay, under $1 judge).** Replay luna's own 23 B1-NEW trajectories, whose true workbooks exist from E2, and compare verdicts. This measures fidelity bias on the outcome.
- **Selection bias.** IPW on pre-treatment covariates (task, model, n_cmds, write type) plus a tipping-point analysis; always show the coverage table.

### 3D. L2: cleanest certified-repair design
- **Score.** Fixed on DEV before PILOT access, from build-side signals only (checker tier, swap-and-agree, vote agreement), with a registered random tie-break. Discrete scores make it a small threshold family; say so.
- **Calibration set.** PILOT only (DEV tuned the score). If PILOT also selects M*, register the candidate arms with Bonferroni.
- **Unit.** Task cluster, since blocks share evidence and run. Test E[B_t − αM_t] ≤ 0 (broken minus α × repaired, per task) with a bounded-mean bound; cap repairs per task (≤ 2) to bound the range.
- **Risk.** Primary: harmful fraction among repaired blocks, from a census of all repaired PILOT blocks by two blind reconciled graders (about 30-60 blocks, 2-4 h each); no outcome-stratified sampling. Secondary: KR over all originally-correct criteria.
- **Bound.** Fixed-sequence Learn-then-Test (REPORTED), strictest threshold first, order registered before labels. Exact binomial tail (CP) for binary harm; Hoeffding-Bentkus only for non-binary loss.
- **Minimum size, delta = 0.1, CP (computed):**

| Repaired blocks needed | α = 0.10 | α = 0.05 |
|---|---|---|
| 0 harms | 22 | 45 |
| 1 harm | 38 | 77 |
| 2 harms | 52 | 105 |

  At task level, n tasks with 0 violating tasks certify only 1 − 0.1^(1/n): 0.142 at n = 15, 0.095 at n = 23. So α ≤ 0.10 is infeasible on PILOT alone.
- **Base KR near zero.** If 0/40 repaired blocks break, nothing is certifiable at α = 0.05 (needs 45): a data shortage, a flat risk-coverage curve, and a CP interval relabelled. If base risk exceeds the target, abstention ≥ (μ−α)/(M−α) (Kotte, VERIFIED); run that feasibility test on DEV first.
- **Validation.** FINAL has little power: with 30 repaired blocks and true risk 0.05, P(certify α = 0.10) ≈ 0.21 (computed). Validate coverage on synthetic L4 (hundreds of tasks) plus leave-one-binder-out on FAB; call FAB a demonstration.
- **Novelty.** No repair-specific conformal paper found; nearest are conformal factuality (retains sub-claims) and conformal language modeling (REPORTED).

### 3E. L3
Hold artifacts fixed (luna W0 and FRESH) and swap only the adjudicator. Compare accuracy-normalized overlap (κ or CAPA-style), since weaker models miss more regardless of family. Power with 34 errors (computed, within-error correlation 0.5 assumed): paired MDE80 ≈ 0.24, interaction MDE80 ≈ 0.48. VP-CONTROL's FinQA check did not replicate. Demote to S or cut.

### 3F. L4
Never pool synthetic with FAB: different gold (hidden world vs rubric plus LLM judge), error source, population and estimand. B3 repaired 460/460 planted errors on the mock (VERIFIED, `STATE.md`), so planted errors will saturate. Run real agents on synthetic binders instead, graded by auto-gold. Report side by side as separate studies, each with its own prereg; use synthetic for procedure validation only.

## 4. Cut
L3 as confirmatory; the L2 headline "certified α = 0.05" on FAB; the L1 point-estimated ceiling; any pooling; a judge-only G2 preview as a claim; L5 until L4 gold exists.

## 5. Answers to draft §5
- **Q2:** L1 (with human audit and replay anchor) > L2 as protocol plus synthetic validation > L4 as a separate study > L3 (cut).
- **Q3:** T0 yes, with the tiers above. Full G2 by 11/16 is about 40% unless the lane ruling issues and S5 starts now.
- **Q1:** a committee will see 22 tasks, one backbone, one judge family, one benchmark, no confirmatory power. Defend with process and measurement novelty, not method superiority.

## 6. Overall final product verdict
- **G2 GO (~25-35%, INFERENCE):** full chain to E4. The likeliest E4 label is INCONCLUSIVE (UNDERPOWERED) unless the effect is ≥ 15-20 pp (plan: power 0.18-0.73 at 15 pp). A descriptive-CI thesis is still defensible.
- **G2 INCONCLUSIVE (~35-45%):** a pre-registered menu decides; otherwise the thesis inherits an arbitrary fork.
- **G2 NO-GO (~25%):** RQ1 (10-reviewer CR/KR under replay), a human-validated grader study, shared-error analysis, system demo. Honest, small, workshop-grade.
- **Strongest claims:** first human-validated agreement and noise estimates for FAB's LLM grader; an auditable process; a human-audited common-mode rate.
- **Weakest claims:** method superiority; L2 certificates; the L1 ceiling; replay-reconstructed RQ1a; generalization beyond 6 synthetic binders.
- **Score (statistics lens): current plan 5/10** (process 8, inference 4). **Best upgraded plan 6.5/10:** adds the pre-package addendum, human audit, replay anchor, tiered registry and synthetic-scale validation. 22 tasks and 3 binders cap it near 7.

## 7. Sources
- Han 2607.13918, VERIFIED: https://arxiv.org/abs/2607.13918
- Kotte 2606.29054, VERIFIED: https://arxiv.org/abs/2606.29054
- Learn then Test, REPORTED: https://arxiv.org/pdf/2110.01052
- Conformal language modeling via posterior sampling, REPORTED: https://arxiv.org/pdf/2606.03731
- Conformal factuality (Mohri and Hashimoto 2024), REPORTED: https://object.cloud.sdsc.edu/v1/AUTH_da4962d3368042ac8337e2dfdd3e7bf3/ml-papers-txt/ICML/2024/language_models_with_conformal_factuality_guarantees__990a7ae2.txt
- Preregistration deviations, REPORTED: https://arxiv.org/pdf/2408.12347
- Local, VERIFIED: `docs/plan/23`, `docs/plan/01` §5/§7.5/§8, `docs/prompts/25`, `T0_STATE\CHECKPOINT.json`, `HEARTBEAT.log`, `QUESTIONS\` names.
