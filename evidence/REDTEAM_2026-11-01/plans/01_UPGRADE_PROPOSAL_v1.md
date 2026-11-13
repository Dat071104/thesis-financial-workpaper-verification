# D4 thesis proposal v1 (after red-team round 1)

**Date:** 2026-11-01. **Author:** Claude (plan owner). **Status:** DRAFT for round 2. Nothing is decided; the owner decides.
**Inputs:** draft v0 (`D4_UPGRADE_DRAFT_v0.md`), eight panel reports (`panel_01` … `panel_08` in this folder). Labels: VERIFIED / REPORTED / INFERENCE as in v0.

---

## 0. Round 1 in one table

| # | Lens | Current plan | Best upgrade they saw | Their single biggest point |
|---|---|---|---|---|
| 01 | Thesis committee chair | 6.0 | 7.5 | "What did YOU do?" is the most dangerous attack: AI sessions plan, rule, build and execute while students relay |
| 02 | ACL/NeurIPS area chair | 4.0 | 7.0 | CR/KR is already published (Reitich 2604.18245); need 2 model families, a 2nd eval set, cross-family reviewer + checker-only baselines, external experts |
| 03 | Supervising professor | 5.5 | 7.5 | Agentic-RAG (ASK) is decorative and regulations are absent: the two biggest topic-#4 gaps |
| 04 | Tech journalist | 4.0 | 7.0 | The only headline is "AI reviewers break correct audit work"; frame as "do no harm" |
| 05 | ML post-training engineer | 4.5 | 6.5–7 | Sonnet 5.5 as teacher is barred without Anthropic authorization (AUP, VERIFIED); cost story is dead (an adjudication costs ~$0.01) |
| 06 | Vietnamese auditor / data | 5.0 | 7.0 | Students-as-ground-truth is the weakest audit point; a CPA panel adds ~1 point; VN data only as locale factor or real anchor corpus |
| 07 | Admissions | 5.5 | 7.5 | A small result the students can derive and rerun beats a big one they cannot; advisor letter > paper |
| 08 | Methodologist | 5.0 | 6.5 | Certified repair at α = 0.05 on FAB is infeasible (needs ≥ 45 repaired blocks with 0 harms; task-level 22 clusters); register new analyses BEFORE the T0 package is opened |

**Consensus:** "API model + public benchmark" is normal and not the problem. The real problems: one model family (and same-family judge), n = 22 FINAL tasks from 3 binders, synthetic data, the graders are the authors, the method is an assembly of known parts, ASK/RAG unevaluated, nothing on regulations, and visible human authorship is thin. The fix is to make **measurement + mechanism + an owned resource** the spine and EIR one tested hypothesis.

**New close work found in round 1 (VERIFIED abstracts unless noted):** Reitich 2604.18245 (correction/corruption rates, GSM8K/MBPP); Tanveer 2609.04270 (cross-family reviewer +12 pts, zero damage; self-review falsely rejects 35%; "revision inertia"); Arslan 2609.07680 (audit layers relay conclusions; hiding the conclusion +41.2 pts); Li, HCOMP 2026 "From Answers to Audit Opinions" (audit certificates, blind re-audits, expert adjudication; no repair policy); Verification Mirage 2605.10850; DELEGATE-52 2604.15597 (REPORTED; document corruption across 52 domains incl. ledgers); Era by Eon 2609.09853 (generated estate with exact ground truth).

**Corrections to v0:** Circular 200/2014 was replaced by **Circular 99/2025/TT-BTC** for fiscal years from 2026-01-01 (REPORTED, KPMG); FAB is arXiv 2609.32835, submitted 2026-09-26 (VERIFIED).

---

## 1. The owner's points (answered first)

### P1. T0 before the midterm (~11/19)
- **Observed pace (VERIFIED):** S4 in progress, S5 slots 0/69, $1.30 spent, 15 resumes, idle gaps after STOP questions of 4–7 h. Latency comes from STOP/resume cycles and human waves, not compute.
- **Probability (INFERENCE, panel 08):** G1 + judge-only E2 + replay tables by 11/16 ≈ 70%; a human-validated G2 decision by 11/16 ≈ 40%.
- **Update 2026-11-01 01:40:** T0 stopped again on Q007 (PRE-2 launcher scope; no vote sent). Ruling `docs/rulings/T0_R18_Q007_PRE2_LAUNCHER_AND_LANES_2026-11-01.md` is now ISSUED: Q007 option 2, S5 and S7 start now, lane-scoped STOPs. Its content follows the bullets below.
- **Immediate ruling T0-R18 (no change to `23` or `25`):**
  - lane independence: an open question in one lane (R-EVAL, R0 agents, R-AUDIT replay) does not halt the others; campaign-wide STOP stays only for key, ledger or firewall issues;
  - launch S5 (69 slots) and S7 replays now (the prompt already allows S5 in parallel with S4);
  - release CALIB as soon as the cohort exists;
  - pre-answered STOP classes (agent timeout, INFRA_FAIL, replay mismatch, unreadable xlsx, Docker down);
  - machine hygiene: no sleep or Windows Update, Docker memory cap, ≤ 1 replay container beside 2 agent containers.
  - The exact wording must be checked against `25` §3 and T0-R11 before issue.
- **Human time to pre-book (INFERENCE):** CALIB 1 h; G1C 2–3 h; G2 3–5 h each; reconcile 2 × 2 h.
- **Midterm content in tiers:** A (no humans): G1(a)/(b), noise floor, judge-only CR/KR stamped "non-gate preview", replay fidelity, ledger. B: + CALIB and G1(c). C: + G2 gate. Never state GO/NO-GO from judge-only numbers.

### P2. Rented GPU (only for the optional L5 track)
- **Prices (VERIFIED):** RunPod H100 SXM $2.69–3.99/h, A100 SXM $1.39–1.79/h, L40S $0.79–1.09/h; Lambda H100 $3.99–4.29/h.
- **Tiers (GPU-hours are INFERENCE):**

  | Tier | Contents | GPU-hours | Cost |
  |---|---|---|---|
  | 0 | No training: adjudicator-scaling study (4B, 9B, 30B-class, luna, Sonnet as adjudicators) | 0 | < $15 |
  | 1 | Smoke: 4B LoRA SFT | ~10 | $15–40 |
  | 2 | 9B SFT + GRPO | 60–90 | $200–400 |
  | 3 | Repeat or ablation | 40–60 | +$150–250 |

- **Gate:** Tier 2 only after Tier 0 and the L4 gold audit pass.

### P3. Teacher–student fine-tuning
- **Sonnet 5.5 as teacher is not allowed** without prior authorization from Anthropic (Usage Policy: "use outputs to train an AI model (e.g., model distillation) without prior authorization"; VERIFIED). OpenAI terms are similar (REPORTED). OpenRouter does not change this (VERIFIED).
- Sonnet stays allowed as a **judge or evaluator**.
- **Safe teachers:** DeepSeek V4 Flash (MIT), GLM-5 (MIT), Qwen3.5 (Apache 2.0) (VERIFIED model cards). Two more routes: no teacher at all (self rejection sampling against L4 exact gold), or a written research request to Anthropic.
- **Student:** Qwen3.5-9B, plus 4B for smoke tests.
- **Reward:** correct choice × deterministic checker pass − λ × (repair of a gold-correct cell). Add an abstain option and anti-tautology rules.
- **What makes it worth it:** "a small local adjudicator closes most of the gap with lower corruption on held-out binders". Not a cost saving.

### P4. Scope change
Accepted. All additions go into v2-C (unfrozen) or separate preregistered studies. PREREG `23` and prompt `25` stay untouched.

### P5. No human coding: authorship and integrity package (new, top priority)
1. **Contribution ledger:** artifact → who decided (human or AI) → evidence (owner decisions OD-*, signed receipts, label CSVs).
2. **AI-use declaration** in the thesis. Circular 49/2026/TT-BGDĐT on AI use in education is in force from 2026-08-15 (REPORTED; verify the primary text and the university rule).
3. **Each student owns one analysis end to end:** writes, or at least rewrites line by line, one metric script (CR/KR, κ, cluster-bootstrap CI, sign-flip) and can rerun it live.
4. **Each student re-derives by hand:** the 12 key design choices, the power calculation, the CP bounds.
5. **Two closed-laptop mock defences** before the midterm and the final.
6. **Reframe the human role** as problem formulation, design, specification, preregistration, independent testing, grading, adjudication and interpretation.

---

## 2. Reframed thesis

**Working title:** *Do No Harm: When AI Review Repairs or Corrupts Agent-Produced Audit Workpapers, and How Evidence Independence Decides.*

**One-sentence contribution (target):** On agent-produced audit workpapers, whether a reviewer repairs or corrupts work is governed more by the independence of its evidence than by the reviewer model. We measure this across 11 reviewers and two model families with a human- and auditor-validated grader. We then give a preservation-first repair procedure with a risk–coverage guarantee, validated at scale on a new auto-graded environment.

**Fallback sentence (G2 = NO-GO):** Reviewers recover only the errors that are not common-mode with the generator; we give the first human-audited estimate of the common-mode share on real agent artifacts.

### Research questions

**RQ1. Measurement (centrepiece; robust to every gate outcome).**
- Fix/break (CR/KR) of luna B1-NEW plus 10 published reviewers (E1b replay).
- Common-mode share between the preparer and the re-doer (E1b(b)).
- Grader validity: G1 against two student graders **plus an external panel of 2–3 Vietnamese CPAs or accounting lecturers** on a blind subset, with κ.
- Diagnostics: "edit applied vs ignored" (revision inertia, after Tanveer); a replay anchor (replay luna's own 23 B1-NEW trajectories whose true workbooks exist, to measure fidelity bias); a human audit of 30–40 both-miss items per binder (Rogan–Gladen correction); IPW and tipping-point analysis for replay selection.
- **Reported quantity:** an identified upper bound on the blind-spot atom (Var(p) / E[(1−p)²]), not a point estimate.

**RQ2. Mechanism: evidence independence vs model diversity.**
- Hold the artifacts fixed (luna W0 and FRESH) and swap only the adjudicator or reviewer: same family vs another family (one open-weight model, e.g. DeepSeek V4 Flash or GLM-5).
- Report accuracy-normalised error overlap (κ / CAPA-style).
- **Registered as SECONDARY.** Power is low (paired MDE80 ≈ 0.24, panel 08), so it is reported with CIs only. Its strongest test is on L4 (RQ4), where n is large.

**RQ3. Method: EIR with risk-controlled repair (hypothesis, not assumption).**
- **New baselines** (in v2-C): cross-family reviewer; k-vote at matched compute; checker-only (AuditFlow-style, deterministic B3 extended); self-review. H1 (vs official review) is demoted; H2 (vs the strongest same-budget rival) is the method claim.
- **Risk-controlled repair (L2 recast):**
  - score fixed on DEV from build-side signals;
  - calibrated on PILOT;
  - unit = task cluster, cap of 2 repairs per task;
  - risk = harmful fraction among repaired blocks, from a census of all repaired PILOT blocks by two blind graders;
  - fixed-sequence Learn-then-Test with Clopper–Pearson.
- **On FAB this is a demonstration with an honest risk–coverage curve.** Certification at α ≤ 0.10 is infeasible on PILOT alone (needs ≥ 22–45 repaired blocks with 0 harms). **The guarantee is validated at scale on RQ4.**
- Inference is **binder-clustered** everywhere.

**RQ4. Resource: FAB-Gen-Verify, an auto-graded verification environment (the owned artifact).**
- **Build:**
  - new seeds only, never FINAL binders;
  - 3–4 numeric procedure templates;
  - exact gold derived from the generator's hidden `sampled_world.json`;
  - a 50-cell human audit of the derived gold.
- **Errors come from real agents** (run the FRESH and W0 producers on the new binders, ≈ $0.04 per run, so 300 runs ≈ $12), not planted errors: B3 repaired 460/460 planted errors, so planted errors saturate.
- **Construct validity:** auto-gold scores must rank reviewers the same way the FAB rubric does on overlapping procedures.
- **Locale factor (Vietnamese angle, see §4):** render the same hidden world in English and in Vietnamese formats and terms.
- **Use:** large-n tests of RQ2 and of the RQ3 guarantee; a release with Croissant/RAI metadata.
- **Never pooled with FAB results.** Separate prereg (Study 2).

**RQ5 (small, topic-#4 fit). ASK-eval: Agentic-RAG with citation checking over evidence and regulations.**
- 30–50 questions over visible binder sources plus regulation text (Circular 99/2025, VSA 230/500).
- Plain RAG vs RAG + critique-and-revise vs RAG + the deterministic evidence checker as a gate.
- Metrics: citation existence, numeric faithfulness, unsupported-claim rate.
- Cost ≤ $10. No rubric or gold from FAB.

---

## 3. Validity and registration package (urgent; before the T0 package is opened)

1. **`PREREG-L` addendum,** written, hashed, committed and timestamped by email to the professor **before** the T0 package is opened (~11/14). It fixes estimands, estimators, seeds, exclusions and tables for RQ1 (L1) and the RQ3 risk-control protocol, using only CSVs that `23` §9 already emits.
2. **v2-C tiers:** C (confirmatory: H2, fixed sequence), S (secondary: CIs only), X (exploratory, labelled, with a count of analyses examined).
3. **Closed post-INCONCLUSIVE menu** (narrow P5, pre-listed augmentation, stop) instead of an advisor's discretionary ruling.
4. **Blind-analyst run:** code frozen and hashed, tested on DEV, run once on PILOT inside the evaluator role.
5. **Simulate NIM_KR and power** before freezing v2-C.
6. **The external expert panel** enters via v2-C, because PREREG-T0 fixes exactly two graders.

---

## 4. Vietnamese angle (what survived)

| Keep | What | Value | Cost |
|---|---|---|---|
| **V4** | Vietnamese CPA / accounting-lecturer panel adjudicates blind subsets (G1C, E4 sample, L4 gold audit) | Highest per dollar; answers "graders are the authors" | $0–small honoraria; 1–2 weeks |
| **V-locale** | Same hidden world rendered in EN and VI (`1.234.567,89`, dd/mm/yyyy, diacritics, Circular 99 account names, optional OCR noise) as a controlled factor | Tests whether evidence gates and normalisers survive locale shift: a robustness result, part of RQ4 | 2–4 builder-weeks; $10–30 |
| V-anchor (optional appendix) | 40–60 company-years of pre-audit vs audited statements plus mandatory explanation letters (HOSE/HNX), hand-annotated | Real-world adjustment base rates; external validity | ~20 h annotation; $20–60 |

**Cut:** full FAB-VN (V1); VN–EN mismatch detection (V2 as written); Vietnamese student model (V3).

---

## 5. Timeline (INFERENCE)

| When | Milestone |
|---|---|
| 11/01–11/16 | T0 per §1 P1; `PREREG-L` before opening; authorship package started; L4 spec + 20-binder prototype (builder, not on the T0 machine while T0 runs); expert panel recruited |
| 11/16–11/19 | Claude ruling G1/G2, Report #1, midterm deck (tiered) |
| Late Nov–Dec | v2-C freeze with new baselines + tiers; B1 if G2 ≠ NO-GO; L4 build + gold audit; ASK-eval; arXiv preprint #1 (T0: grader validity + RQ1 DEV/PILOT) |
| Jan–Feb 2027 | PILOT + G3; L4 runs (RQ2, RQ3 at scale, locale factor); Tier 0 scaling; optional Tier 1 SFT |
| Mar–Apr 2027 | FINAL once; expert panel on FINAL sample; thesis writing |
| May 2027 | NeurIPS 2027 Evaluations & Datasets (2026 deadline was 6 May; 2027 unannounced) or EMNLP 2027 via ARR (~May, INFERENCE) |

**Admissions (REPORTED; verify):**

| Program | Deadline | Implication |
|---|---|---|
| ETH | 30 Nov 2026 | Too early: only work in progress |
| EPFL | 15 Dec 2026 | Preprint #1 possible |
| NUS MComp AI | 31 Jan 2027 | Preprint #1 + L4 prototype |
| TUM | 31 May 2027 (unofficial) | Fuller story |

---

## 6. What still caps the score (known)
- 22 FINAL tasks from 3 binders; synthetic FAB; one benchmark for the method claim.
- RQ1 for 10 models rests on replay-reconstructed workbooks (DEV+PILOT only).
- L4 realism; gold limited to numeric cells.
- Two non-coding students; AI-built code.

---

## 7. Questions for round 2
1. Rescore v1 from your lens (/10). What is still wrong?
2. Exactly what would take it to **9/10** and to **10/10** from your lens? Mark each condition FEASIBLE / STRETCH / OUT OF REACH, given:
   - two students who do not code, AI builders;
   - total budget ≈ $300–700 including GPU;
   - time to ~May 2027.
3. Is the ceiling of topic #4 higher than v1? Describe the most ambitious **credible** version built on D4's assets.
4. The single highest-leverage addition or cut.
