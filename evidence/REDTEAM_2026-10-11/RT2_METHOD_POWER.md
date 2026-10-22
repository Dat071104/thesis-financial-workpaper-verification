# RT2: Methodology and statistical power red-team (D4, plan v3 + A2)

**Date:** 2026-10-11. **Author:** RT2 (Claude, adversarial reviewer). Read-only review: no experiments, no API calls, $0.
**Inputs read:** `13_BAO_CAO...html` §3, §5–§7; `01_PLAN_LOI_D4.md` §2, §4–§8; `02_REGISTRY`; `07` (C-03); `08` (★ section); `12`; Sol 6.1 review (S3); PREP-1 report (346 LLM-judged + 187 deterministic criteria).
**Scripts and raw results:** `REDTEAM_2026-10-11\_rt2_scripts\` (`sim_core.py`, `run_all.py` → `results.json`, `make_tables.py`, `pkg_cells.py`, `midp_check.py`). Pure Python stdlib. Results use 3,000 simulations per cell (2,000 for package cells), so the Monte Carlo SE is ≤ 0.011.
**Labels:** every number from my simulation is **INFERENCE** under the assumptions in §2.0. External references are tagged VERIFIED / SECONDARY / UNVERIFIED.

---

## 1. Verdict (5 lines)

1. **As written, a confirmatory POSITIVE is nearly unreachable.** Realistic P(H1 = POSITIVE) is ≈ **0.03 at ΔCR = 10 pp** and ≈ **0.08 at 20 pp**. The ΔCR test alone gives 0.13 / 0.45, and the earlier illustration (0.19 / 0.67) overstates the chance of a POSITIVE label by 3–7×.
2. **ΔCR is not the binding constraint.** KR non-inferiority at 2 pp has power ≈ 0.22 when true ΔKR = 0. The severity rule (count_M ≤ count_opp) passes only ≈ 0.55 of the time when the two arms are equally safe. G-POWER (§7.6) checks neither.
3. **One FATAL validity bug.** Fingerprint-inherited POST verdicts combined with a noisy z0 cause differential regression to the mean:
   - G2 false-GO is 14–51% when true headroom is 0;
   - in E4, ΔCR is biased by −5 to −9 pp and ΔKR is biased in M's favour.
4. **Cheap fixes, if pre-registered now:**
   - symmetric re-judging and two PRE scorings;
   - a harm-based severity veto;
   - H2 gated on the ΔCR component;
   - R = 3;
   - PILOT+FINAL pooling with M*/S* fixed in advance;
   - K_aug = 2 committed now;
   - a seeded-error secondary family.

   Together these raise ΔCR power to **0.45 / 0.79 / 0.94** (10 / 15 / 20 pp) and P(POSITIVE) to ≈ 0.23–0.38 at 10 pp.
5. **Even then, POSITIVE needs true ΔCR ≥ ~12–15 pp and M at least as safe as review.** Tell the professor P(conclusive POSITIVE) ≈ 0.2–0.4. The conclusive outputs most likely to come out are RQ1, the evaluator audit and the seeded-error family.

---

## 2. Power tables (simulation)

### 2.0 Model and assumptions (INFERENCE unless marked)

- **Tasks:** 22 FINAL tasks.
  - Criteria per W0 ~ round(N(11.8, 3)) (533/45, VERIFIED count).
  - True FAIL per W0 ~ NegBin(mean 1.55, size 3). This gives P(0 FAIL) ≈ 0.29, matching 13/45 strict passes (VERIFIED), and ≈ 34 errors / ≈ 226 PASS criteria in FINAL.
  - Each criterion is LLM-judged with probability 0.65 (346/533, VERIFIED). Deterministic criteria carry no judge noise.
- **Correction model:** logit p = μ_X + u_task(0.8) + u_inst(0.4) + 1.2·(√ρ·s_j + √(1−ρ)·w_jX) + b_run(0.5).
  - CR_B1 = 0.25.
  - **ρ = 0.3:** the two arms tend to fix *different* errors, since reconstruction and review are different mechanisms. ρ = 1 is shown as a sensitivity.
  - Run effects make replicates correlated within a task, but not perfectly.
- **Corruption model:** KR_B1 = 3% and KR_M = 3% (equal) unless stated, with task (0.5) and run (1.0) clustering. 50% of true corruptions are "severe" and human-confirmed.
- **Judge noise:** f = probability that the *consensus* label is wrong at each scoring, independently at PRE and at POST, on LLM criteria only.
  - Base case is **symmetric re-judging**: every POST criterion is re-scored.
  - Fingerprint inheritance is modelled separately (§2.4).
- **Analysis:** exactly plan §8.1.
  - d_t averaged over R; ΔCR = Σd/Σe.
  - Exact one-sided sign-flip test (ties counted), α = 0.025.
  - UB/NI tests use the normal approximation to the sign-flip distribution.
- **POSITIVE** = LB(ΔCR) > 0 ∧ ΔCR̂ ≥ 5 pp ∧ UB(ΔKR) ≤ 2 pp ∧ severe_M ≤ severe_B1 ∧ not HARM.
- **Check against the plan:** the plan's illustration assumptions (ρ = 1, no run effect, f = 0) reproduce 0.19 / 0.39 / 0.63 against the plan's 0.19 / 0.39 / 0.67.

### 2.1 H1-ΔCR test power, P(LB > 0): baseline and each mitigation

| # | Design (f = 0.03 unless noted) | 5 pp | 10 pp | 15 pp | 20 pp | size (Δ=0) |
|---|---|---:|---:|---:|---:|---:|
| A01 | Plan illustration (ρ=1, no run effect, f=0), K1 R2 | 0.06 | 0.19 | 0.39 | 0.63 | 0.012 |
| A02 | K1 R1, f=0 | 0.03 | 0.08 | 0.15 | 0.28 | 0.008 |
| A03 | **K1 R2, f=0 (plan, no noise)** | 0.05 | 0.15 | 0.31 | 0.50 | 0.013 |
| A04 | **K1 R2, f=0.03 (realistic plan)** | 0.05 | **0.13** | 0.27 | **0.45** | 0.012 |
| A05 | K1 R2, f=0.06 | 0.05 | 0.11 | 0.24 | 0.38 | 0.013 |
| A06 | R = 3 | 0.06 | 0.20 | 0.40 | 0.59 | 0.015 |
| A07 | R = 4 | 0.08 | 0.23 | 0.44 | 0.68 | 0.019 |
| A08 | AUG K=2 (K_aug=1), R2 | 0.08 | 0.22 | 0.44 | 0.66 | 0.019 |
| A09 | AUG K=3 (K_aug=2), R2 | 0.11 | 0.29 | 0.58 | 0.81 | 0.019 |
| A10 | AUG K=5 (K_aug=4), R2 | 0.16 | 0.45 | 0.79 | 0.95 | 0.020 |
| A20 | AUG K=3 with cheap-model W0 having 2.5 errors each | 0.12 | 0.39 | 0.71 | 0.91 | 0.021 |
| A11 | Pool PILOT+FINAL (37), K1 R2, M*/S* fixed in advance | 0.08 | 0.25 | 0.51 | 0.73 | 0.012 |
| S01 | Seamless 15(R1)+22(R2), inverse-normal, Bonferroni over 2 candidate arms | 0.02 | 0.07 | 0.18 | 0.38 | 0.002 |
| S03 | Seamless, one arm fixed in advance, PILOT R2 | 0.05 | 0.19 | 0.42 | 0.67 | 0.012 |
| A12 | Double-PRE cohort (FAIL in two independent PRE scorings) | 0.04 | 0.12 | 0.28 | 0.46 | 0.012 |
| A15 | Class-restricted endpoint (deterministic criteria), effect concentrated there | 0.05 | 0.23 | 0.51 | 0.73 | 0.006 |
| A16 | Class-restricted endpoint, effect uniform (the gamble lost) | 0.01 | 0.03 | 0.05 | 0.11 | 0.005 |
| — | **Pkg T-A:** PILOT+FINAL (37), R3, double PRE, no AUG | 0.10 | **0.33** | 0.63 | **0.87** | 0.017 |
| — | **Pkg T-B:** T-A + K_aug=2 on FINAL | 0.15 | **0.45** | 0.79 | **0.94** | 0.016 |
| — | **Pkg T-C:** T-A + K_aug=4 on FINAL | 0.19 | **0.58** | 0.89 | **0.98** | 0.021 |
| INJ | Seeded injection, 22 tasks × 8 errors, R2, deterministic scoring (α 0.025 / 0.005) | 0.19 / 0.07 | 0.63 / 0.34 | 0.94 / 0.78 | 0.99 / 0.97 | 0.020 |
| INJ | Seeded injection, 6 errors per task (α 0.025 / 0.005) | 0.17 / 0.05 | 0.54 / 0.26 | 0.87 / 0.65 | 0.98 / 0.92 | — |

**Injection assumptions:** CR_B1 on seeded errors = 0.40, ρ = 0.5, same task and run effects. The injected effect size need not equal the natural one.

### 2.2 P(H1 label = POSITIVE): the claim that actually matters

| Design | 10 pp | 15 pp | 20 pp | NI@2pp | sev_ok |
|---|---:|---:|---:|---:|---:|
| A04 realistic plan (K1 R2, f=.03), ΔKR = 0 | **0.027** | 0.050 | **0.080** | 0.22 | 0.54 |
| A05 same, f = 0.06 | 0.018 | 0.036 | 0.055 | 0.18 | 0.55 |
| A22 same, M truly 1 pp safer | 0.064 | 0.120 | 0.203 | 0.46 | 0.78 |
| Pkg T-B, ΔKR = 0, plan's severity rule | 0.156 | 0.264 | 0.354 | 0.49 | 0.53 |
| Pkg T-B, ΔKR = 0, harm-based severity veto (RT2-04) | 0.228 | 0.385 | 0.496 | 0.49 | — |
| Pkg T-B, M 1 pp safer | 0.354 | 0.628 | 0.759 | 0.86 | 0.91 |
| Pkg T-C, ΔKR = 0 / M 1 pp safer | 0.235 / 0.518 | 0.36 / 0.78 | 0.41 / 0.88 | 0.62 / 0.94 | — |

Label distribution in the realistic plan (A04) at 10 pp:
- POSITIVE 0.03;
- NEGATIVE-NO-MEANINGFUL-GAIN 0.01;
- HARM 0.02;
- **INCONCLUSIVE 0.95.**

### 2.3 KR non-inferiority power, P(UB(ΔKR) ≤ NIM)

Table cells are NIM 2 pp / 3 pp.

| Design (PASS criteria) | f=0, ΔKR=0 | f=.03, ΔKR=0 | f=.06, ΔKR=0 | f=.03, ΔKR=−1pp |
|---|---|---|---|---|
| K1 R1 (≈225) | 0.19 / 0.35 | 0.14 / 0.25 | 0.12 / 0.22 | 0.26 / 0.44 |
| **K1 R2 (≈225, plan)** | 0.32 / 0.57 | **0.22** / 0.43 | 0.18 / 0.36 | 0.46 / 0.71 |
| K1 R3 | 0.43 / 0.73 | 0.30 / 0.58 | 0.27 / 0.51 | 0.63 / 0.86 |
| Pool 37 R2 (≈375) | 0.47 / 0.80 | 0.36 / 0.66 | 0.31 / 0.59 | 0.71 / 0.92 |
| K3 R2 (≈670) | 0.48 / 0.80 | 0.37 / 0.68 | 0.30 / 0.57 | 0.71 / 0.92 |
| K5 R3 (≈1,110) | 0.66 / 0.93 | 0.53 / 0.85 | 0.44 / 0.78 | 0.89 / 0.99 |

- **f = 0 is a proxy for KR scored on human-confirmed labels** (census of discordant items).
- **Denominator check:** the brief's "≈ 500 PASS criteria" does not match the plan. Plan line 556 gives ≈ 227 at K = 1. Reaching 500 needs K ≈ 2.2, or all 45 tasks.

### 2.4 Fingerprint inheritance bias (regression to the mean)

Setup:
- q_B1 = 0.6 and q_M = 0.2 are the fractions of *untouched* criteria whose judge request still changes.
- B1 edits more cells than M, which only patches a few blocks.
- FRESH rebuilds the whole workbook, so q_FRESH = 1.

| Setting | true ΔCR | mean ΔCR̂ | mean ΔKR̂ | P(LB>0) | NI@2pp |
|---|---:|---:|---:|---:|---:|
| Symmetric, f=.03 | 0 / 10 pp | 0.003 / 0.082 | −0.001 | 0.015 / 0.12 | 0.23 |
| **Inherited, f=.03** | 0 / 10 pp | **−0.053 / 0.039** | **−0.009** | 0.002 / 0.05 | 0.49 |
| Symmetric, f=.06 | 0 / 10 pp | −0.001 / 0.073 | −0.001 | 0.013 / 0.12 | 0.20 |
| **Inherited, f=.06** | 0 / 10 pp | **−0.087 / −0.015** | **−0.017** | 0.000 / 0.007 | 0.61 |

**G2 (FRESH vs B1, 23 tasks, R1, rule H_CR ≥ 0.10 ∧ LB80 > 0):**

| | true H_CR = 0 | 0.05 | 0.10 | 0.20 |
|---|---:|---:|---:|---:|
| Symmetric, f=.03 | 0.06 | 0.12 | 0.23 | 0.56 |
| q_B1 = 0.6, f=.03 | **0.14** | 0.26 | 0.41 | 0.70 |
| q_B1 = 0.3, f=.03 | **0.25** | 0.38 | 0.54 | 0.79 |
| q_B1 = 0.3, f=.06 | **0.51** | 0.63 | 0.75 | 0.91 |

**G3 (PILOT, 15 tasks, R1, f=.03):**

| Rule | true Δ = 0 | 10 pp | 20 pp |
|---|---:|---:|---:|
| ΔCR̂ ≥ 0.10 | 0.20 | 0.46 | 0.72 |
| ΔCR̂ ≥ 0.10 **and** corruption count M ≤ B1 | 0.12 | 0.26 | 0.41 |

### 2.5 Alternative analyses (K1 R2, f=.03)

| Method | Size: base / heteroscedastic null / strong run effect | Power at 10 / 20 pp |
|---|---|---|
| Exact sign-flip, conventional (plan) | 0.016 / 0.016 / 0.015 | 0.13 / 0.44 |
| Sign-flip, mid-p | 0.022 | 0.18 / 0.51 |
| Cluster-robust t (CR1, t_{G−1}) | 0.026 / 0.029 / 0.029 | 0.19 / 0.57 |
| Cluster percentile bootstrap | 0.034 / 0.039 / 0.036 | (liberal, not used) |
| Naive criterion-level (ignores clusters) | 0.023 / 0.034 / 0.041 | (invalid) |

---

## 3. Findings

`[ID] | severity | target | issue | evidence / calculation | fix | consequence if ignored`

**[RT2-01] | FATAL (conclusiveness) | plan §7.5, §7.6; report §7; file 08 power row**
- **Issue:** POSITIVE is the intersection of four conditions. All quoted power numbers, and G-POWER itself, cover only the ΔCR test.
- **Evidence:** §2.2. Realistic P(POSITIVE) is 0.027 / 0.080 at 10 / 20 pp, against 0.13 / 0.45 for ΔCR alone. Joint with gates at 20 pp: P(G2) 0.56 × P(G3) 0.41 × P(E4 POS) 0.08 ≈ **0.02** end to end.
- **Fix:** G-POWER must simulate the full label under PILOT nuisance parameters. Correct the brief (`09` §5) and report §7 to the full-label numbers.
- **Consequence if ignored:** the professor approves a design believing it has a 0.2–0.67 chance, when the actual chance is ≤ 0.08.

**[RT2-02] | FATAL (validity) | plan §6.1 (POST fingerprint gating), §7.2 G2**
- **Issue:** z0 comes from a noisy judge, so the cohort contains false FAILs. Only arms whose requests change get re-judged and so "regress": FRESH always does, B1 often, M rarely. The arms therefore receive different amounts of spurious correction.
- **Evidence:** §2.4.
  - G2 false-GO is 0.14–0.51 at zero true headroom (symmetric: 0.06).
  - E4 ΔCR is biased by −5 pp (f=.03) and −9 pp (f=.06) *against* M.
  - ΔKR is biased by −0.9 / −1.7 pp *for* M, which inflates the NI pass rate from 0.23 to 0.49.
- **Fix:**
  - (i) Symmetric re-judging: every criterion of every arm in every decisive contrast (E2, E3, E4), k = 1 plus sequential confirmation. Inheritance is allowed only for reporting.
  - (ii) Two independent PRE scorings; cohort = concordant PRE.
  - (iii) A B0-REJUDGE pseudo-arm reported as the spurious-transition rate.
  - (iv) E1 measures the request-change rate per arm.
- **Consequence if ignored:** G2 can say GO on noise. M then loses the regression credit FRESH received, and E3/E4 shrink. KR safety looks better than it is.

**[RT2-03] | MAJOR | §7.5 NIM_KR = 2 pp**
- **Issue:** NI at 2 pp is unprovable at this size unless M is genuinely safer than review.
- **Evidence:** §2.3. Power is 0.22 at plan settings, 0.37 at K3, 0.53 at K5 R3 (ΔKR = 0). It rises to 0.46–0.89 only if M is 1 pp safer.
- **Fix:**
  - keep NIM = 2 pp (do not move it after data);
  - score KR on human-confirmed census labels, which removes judge noise from the numerator;
  - pre-register **KR superiority** as a named secondary, since preservation and escalation are designed to make M safer and that may be the most reachable claim;
  - if the owner wants 3 pp, set it now with a substantive rationale, never after E2/E3.
- **Consequence if ignored:** most true gains end as INCONCLUSIVE-GAIN-SAFETY-UNRESOLVED.

**[RT2-04] | MAJOR | §7.5 severity condition; §7.4 G3 safety rule**
- **Issue:** both rules compare raw counts with zero tolerance.
- **Evidence:**
  - E4 severity: P(severe_M ≤ severe_B1) = 0.53–0.58 when true rates are equal (≈ 0.78 if M is 1 pp safer).
  - G3 corruption count: it halves P(GO), 0.46 → 0.26 at 10 pp.
- **Fix:** make severity a *harm* veto. NEGATIVE-HARM-SEVERE only when LB(Δsevere) > 0 on human-confirmed labels. Report the counts descriptively. For G3, use "no shown harm" rather than "count ≤".
- **Consequence if ignored:** about 45% of otherwise-positive results are downgraded on a coin flip.

**[RT2-05] | MAJOR | §7.2 G2, §7.4 G3 investment gates**
- **Issue:** both gates are underpowered binding filters, and they throw away true effects.
- **Evidence:**
  - G2 passes only 0.23 at true H_CR = 10 pp and 0.56 at 20 pp.
  - G3 passes only 0.26–0.46 at 10 pp, while passing 0.12–0.20 at 0.
- **Fix:**
  - pre-register G2 as point ≥ MME (5 pp) ∧ LB80 > 0 under symmetric judging;
  - make G3 a **non-binding futility rule** (stop if pooled-PILOT ΔCR̂ ≤ 0 or harm is shown).
- **Consequence if ignored:** expected P(reaching E4 with a true 10 pp effect) ≈ 0.06.

**[RT2-06] | MAJOR | §7.5 fixed sequence H1 → H2**
- **Issue:** H2 is tested only if H1 is fully POSITIVE (≤ 0.08). H2's own gap to S* (B2-LV, same evidence gate) is plausibly ≤ 5–10 pp, which gives power ≤ 0.18–0.45 even in the strongest package.
- **Evidence:** P(H2 POSITIVE) ≲ 0.01 under the plan; ≈ 0.05–0.15 under Package T-B.
- **Fix:** gate H2 on rejection of the **ΔCR component** of H1. This is still a valid fixed sequence because FWER is preserved. Present H2 as estimation-first, and tell the committee its realistic probability.
- **Consequence if ignored:** the novelty defence (H2, plan §1.4) is almost certain to be missing.

**[RT2-07] | MAJOR | §7.4 M*/S* chosen on PILOT; pooling option (c)**
- **Issue:** pooling is valid only if nothing is chosen or changed after PILOT. Selecting M* on PILOT forces either FINAL-only analysis or a combination test.
- **Evidence:** a seamless inverse-normal test with Bonferroni over 2 candidate arms (0.07 at 10 pp) is *worse* than FINAL-only (0.13). With M*/S* fixed in advance:
  - simple pooling gives 0.25;
  - with R3 and double PRE, 0.33.
- **Fix:**
  - **pre-commit now:** M* = M if route R-M is GO, otherwise M_R; S* = B2-LV;
  - the PILOT triplet runs after the v2-C freeze, at R = 3;
  - no GREY reruns and no PILOT-based changes;
  - FINAL-only analysis as a sensitivity;
  - disclose that PILOT tasks also fed G2. That conditioning plausibly causes small conditional α inflation, unquantified (INFERENCE).
- **Consequence if ignored:** you give up the cheapest power gain (+0.12–0.20 at 10 pp, for ≈ $10).

**[RT2-08] | MAJOR | contamination / self-preference (coordinator facts: FAB rubrics public under MIT; grader gpt-5.6-luna is the same family as backbone gpt-6-luna)**
- **Issue:** if gpt-6-luna saw FAB rubrics or gold workpapers in training, FRESH (built from scratch) benefits most. Also, a same-family judge may prefer FRESH/M workbooks, which are entirely luna-authored, over B1, which edits a W0 by another model. Both biases point toward M.
- **Evidence:** no cutoff or release dates verified (UNVERIFIED).
- **Fix:**
  - DEV-only contamination probes, scored evaluator-side: (a) FRESH-NO-D, i.e. template only with no evidence, checking numeric hit rate against gold beyond chance; (b) a rubric-recitation probe;
  - make the X5 Sonnet judge binding on all discordant items in the H1 contrast;
  - give build sessions no internet access, because the public rubric is one download away;
  - log every fetch.
- **Consequence if ignored:** a committee member asks "did the model just remember the answers?" and the result has no defence.

**[RT2-09] | MAJOR | Goodhart / leakage via DEV tuning and human graders**
- **Issue:** DEV manufacturing_v1_01 very likely shares task templates with FINAL manufacturing_v1_02, which is 8 of the 22 tasks (INFERENCE from the 8-task-per-binder structure).
  - M and the rivals get 3 tuning rounds; B1-NEW gets none, which is asymmetric for H1.
  - The two students grade rubric items (G1(c), G2, calibration) and also supervise the build.
- **Fix:**
  - tuning feedback must be rubric-free (crashes, alignment audit, gate precision, aggregate scores only);
  - role separation: whoever reads rubric items does not author prompt edits;
  - pre-register a manufacturing-vs-staffing FINAL split as a template-overlap sensitivity.
- **Consequence if ignored:** H1 becomes "tuned method vs untuned baseline on partly seen templates".

**[RT2-10] | MAJOR | cost fairness, H1 and S* budget**
- **Issue:** cost per run (E0) is B1 $0.027, M ≈ FRESH $0.038 + adjudication ≈ $0.05 (≈ 1.8×), and M_R ≈ 3×. H1 is not cost-matched.
  - The 1.2× tolerance for S* uses a DEV median of n = 8.
  - In E0 the run cost varied 5× ($0.009 vs $0.044), so the median's error (~25–40%) is larger than the 20% tolerance.
- **Fix:**
  - hard per-run caps on tokens and calls;
  - match on uncached-equivalent tokens, with $ secondary;
  - report a cost-matched H1 sensitivity against B5-r2/r3;
  - report the per-task cost-ratio distribution.
- **Consequence if ignored:** the predictable "it just used more compute" attack lands on H1.

**[RT2-11] | MAJOR | §6.3 Δ_hc decision rule**
- **Issue:** the human-corrected estimate has a decision rule but no inference procedure: no CI and no p-value. A census versus sampling switch changes the estimand.
- **Fix:** define Δ_hc inference as the same sign-flip test on human-corrected d_t. Require a census of all discordant CR and KR items for H1/H2, roughly 100–160 items in Package T-B.
- **Consequence if ignored:** the decisive number is a bare point estimate.

**[RT2-12] | MAJOR | discreteness of the sign-flip test**
- **Issue:** the conventional exact test with ties is conservative.
- **Evidence:**
  - actual size is 0.012–0.016 at K = 1, against nominal 0.025;
  - P(≤ 5 non-zero d_t, where rejection becomes impossible) is 0.14 at R1 and 0.44–0.64 for a restricted criterion class;
  - mid-p restores size to ≈ 0.022 and adds +0.05 power;
  - cluster-t gains +0.06 but reaches 0.029 under a heteroscedastic null;
  - the cluster bootstrap is liberal (0.031–0.039), consistent with Cameron & Miller.
- **Fix:** keep the exact test as primary. Reduce ties with R = 3 and K > 1; size reaches 0.025 at K3 R3. Report mid-p and cluster-t as sensitivities.
- **Consequence if ignored:** about 30–40% of nominal α is silently lost.

**[RT2-13] | MINOR | attenuation**
- **Issue:** symmetric noise shrinks the estimate, which makes the "point ≥ MME" condition harder to meet.
- **Evidence:** ΔCR̂ = 0.86·Δ at f = 0.03 and 0.71·Δ at f = 0.06. A double-PRE cohort restores 0.94 / 0.90·Δ (power neutral).
- **Fix:** adopt double PRE (RT2-02).
- **Consequence if ignored:** biased effect sizes in the thesis.

**[RT2-14] | MINOR | G-POWER rule (§7.6)**
- **Issue:** δ* = 10 pp is unreachable at 0.80 even with K = 5 (0.45), so the rule always falls back to owner discretion after PILOT. That is a forking path.
- **Fix:** pre-commit K_aug now. Allow only blinded adjustment (sealed total concordant-FAIL count) and budget-based adjustment. The REPLAY/CHEAP route rule is fixed by PB01 fidelity.
- **Consequence if ignored:** an AUG decision that depends on the data.

**[RT2-15] | MINOR | AUG validity**
- **Issue:** with K = 3 the pooled primary is ~2/3 augmented W0. Cheap-model W0 are more error-laden (A20: power rises to 0.39) but form a different population.
- **Fix:** pre-register an official-only consistency check (same sign, CI reported). Strip any grader output from replayed trajectories.
- **Consequence if ignored:** the reply "your effect lives on synthetic W0".

**[RT2-16] | MINOR | secondary Holm family**
- **Issue:** the family runs at one-sided α 0.05 against 0.025 for the primary, and is not gated.
- **Fix:** use 0.025, or declare it a separate family explicitly.
- **Consequence if ignored:** an inconsistent error-rate story.

**[RT2-17] | MINOR | escalation flags**
- **Issue:** if UNRESOLVED flags are written into W1, the judge may credit "exception noted" criteria.
- **Fix:** keep flags only in F. W1 must be byte-identical to W0 outside repaired blocks, checked by script.
- **Consequence if ignored:** judge Goodhart.

**[RT2-18] | MINOR | 3 binders in FINAL**
- **Issue:** inference is conditional on the registered tasks, and binder-level heterogeneity is untestable.
- **Fix:** keep leave-one-binder-out descriptive; no population claim.
- **Consequence if ignored:** over-generalisation.

**[RT2-19] | MINOR | class-restricted endpoint (option d)**
- **Issue:** restricting the endpoint pays off only if the effect concentrates in that class.
- **Evidence:** 0.23 vs 0.13 at 10 pp if the effect concentrates in deterministic criteria; 0.03 if it is uniform.
- **Fix:** secondary only, with the class defined from rubric metadata on the evaluator side, now.
- **Consequence if ignored:** if used as primary, a gamble that loses when the effect is uniform.

---

## 4. Evaluation of mitigations (a–g)

Baseline ΔCR power at 10 / 15 / 20 pp is 0.13 / 0.27 / 0.45. $ figures use measured a ≈ $0.035–0.05 per run and j ≈ $0.05–0.15 per re-judged workbook (`08`/`12`).

**(a) AUG**
- **Power, 10/15/20 pp:** K_aug=2: 0.29 / 0.58 / 0.81. K_aug=4: 0.45 / 0.79 / 0.95.
- **Cost / time:** CHEAP K2: $23–53 total (`08`). K4: ≈ $45–100. REPLAY: $0 API, plus a fidelity phase and Docker hours.
- **Validity risk:** population shift (RT2-15).
- **Firewall risk:** low (strip grader fields).
- **Decide after E2/E3?** Only on **blinded** quantities. An effect-based choice is not allowed (Chen–DeMets–Lan promising-zone logic applies only to pre-specified rules).

**(b) Seeded injection (S-INJ)**
- **Power, 10/15/20 pp:** 8 errors/task: 0.63 / 0.94 / 0.99 at α .025; 0.34 / 0.78 / 0.97 at α .005.
- **Cost / time:** $5–15. FRESH is reused, because FRESH never sees W0, so only Δ + adjudication is re-run. Deterministic scoring costs $0 judge. 6–10 hours to build the generator plus a 30-item validity audit.
- **Validity risk:** synthetic errors. Must be a **secondary family**, never primary.
- **Firewall risk:** the generator stays hidden from build sessions. Sites are chosen evaluator-side from the rubric→cell map (PASS criteria, concordant PRE). Never select sites with the method's own VALUE checker: that biases toward M.
- **Decide after E2/E3?** Pre-register now. Adding it after E3 is HARKing-adjacent.

**(c) PILOT+FINAL pooling**
- **Power, 10/15/20 pp:** 0.25 / 0.51 / 0.73 (K1 R2). 0.33 / 0.63 / 0.87 (R3, double PRE).
- **Cost / time:** ≈ $8–15 (PILOT triplet at R3).
- **Validity risk:** needs M*/S* fixed in advance and no PILOT changes. Residual G2 reuse.
- **Firewall risk:** none new.
- **Decide after E2/E3?** **Now only.** Choosing to pool after seeing PILOT invalidates it.

**(d) Class restriction**
- **Power, 10/15/20 pp:** 0.23 / 0.51 / 0.73 if the effect is concentrated; 0.03 / 0.05 / 0.11 if uniform.
- **Cost / time:** $0.
- **Validity risk:** narrow claim; high discreteness.
- **Firewall risk:** class label is evaluator-only.
- **Decide after E2/E3?** Secondary, registered now.

**(e) R = 3 / 4**
- **Power, 10/15/20 pp:** R3: 0.20 / 0.40 / 0.59. R4: 0.23 / 0.44 / 0.68.
- **Cost / time:** ≈ $3–8 per extra replicate of the triplet.
- **Validity risk:** none. Common random numbers are unavailable (no seed control); pairing is already in place.
- **Firewall risk:** none.
- **Decide after E2/E3?** Now.

**(f) Alternative analysis**
- **Power, 10/15/20 pp:** cluster-t +0.06; mid-p +0.05; GLMM not simulated (expected ≈ cluster-t; Wald/Laplace liberal with 22 clusters); Bayesian ROPE adds no information.
- **Cost / time:** $0.
- **Validity risk:** size inflation (§2.5).
- **Firewall risk:** none.
- **Decide after E2/E3?** Sensitivity only, registered now.

**(g) Reframing**
- **Power:** "ΔCR estimation-first + H1-CR confirmatory" raises P(conclusive claim) from 0.03 to 0.13 at baseline, and to 0.45 / 0.79 / 0.94 under T-B.
- **Cost / time:** $0.
- **Validity risk:** honest, provided safety stays a stated co-condition.
- **Firewall risk:** none.
- **Decide after E2/E3?** Now.

---

## 5. Optimal power package

### 5.1 Pre-register NOW (v2-A/B, before E1). None of this depends on data.

1. **Judging:**
   - symmetric full re-judging in decisive contrasts;
   - two PRE scorings (FINAL included, through the sealed evaluator), concordant cohort;
   - a B0-REJUDGE pseudo-arm;
   - per-arm request-change rate measured in E1/E2 (RT2-02, RT2-13).
2. **Human layer:**
   - census of all discordant CR and KR items for H1/H2;
   - Δ_hc inferred with the same sign-flip test;
   - KR primary on human-confirmed labels;
   - X5 Sonnet binding on the discordant items (RT2-08, RT2-11).
3. **Label rules** (MME 5 pp and NIM 2 pp unchanged):
   - harm-based severity veto;
   - H2 gated on H1-ΔCR rejection;
   - KR superiority as a named secondary;
   - G3 safety becomes "no shown harm" (RT2-03 to RT2-06).
4. **Confirmatory set = PILOT + FINAL (37 tasks):**
   - M* = M if R-M is GO, otherwise M_R; S* = B2-LV;
   - PILOT triplet at R = 3 after the v2-C freeze;
   - G3 non-binding futility; no GREY;
   - FINAL-only analysis as a sensitivity (RT2-07).
5. **Replicates:** R = 3 for M*, B1-NEW and S*.
6. **AUG:** K_aug = 2 on FINAL, pre-committed. Route: REPLAY if PB01 fidelity passes on DEV/PILOT, otherwise CHEAP. Blinded upgrade to K_aug = 4 if the sealed FINAL concordant-FAIL count is below 30 and the budget allows.
7. **S-INJ family:**
   - taxonomy: transposition, ×10 scale, sign flip, off-by-one reference, dropped SUM item, hard-coded override;
   - 8 errors per FINAL task, R = 2, deterministic scoring;
   - graphical α (Bretz 2009): **natural H1 0.02, S-INJ 0.005, full recycling.**
8. **Contamination and firewall:** FRESH-NO-D and recitation probes on DEV; no internet for build sessions; role separation; manufacturing-vs-staffing sensitivity (RT2-08, RT2-09).
9. **Statistics:**
   - exact sign-flip as primary; mid-p and cluster-t as sensitivities;
   - G-POWER computes P(full label);
   - secondary family at α 0.025.

### 5.2 Decision tree

```
E1 ─ G1 FAIL ───────────────────────────────▶ BLOCKED_EVALUATOR (as plan)
   ├ consensus re-score flip on LLM criteria > 6% ▶ k=3 for every decisive POST; census mandatory, else INCONCLUSIVE
   └ contamination probe positive ─────────▶ flag; Sonnet binding; report as a primary limitation
E2 (symmetric judging, concordant cohort)
   ├ both routes fail (G2 at MME + LB80) ──▶ NO-GO for EIR; thesis = RQ1 + evaluator audit (+ B1-only S-INJ descriptive)
   ├ only R-MR GO ─────────────────────────▶ M* = M_R (pre-committed)
   └ R-M GO (± R-MR) ─────────────────────▶ M* = M; M_R descriptive
DEV build → v2-C freeze (M*, S* = B2-LV, package fixed)
E3 = PILOT under the frozen protocol (triplet at R3; other arms R1)
   ├ harm shown (LB ΔKR > 0) or ΔCR̂ ≤ 0 ▶ futility stop; report PILOT estimates (no confirmatory claim)
   └ otherwise ─────────────────────────────▶ continue, NO changes; PILOT data enter the pooled primary
G-POWER (blinded): full-label simulation from PILOT nuisance parameters
   └ K_aug = 2, or 4 if sealed FINAL concordant-FAIL count < 30 and budget allows
E4: pooled 37-task primary (H1 → H2 on ΔCR; KR NI; harm veto) ‖ S-INJ family (α-recycling)
```

### 5.3 Expected power and budget (INFERENCE)

Base is the Standard package, $67–165 (`08` ★).

**Tier T-A, no-regret** (items 1–5, 7–9; no AUG): **+$30–75.**
- Symmetric re-judge + double PRE: $15–40.
- R3 on PILOT + FINAL: $10–25.
- S-INJ: $5–15.
- Probes: $1–2.
- Human time: +3–8 h per grader.
- ΔCR power 0.33 / 0.63 / 0.87. P(POSITIVE, harm veto) ≈ 0.15 / 0.30 / 0.41 when ΔKR = 0, and 0.29 / 0.56 / 0.73 if M is 1 pp safer.

**Tier T-B, recommended** (T-A + K_aug = 2): **a further +$23–53.**
- ΔCR power 0.45 / 0.79 / 0.94.
- P(POSITIVE, harm veto) ≈ 0.23 / 0.39 / 0.50 when ΔKR = 0, and 0.38 / 0.68 / 0.83 if M is 1 pp safer.
- **Total ≈ $120–295.** This exceeds the $175 cap if E1 measures j at the high end.
- If so, cut in this order: K_aug 2→0, then B5, then R3→2 for S*. Never cut symmetric judging or the census.

**Tier T-C** (K_aug = 4): **a further +$22–50.** ΔCR power 0.58 / 0.89 / 0.98. Only if T3 money exists.

---

## 6. Kill scenarios

Probabilities are subjective. Each scenario is given as probability, then early-warning signal.

| # | Scenario | P | Early warning |
|---|---|---:|---|
| K1 | True ΔCR < 10 pp, so INCONCLUSIVE whatever the package | 0.45 | Symmetric E2 gives H_CR < 0.15; human-confirmed FSRM < 8 items |
| K2 | Fingerprint/RTM bias left in place → G2 false GO or a deflated E4 | 0.30 if unfixed, 0.05 if fixed | "Corrections" with no W0/FRESH discrepancy; high request-change rate for B1 vs M |
| K3 | Gain shown but UB(ΔKR) > 2 pp → GAIN-SAFETY-UNRESOLVED | 0.35, given a CR gain | PILOT KR_M ≥ KR_B1; DEV REPAIR precision < 0.90 |
| K4 | Judge noise high (δ_noise > 6%) → attenuation and NI failure | 0.25 | E1 flip rate; G1(c) agreement < 0.85 |
| K5 | Common-mode errors dominate (F0 > 60%), so M has nothing to act on | 0.30 | E2 FFP ≈ CR_B1; W0 and FRESH agree on failing cells |
| K6 | Contamination or same-family self-preference discredits FRESH | 0.15–0.25 | FRESH-NO-D above chance; Sonnet flips the sign on discordant items |
| K7 | Rubric knowledge enters M (DEV templates, public rubric, graders) | 0.10 | Rubric-like phrasing in prompt diffs; effect confined to manufacturing |
| K8 | H2 not shown (S* ≈ M*) | 0.85 | PILOT B2-LV CR within 5 pp of M |
| K9 | Cost-fairness attack on H1 succeeds | 0.40 | M/B1 token ratio > 1.5; B5-r2 ≈ M |
| K10 | Alignment ambiguity → UNRESOLVED > 50% of blocks → CR_M tiny | 0.20 | DEV ALIGN_AMBIGUOUS rate; alignment audit < 95% |
| K11 | Budget cap or infrastructure stops E4 mid-cohort | 0.10 | Judge j > $0.10 in E1; Docker failures in DEV |

**Bottom line (INFERENCE):**
- P(H1 POSITIVE) is ≈ 0.02–0.05 under the plan as written.
- Under Tier T-B it is ≈ 0.15–0.35, depending on the true effect and safety.
- P(at least one conclusive confirmatory statement, natural or S-INJ) under T-B is ≈ 0.5–0.7.

---

### References

- Cameron & Miller (2015), JHR, few-cluster inference. VERIFIED (V-pdf in plan): https://cameron.econ.ucdavis.edu/research/Cameron_Miller_JHR_2015.pdf
- Canay, Romano & Shaikh (2017), *Econometrica* 85(3): randomization tests valid under approximate symmetry with a fixed small number of clusters. VERIFIED (bibliographic): https://www.econometricsociety.org/publications/econometrica/2017/05/01/randomization-tests-under-approximate-symmetry-assumption
- Bretz, Maurer, Brannath & Posch (2009), *Stat Med* 28: 586–604, graphical sequentially rejective procedures with α recycling. SECONDARY: https://arxiv.org/pdf/1211.3313 and https://pmc.ncbi.nlm.nih.gov/articles/PMC3427907
- Chen, DeMets & Lan (2004), *Stat Med* 23: 1023–1038, sample-size increase under a pre-specified promising-zone rule. SECONDARY: https://blog.statsols.com/what-is-unblinded-sample-size-re-estimation-in-clinical-trials
- Bauer & Köhne (1994), adaptive combination tests; Friede & Kieser, blinded sample-size re-estimation. UNVERIFIED (from memory).
