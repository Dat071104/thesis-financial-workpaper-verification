# Panel R3-04: methodologist, $0 analytics and minimal PREREG-L

Legend: V = read on disk; R = reported (round-2 panel, paper); I = inference. "Computed" = my exact binomial arithmetic from stated inputs (a kind of I). Sources in §6.

## 1. Verdict on the lean candidate
**Right:** money only where a claim is bought; block-level Study 2 with no harness or Docker; K>=10, Layer 2 and paid GPU cut. Every statistic is now hand-derivable.

**Wrong (ranked):**
1. **MAJOR.** K4's certificate breaks if blocks share a binder: Clopper-Pearson (CP) needs exchangeable units (R: R2-08). The generator costs no API, so draw ONE block per new-seed binder; blocks are then i.i.d. over seeds.
2. **MAJOR.** K3 promises "FA" on T0. luna B1-NEW is the official FAB review that rewrites a workbook and emits no ACCEPT statement (V: `23` §5.1), so FA is undefined there. Report the residual miss rate (1-CR); FA belongs to Study 2/EIR.
3. **MAJOR.** K6 (2 CPAs, 40-60 items) supports agreement counts, not "validated grader": kappa SE about 0.11 at n=40 (computed).
4. **MAJOR.** K2 hashes PREREG-G by 11/13, but no Study-2 datum exists; only Study 1 is on a clock (human labels open about 11/14). File PREREG-L in full, G as a 1-page stub, full G before the first adjudicator call (about 11/22).
5. **MAJOR.** The luna judge grades luna arms and ten other models; self-preference is unmeasured (R: Pombal, in R2-13). Use judge-2 agreement by arm (registered, `23` §5.6, V) and the judge-free deterministic stratum.

T0 (V, `HEARTBEAT.log` 11/01 12:22): Q008 open, PRE-2 not started, slots 0/69, S=$1.30. PREREG-L is written blind to all per-criterion verdicts.

**Grade (I, /10):** v2 executed about 8.0 (R: proposal 02 §12). Lean: $0 about 7.0; $50 about 7.6; $150 about 8.0. The gap to v2 is missing Layer 2 and CPA depth, not statistics.

## 2. Optimal plan at three caps
| Cap | Do | Hours (SV1/SV2/builder) | Dates | Grade |
|---|---|---|---|---|
| $0 | PREREG-L; BROKEN and shared-miss censuses; density arithmetic; 10-model table descriptive; judge-2 agreement by arm | 14/12/6 (I; on top of frozen T0 grading, 8-10 h each, V roadmap 31) | memos 11/05-11/10; file 11/13; packets 11/14-12/05 | 7.0 |
| ~$50 | + CEI, N=80 paired natural-error blocks, 2 adjudicators (I: $15-30); certificate on >=52 repairs (I: +$5-10); 30 judge probes ($3) | +12/+14/+25 | spike 11/16-11/22; CEI 11/23-12/15; KC1 12/15 | 7.6 |
| ~$150 | + CPA honoraria ($50-80); second-family adjudicator; N=150 for the interaction | +8/+4/+10 | CPA round A by 12/20 | 8.0 |

## 3. Ranking (score per $, then per hour)
PREREG-L ($0, 12 h) > BROKEN census ($0, 3 h each; the only human-checked "do no harm" number) > shared-miss census (1 h each) > density arithmetic (1 h) > CEI primary N=80 ($15-30) > certificate ($5-10 marginal; fails if repairs < 22) > CPA-lean ($0-80, 3 h per CPA) > judge probes ($3) > last: binder p-values, 10-model ranking.

## 4. Cut / must-keep
**Cut:** IPW, tipping point, atom bound, CAPA, binder p-values, FA on T0, ranking, interaction claims below N=150.
**Keep:** `23` untouched; PREREG-L; both censuses; density grid; one block per binder; CEI primary; CP certificate at alpha=0.10; CPA agreement counts; Tier-1 memos.

## 5. Persona deliverable

### (a) Analysis set on about 23 tasks, about 34 errors, 3 binders
(About 34 errors is I: about 230 criteria x 13% fail.)
| Tier | Estimand | Why identifiable |
|---|---|---|
| **Headline** | Human-confirmed BROKEN count b_c of b_j judge-flagged breaks, luna B1-NEW, with CP bound | About 196 correct criteria: 0/3/6 confirmed breaks give 95% upper bounds 1.6/4.0/6.1% (computed). Task bootstrap beside it. |
| **Headline** | CR for luna B1-NEW, bracketed [human-confirmed, judge-flagged] | CP 90% half-width about 0.16 at n=34: 17/34 gives [0.35, 0.65] (computed). |
| **Headline** | Shared-miss census m of E validated errors missed by B1 and FRESH (CM_F) | A census. 12/34 gives [0.22, 0.51] (computed). |
| **Headline (arithmetic)** | Break-even KR* = pi*CR/(1-pi); at CR 0.4 and pi=1/3/13%: 0.4/1.2/6.0 pp | No data needed (R: R2-11). |
| Appendix | 10-model replay table (`23` §4.1 bounds); CR/KR by class; by-binder table without p; judge/judge-2/human agreement by arm; CPA severity of missed errors | Descriptive, coverage-conditional. |
| **Dropped** | KR significance test (power 0.18-0.37 at KR 5%, R: R2-08); binder p-values (minimum p = 0.125 with 3 binders, R2-08); FA; ranking | Underpowered or undefined. |

### (b) PREREG-L minimal (3 pages; addendum, S-tier, never edits `23`)
**Page 1, status and lock.** sha256, OSF timestamp, email to the professor; exact data-lock statement (no per-criterion verdict seen); relation to `23`.
**Page 2, estimands.** E1 CR/KR (as `23` §5.4) plus bracket; E2 BROKEN-confirmed, CP 90%; E3 CM_F (and CM_all with FRESH-s2): MAJORITY if lower 90% bound > 0.5 (k>=23 of 34), MINORITY if upper bound < 0.5 (k<=11 of 34), else UNRESOLVED; E4 residual errors per workpaper and the pi grid; E5 appendix list.
**Page 3, rules.** Task-clustered bootstrap B=10,000, seed 20261010 (as `23`); exact CP for counts; no new confirmatory tests; blind two-grader labels, hidden controls, AI-free attestation, UNRESOLVED never forced; deviations log; X-count; wording rules (f).

**Numbers needing a student Tier-1 memo (<=100 words each):**
| # | Number | Options (default) |
|---|---|---|
| 1 | BROKEN census cap | 15 / **25** / all flagged |
| 2 | Hidden control cells | 0 / **10** / 20 |
| 3 | Primary shared-miss definition | **CM_F** / CM_all |
| 4 | Shared-miss labels | **by 90% bound** / descriptive |
| 5 | CI level | **CP 90%** / 95% |
| 6 | Stratum headline-eligible at | 10 / **15** / 20 validated errors |
| 7 | Density grid pi | **1,3,13%** / 3,13% |
| 8 | Judge-error handling | **bracket** / Rogan-Gladen |
| 9 | New confirmatory tests | **0** / <=2 |
| 10 | Metamorphic probes | none / **30** / 60 (0 fails in 30 bounds false-FAIL at 7.4%) |
| 11 | CPA items | 30 / **40** / 60 |
| 12 | Study-2 stub: delta_min; N; alpha; delta; KC1 gold agreement | **0.20** / 0.25; 60 / **80** / 120; **0.10** / 0.05; **0.10** / 0.05; 45 / **48** of 50 |
| 13 | "T0 finished" | ask the professor by 11/05 |

### (c) Human-labelling budget (4 min per item, V roadmap 31; reconcile about 0.7 h joint)
| Item | n | Hours per grader | Minimum that supports the claim |
|---|---|---|---|
| BROKEN census | about 10 flagged + 10 controls | 1.3 | all flagged + 8 controls. 8/10 confirmed gives only a 49% lower bound; 10/10 gives 74% (computed). Claim "most", not "all". |
| Shared-miss census | <=34, one state (3 min) | <=1.7 | every both-miss item; sample 20 only if E>34 |
| CPA-lean | 40-60 | 2-3 per CPA | 30 items (20 G1C-semantic + 10 BROKEN); agreement >=0.75 (lower 90% bound) needs >=26/30 (computed). Add severity tags on validated errors (about 1 h). |

Frozen G1C/G2 grading (8-10 h each, V roadmap 31) is unchanged; CTRL already holds some both-miss items. New labels: about 3-4 h per student.

### (d) Study 2-lean statistics
**CEI primary contrast.** Paired by block: correct adjudication, draft hidden vs visible, on natural-wrong-draft blocks where the evidence supports gold. With psi = discordant share and delta = difference in marginals:
- `N = [1.96*sqrt(psi) + 0.84*sqrt(psi - delta^2)]^2 / delta^2`, about `7.85*psi/delta^2`.
- Exact McNemar check: power 0.80 at N=60 (psi 0.3, delta 0.2); 0.91 at N=80 (computed).

| psi / delta | N |
|---|---|
| 0.3 / 0.20 | 57-60 |
| 0.4 / 0.20 | 77-80 |
| 0.3 / 0.25 | 36-38 |
| 0.4 / 0.25 | 48-50 |
| 0.3 / 0.15 | 103-105 |

**Minimum:** N=60 for delta>=0.20 at psi<=0.3; N=80 is safe. KC1's 40 wrong cells per family give a per-family MDE of 0.24-0.28; pooled N=80, 0.17-0.20. An interaction needs about 2x N (I). Shared binders inflate N by 1+(m-1)*rho (m=6, rho=0.1: 1.5).

**CP / LTT certificate.** Unit = repaired block, one per binder. Harm = applied repair with value != gold. Certify when the one-sided CP upper bound <= alpha at confidence 1-delta.
- Zero harms: `n >= ln(delta)/ln(1-alpha)`.
- k harms: the smallest n with `sum_{i<=k} C(n,i) alpha^i (1-alpha)^(n-i) <= delta`, about `n = chi2_{1-delta}(2k+2)/(2*alpha)`.

| delta | alpha | k=0 | k=1 | k=2 |
|---|---|---|---|---|
| 0.10 | 0.10 | 22 | 38 | 52 |
| 0.10 | 0.05 | 45 | 77 | 105 |
| 0.05 | 0.10 | 29 | 46 | 61 |
| 0.05 | 0.05 | 59 | 93 | 124 |

With true harm 2.5%, 52 repairs certify alpha=0.10 with 80% probability; 128 are needed at 5% harm. alpha=0.05 needs 105 at 1.25% harm and 282 at 2.5% (computed; add 25%, power is non-monotone). At a 30% repair share (I), 52 repairs is about 175 binders. **Lean target: alpha=0.10, delta=0.10**; alpha=0.05 is "would need n" text only. Decoy false-support uses the zero-failure formula: 22 decoys, 0 passed, bounds it at 10% (90% confidence).

### (e) Drop vs appendix
| Item | Decision |
|---|---|
| IPW (Hajek), tipping point | **Drop.** `23` §4.1 already registers missing-data bounds students can derive. |
| Rogan-Gladen | **Appendix**, one worked example; Se/Sp from 30 items has a huge CI. The bracket is the registered correction. |
| Atom bound | **Drop.** Needs R>=4 repeats; T0 UCL about 0.4-0.7 (R: R2-08). The CP shared-miss census replaces it. |
| CAPA/kappa, KR sign-flip | **Drop** (noise; underpowered). |
| Replay anchor | **Appendix**, only if lane S7 runs by 11/10. |

### (f) Replacement wording
| Claim the lean plan cannot support | Write |
|---|---|
| "Reviewers break correct work" | "The judge flagged b of R correct criteria as broken in luna's reviews of 23 DEV/PILOT tasks; blind humans confirmed c (90% CP [lo, hi]). Three binders; descriptive." |
| "False assurance" on T0 | "Residual miss rate after review." FA only in Study 2/EIR. |
| "Common-mode share <= x%" | "Of E validated errors, m were missed by luna B1-NEW and FRESH (90% CP [lo, hi]): a census of this cohort, not a population bound." |
| "Certified / guaranteed" | "On n generator-seeded binders (one block each), k of n repairs were harmful; the one-sided 90%-confidence CP upper bound is x%, for generator-distributed blocks only." |
| "Evidence independence decides" | "In the CEI design, for the named models, hiding the draft changed correct adjudication by d points (exact 95% CI)." |
| "Grader validated by CPAs" | "Two CPAs agreed with the students' reconciled label on k/n items." |

## 6. Sources
V local: `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (§3.4, 4.1, 5.1-5.6); `docs/plan/31_ROADMAP_2026-10-23.md` (lines 176-182); `runs/FAB_D4_T0_2026-10-29/T0_STATE/` `CHECKPOINT.json`, `HEARTBEAT.log`; `evidence/REDTEAM_2026-11-01/plans/02_PROPOSAL_v2.md`.
R: `round2/panel_r2_02, 08, 11, 13, 14, 16` (Pombal 2604.06996 and LTT 2110.01052 only via these; 0 web calls). Binomial and McNemar numbers are my exact arithmetic (no files, no API).
