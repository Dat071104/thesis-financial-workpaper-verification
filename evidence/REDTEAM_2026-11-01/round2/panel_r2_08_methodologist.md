# Panel R2-08 Methodologist: report on proposal v1

Legend: V verified (disk or primary page); R reported; I inference ("computed" = my simulation or exact calculation, a kind of I).

## 1. Score
**6.5/10** (round 1: plan 5.0, upgrade ceiling 6.5; +1.5 vs plan). v1 adopted my fixes on paper, but nothing is registered, RQ4 has no design, several claims stay unidentified, and v1 inherited a sizing error of mine. 8.0 if section 3 items 1-7 are delivered.

## 2. Still wrong (ranked)
**1 MAJOR, clock.** No registry exists. When the T0 package opens (~11/14) every RQ1 analysis becomes exploratory. Hash and OSF-timestamp PREREG-L and PREREG-G by 11/13.
**2 MAJOR.** Unidentified or uncertifiable wording (6c).
**3 MAJOR.** RQ4 carries the large-n story with no size, power, registry or validity rule (6b); unregistered, it is a forking-path generator.
**4 MAJOR, my error.** "30-40 both-miss items per binder" (my round 1, copied into v1) is infeasible: the whole error cohort is about 34 across 3 binders (I). Do a census; G2's CTRL stratum (20 concordant error items, `23` 5.6) already has human labels.
**5 MAJOR.** T0 cannot confirm "review breaks correct work" unless breaks are common. Sign-flip power for KR_B1 above the 1.5% noise floor, 23 tasks (computed): 0.18-0.37 at KR 5%, 0.56-0.79 at 8%, 0.76-0.92 at 10%.

**T0-R18 review.** Header numbers match `CHECKPOINT.json` (V). It implements my lane advice; defects remain.
**Docker (MAJOR).** The lane table gives EVAL no Docker, and 2.4 caps "replay/recalc" at 2 without assigning recalc to a lane. V: `recalc_docker.py` (P0 A3, source of the T0 copy) runs `docker run` per uncached workbook with no outer timeout, no `--memory/--cpus`, and one shared `recalc_stage` directory deleted on entry. S6 and E1b grading need it (`23` 2), so recalc containers race and exceed the cap. An outage should pause S6/E1b, not S4/S8.
**Docker bias (MAJOR, I).** I advised at most 1 replay beside 2 agents; R18 allows 2+2. FRESH outlasts B1-NEW; if the ~30-min agent limit is wall-clock, contention costs FRESH more timeouts, INFRA_FAIL keeps W0, and H_CR/G_R drift toward NO-GO. Fix: 1 replay until 10 S5 slots set a baseline; log containers running and wall time per attempt; pre-declare a sensitivity dropping slots that overlap 2 replays.
**Ledger (MAJOR).** 2.3 lets the controller "write the ledger row"; `23` 7.1 allows one writer: reserve and settle only via the service. The "spend not matching the ledger" trigger is now campaign-wide, but with three lanes F>0 always and key usage lags: compare only at quiescence or within F+eps after a 10-min recheck, else spurious 4-7 h STOPs. Log 429s per lane.
**Checkpoint (MAJOR).** 2.3 lets the controller write it; 3.3 says R0 only. A script plus an LLM session read-modify-writing one JSON lose updates; atomic rename does not prevent that; `25` 7.7 then STOPs (hours lost, not data). Fix: controller owns append-only `SLOTS.jsonl`; R0 derives `slots`. An AGENT-lane STOP is an R0 STOP (I).
**MINOR.** Two files share ID T0-R18 (standing rule in one only). `output_pre2` sits inside `PRE1`: use explicit file lists, not recursive globs; test PRE-1 consensus is unchanged. Not adopted: G1(a)/(b) from PRE-1 now; CALIB before B0-REJUDGE.

## 3. Path to 9/10 and 10/10
1. PREREG-L hashed, OSF-timestamped before the package opens. FEASIBLE; $0, 2 d.
2. PREREG-G (Study 2) frozen the same day. FEASIBLE; $0, 2 d.
3. Midterm tiers; no GO/NO-GO from judge-only numbers; closed INCONCLUSIVE menu in v2-C. FEASIBLE; $0, 1 d.
4. Study 2: 120 binders, R>=4 repeats, >=2 named models per level. STRETCH (AI-built gold); $110-180, 4-5 wk.
5. Gold audit, 150 cells, zero errors (upper bound 2%; 50 cells give only 5.8%, computed). FEASIBLE; $0-60, 6 h.
6. alpha 0.10 certified at Stage 1, 0.05 only if harm<=2.5%; violation rate over 200 re-splits <=delta. STRETCH; up to +$180, 3 wk.
7. Construct-validity gate, K>=10. FEASIBLE; $30-60, 1 wk.
8. G1 extension: >=100 semantic items, 2-3 CPAs (kappa SE about 0.07). STRETCH; honoraria, 8-10 h per rater.
9. Process-validity package (e). FEASIBLE; $0, 1 wk.
10/10: registered replication on real audited workpapers (>=200 expert-labelled errors), second benchmark, external statistician audit. OUT OF REACH ($5k+, NDAs).

## 4. Ceiling
Yes: a two-study paper. Study 1 (FAB): registered measurement of grader validity, fix/break, human-corrected common-mode share. Study 2 (FAB-Gen-Verify): about 500 errors with exact gold, R>=4 repeats (first empirical blind-spot bound on agent artifacts), evidence-vs-model factorial, Learn-then-Test certificates validated by 200 re-splits, validity gate, released resource; CPAs audit gold and grader. Statistics ceiling about 8.5; more needs external real-world replication.

## 5. Add / cut
**Add:** Study 2 to PREREG-G with R>=4 (n from about 34 to about 500 errors). **Cut:** the "11 reviewers" headline. Replay-based CR/KR for 10 models (about 34 errors, tier-selected) becomes an S-tier appendix; cross-model claims move to Study 2, where each model's true workbook meets exact gold.

## 6. Deliverables

### 6a. PREREG-L outline (file by ~11/13)
Sections: 0 status, hash, OSF and email timestamp, secondary-data declaration (van den Akker 2021); 1 data lock (no verdicts seen); 2 cohorts, missing data (`01` 5); 3 estimands; 4 inference (task-clustered bootstrap B=10,000 seed 20261010; sign-flip tests; binders are strata, no binder p-values); 5 selection; 6 judge-error correction; 7 tiers, labels; 8 code freeze (debug on simulator and Study-2 DEV seeds; one run; deviations logged); 9 amendments, X-count. CSVs of `23` 9: A PRE-1/PRE-2 consensus; B raw votes; C human labels plus G2 weights (VERIFY_IN); D replay fidelity; E ledger; F access log.

**CR, KR, NetFix** (luna B1-NEW, k=3 symmetric; B0-REJUDGE = noise floor; A,B; S): CR=Σf_t/Σe_t; KR=Σb_t/Σr_t; NetFix=(Σf_t-Σb_t)/Σe_t.
**Excess break** (A,B; **C, the only one**): dKR=KR_B1-KR_B0>0; sign-flip on d_t=b_t(B1)-b_t(B0), one-sided 0.025; otherwise INCONCLUSIVE (UNDERPOWERED).
**Common-mode** (A,B; S): CM_F=Σ1[zF=0,z0=0]/Σe_t=1-FFP; CM_all (every attempt misses); CM_2 (`23` 4.2). MAJORITY if LB90>0.5, MINORITY if UB90<0.5, else UNRESOLVED.
**Atom bound** (FRESH, FRESH-s2, validated errors; A,B,C; S): X1,X2 misses; m1=mean((X1+X2)/2); m2=mean(X1X2); V=m2-m1² (m1² from cross-task products); a_UB=clip(V/(1-2m1+m2),0,1); 90% task-bootstrap UCL; lower bound 0. At n about 34 the UCL is about 0.4-0.7 (computed): weak, not vacuous.
**Judge-error correction** (A,B,C; S): design-based with G2 weights, PRE-rejected items leave numerator and denominator; Rogan-Gladen (q+Sp-1)/(Se+Sp-1) on the semantic class only, Se/Sp from G1(c) plus G2 CTRL, joint bootstrap, withheld if Youden J<0.5.
**Replay anchor** (A,B,D + new; S): luna's 23 true B1-NEW workbooks vs their replays, paired by criterion: d(CR), d(KR), kappa, by fidelity tier.
**10-model table** (A,B,D; S): Hajek IPW, logistic P(REPLAY_OK_FULL) on model, binder, log n_cmds, write type, e_t, class mix, weights trimmed at 10; tipping shift in [-3,3] logits in P(fix) among excluded, report delta* where order or range flips; Manski bounds kept.
**X (counted):** CAPA/kappa across reviewers, extra splits, revision inertia, model ranks, unregistered FINAL use.
Needs a T0-R19 ruling before S12: R-AUDIT replays luna's 23 B1-NEW trajectories ($0), R-EVAL grades them gated k=1 (<$1); ship G2 weights; all-reviewers-miss packet (about 10-15 items, 1 h per grader) after S10. Anchor and packet are not in `23` 9.

### 6b. Study 2: FAB-Gen-Verify, engine for RQ2-RQ4
**Registry.** PREREG-G by 11/13: generator commit; disjoint seed ranges (builder DEV, CAL, TEST, CV; none from FAB FINAL); 3-4 templates; natural errors only; models; outcomes (fixed = cell equals gold; broken = gold-correct cell turned wrong); contrasts; LTT order; code hash.
**Size.** 120 binders, about 420 workpapers, about 480 errors (I); about 5,000 runs (producer 420; FRESH luna x4 1,680; FRESH other x2 840; shared-evidence reviewers 1,680; adjudications about 420), $110-180 (I). Stage 2 (+120 binders) triggers on repaired-block count and harm rate only, never on RQ2 results.
**Power** (computed; binder and error random effects, 4 paired cells, cluster-robust t). Primary IS-SO (independent evidence, same model vs shared evidence, other model), effect 0.30: power 1.0 from 30 binders. Interaction MDE80: 0.15 at 60 binders, 0.10-0.11 at 120, 0.07-0.08 at 240; FAB (n about 34): about 0.48. Inference is conditional on named models; "family" is not identified.
**Atom.** Sharp bound from R repeats = largest w with PSD Hankel matrices of (m_k-w) (computed). No-atom Beta(3,2): R=2 0.20, R=4 0.067, R=5 0.048. Atom 0.3: 0.37, 0.314, 0.308.
**LTT** (delta=0.10, exact binomial, 80% certification probability). alpha 0.10: 52 repaired blocks if true harm 2.5%, 128 if 5%. alpha 0.05: 105 at 1.25%, 282 at 2.5%, 446 at 3%. Unit = binder, repairs capped at 2, bounded-mean test (Waudby-Smith-Ramdas), design effect 1.1-1.3. About 80 calibration binders certify 0.10 if harm<=5% (35 if 2.5%); 0.05 needs about 180 and harm<=2.5%, and is unattainable at harm>=4%. Validate on 200 re-splits: violation rate <=delta+2 MC SE.
**Construct validity.** K>=10 pipelines on 40 CV binders ($30-60); Kendall tau_b of Study-2 net-fix vs the FAB paper's per-model gains (R); critical tau 0.42 (K=10), 0.50 (K=8). Power at latent SD 0.15 (computed): 0.65-0.77 with paper ranks, 0.36-0.45 with T0 replay ranks, so use paper ranks. Pass = tau>=critical and 3 pre-listed contrasts keep sign; fail = "synthetic only, no transport".
**Anti-forking.** Registry before the package opens; builders see no PILOT or FINAL numbers; no pooling; a concordance table of every pre-declared contrast in both studies; fixed abstract template; negative-control contrasts (model vs itself, shuffled labels); analysis-count disclosure.

### 6c. v1 wording to change
"governed more by the independence of its evidence than by the reviewer model" is causal and unidentified on FAB (evidence confounded with prompt and tools; n about 34). Say: "We test, on a generated environment with exact gold, whether independent-evidence review repairs more and corrupts less than shared-evidence review, for the named models."
"11 reviewers and two model families": one model per arm, replay-selected. Say: "luna plus 10 replayed models; Study 2 contrasts named models".
"human- and auditor-validated grader": 30 items, authors as raters. Say: "calibrated against two student raters on 30 criteria (agreement, 90% CI) plus a CPA subset".
"risk-coverage guarantee, validated at scale"; "LTT with Clopper-Pearson": valid only for generator-distributed binders; CP needs one block per cluster. Say: "finite-sample bound for Study-2 binders; on FAB an empirical curve, no certificate".
"Inference is binder-clustered everywhere": 3 binders give 2³=8 sign flips, minimum one-sided p=0.125 (V). Say: "task-clustered on FAB, binders as strata; binder-clustered only in Study 2".
"identified upper bound on the blind-spot atom" and the fallback "recover only errors not common-mode with the generator": needs conditionally independent repeats (T0: FRESH only) and validated errors (systematic judge false-FAILs look like p=1); lower bound 0; W0's preparer is unknown (`01` 8.2, V). Say: "at most x% (90% UCL) of validated errors are missed by every independent redo; common-mode = persistence under independent luna re-performance".

### (d) Demo as evidence
Run frozen code on pre-specified cases (first 20 TEST seeds in order, failures shown, commit hash visible). Show the confusion table (repaired correctly, harmful, abstained, escalated), the risk-coverage curve with its scope ("generator-distributed binders only") and workload per binder. Add a paired reader study: 12 readers (students plus 2-3 CPAs) x 16 workpapers, counterbalanced with/without verifier; outcomes detection, wrongly accepted repairs, minutes; compare with the better of human-alone and tool-alone (Bansal 2021, V). Power 0.74 for +20 points, 0.90 for +25; 8x12 gives 0.31-0.62 (computed), so call it a pilot. Label invented cases as illustrations.

### (e) AI-assisted way of working
Yes, it creates validity threats. Advisor (Claude), panel (Claude subagents) and evaluator share a lineage (I); larger models' errors are highly correlated (Kim 2025, V) and judges favour their own outputs (Panickssery 2024, V). The panel is about 1-2 independent reviewers, not 8 (I). Case: my "30-40 both-miss" slip passed into v1. Report: provenance table (role, model, version, date, human sign-off); AI-use declaration; a planted-flaw recall test of the AI reviewers on 10 seeded errors in a draft prereg (the thesis method turned on itself); cross-family plan review (Sol plus one open-weight model); supervisor sign-off on PREREG-L/G; every prereg number re-derived in code.

## 7. Sources
Han 2607.13918, V: https://arxiv.org/abs/2607.13918 . Learn then Test, R: https://arxiv.org/pdf/2110.01052 . Waudby-Smith and Ramdas, V: https://arxiv.org/abs/2010.09686 . Rogan and Gladen 1978, R: https://pubmed.ncbi.nlm.nih.gov/623091/ . van den Akker 2021, V: https://open.lnu.se/index.php/metapsychology/article/view/2625 . Bansal 2021, V: https://arxiv.org/abs/2006.14779 . Kim 2025, V: https://arxiv.org/abs/2506.07962 . Panickssery 2024, V: https://arxiv.org/abs/2404.13076 . Local V: `23`, `01`, `25`, T0-R11/14/17/18, `CHECKPOINT.json`, `recalc_docker.py`.
