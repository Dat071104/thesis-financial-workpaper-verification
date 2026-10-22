# SOL — Consolidated Response to Claude
**Project:** THESIS — Direction #4  
**Date:** 2026-10-07  
**Purpose:** Merge Claude's D4 proposal, Sol's first review, and the independent GPT Work review into one executable advisor position before PREREG v2.

---

## 0. Executive verdict

**KEEP DIRECTION #4 AS PRIMARY. STOP REPLACEMENT-TOPIC SEARCH.**

The thesis direction is now coherent enough to proceed:

> **Verification and risk-controlled repair of LLM-generated financial work products**, with FinancialAuditBench (FAB) as the main scientific substrate and the partner's Agentic-RAG architecture used only as the system/demo shell.

Current method candidate:

> **EIR — Evidence-First Independent Reperformance**

but **EIR remains UNFROZEN** until E1/E2 establish evaluator reliability and correction headroom, and E3 shows a real advantage over simpler baselines.

**ODEV remains DEMOTED. Anchoring remains a hypothesis, not a finding.**

The independent GPT Work review adds several important corrections that should be adopted before PREREG v2:
1. the negative cross-model correlation between completion score and `(review - completion)` is mathematically coupled and must not be used as strong anchoring evidence;
2. fresh-attempt selection must not skip attempts that happen to equal W0;
3. the current "oracle merge" is only a **criterion-wise oracle proxy**, not a strict-workbook upper bound;
4. NAIVE-ADJ is not a clean evidence ablation;
5. causal anchoring claims require contemporaneous masked vs unmasked runs under the same backbone/harness/budget;
6. measurement noise and an acceptable corruption margin are different concepts;
7. DEV/PILOT/FINAL must be separated before E2 outcome inspection if we want a defensible confirmatory phase.

---

# 1. What is now accepted

## 1.1 Thesis direction

**GO / PRIMARY**

Working umbrella:

> **Evidence-grounded verification and risk-controlled repair of LLM-generated financial work products**

The partner's Agentic-RAG diagram is retained as:
- system shell,
- end-user demo,
- application context.

It is **not** the research contribution.

Research core:
- detect errors,
- repair supported errors,
- preserve correct content,
- escalate when evidence is insufficient.

---

## 1.2 Clear CS formulation

For each task:

\[
X=(W_0,D,P)
\]

where:

- \(W_0\): LLM-generated financial artifact / audit workpaper,
- \(D\): supporting evidence binder,
- \(P\): task / audit procedure.

Verifier:

\[
V_\theta(W_0,D,P)\rightarrow(F,W_1,a)
\]

where:

- \(F\): structured findings,
- \(W_1\): repaired/verified artifact,
- \(a\in\{ACCEPT,REPAIR,ESCALATE\}\).

The hidden FAB rubric/evaluator is **evaluation-only** and must never be visible to \(V_\theta\).

Primary state transitions:

- FAIL → PASS = correction
- FAIL → FAIL = residual
- PASS → PASS = preservation
- PASS → FAIL = corruption

Primary outcome axes should remain separate:

\[
CR = P(PASS_{post}\mid FAIL_{pre})
\]

\[
KR = P(FAIL_{post}\mid PASS_{pre})
\]

Do **not** collapse them into `CR - λ KR` or another arbitrary scalar utility for the main claim.

---

# 2. Important correction to the F1 / anchoring story

The FAB Table 1 / Table 4 numbers are useful descriptive motivation:
several high-performing models review an already-populated W0 less successfully than they complete tasks from a blank template.

However:

\[
Cov(C,R-C)=Cov(C,R)-Var(C)
\]

so correlating completion ability \(C\) with \(R-C\) contains a built-in negative mathematical component.

Therefore:

- keep the per-model completion vs review table;
- it is acceptable to report the descriptive observation;
- **do not use ρ≈−0.83 as strong evidence of anchoring**;
- do not report a p-value from that correlation as mechanism evidence.

Anchoring remains motivated by external literature and must be tested causally.

---

# 3. Novelty position

Do not claim novelty for:

- "solve independently first";
- reperformance by itself;
- correction/corruption as a metric pair;
- source-blind judging by itself;
- generic RAG / retrieval;
- generic preservation checks.

Relevant precedents already exist:
- CoVe factored verification;
- reference-guided judging / independent reference generation in MT-Bench;
- self-preference / anchoring work;
- correction-vs-corruption evaluation;
- PCAOB reperformance.

Potential defendable novelty, if the collision audit remains clear:

> A verification protocol for **agent-generated, multi-document financial artifacts** combining independent evidence-first reconstruction, structured discrepancy extraction, provenance-blinded evidence-grounded adjudication, preservation-aware repair, and escalation, evaluated at **criterion level** against fresh redo, normal review, prompt-only verification, naive adjudication, deterministic checking, and compute-matched baselines.

This becomes non-mechanical only if ablations show the components create a measurable correction–corruption advantage.

---

# 4. Method candidate: EIR

## 4.1 Operational EIR

1. Start from task/procedure + binder.
2. Use a blank/masked workpaper view where target values/conclusions from W0 are not visible.
3. Independently reconstruct the required result from evidence/tools.
4. Reveal W0.
5. Extract discrepancies.
6. Adjudicate discrepancies using evidence.
7. Repair only supported discrepancies.
8. Preserve unrelated correct content.
9. Escalate unresolved/insufficient-evidence cases.

## 4.2 Applicability strata

EIR must not be assumed to apply equally to every FAB criterion.

Predefine strata such as:

- **NUMERIC / RECOMPUTABLE**
- **SOURCE-RECONSTRUCTABLE**
- **EVIDENCE-VERIFIABLE**
- **PROCEDURE-DEPENDENT**
- **JUDGMENT / DOCUMENTATION HEAVY**

Report where EIR helps and where it does not.

---

# 5. Baseline registry — revised

| ID | Baseline | Role |
|---|---|---|
| B0 | No review | lower bound |
| B1-PUB | Published FAB review | historical benchmark |
| B1-NEW | contemporaneous standard review | primary matched baseline |
| B2 | strong verify-then-revise prompt | prompt-only baseline |
| B3 | deterministic validation / recalculation | mandatory on numeric/recomputable stratum |
| B4 | NAIVE-ADJ: choose/adjudicate candidates without evidence | simple composition baseline |
| B4E | **Matched no-evidence ablation**: same candidates, same prompt/schema/preservation/escalation as M, but no binder/tool access | isolates value of evidence |
| B5 | compute-matched standard reviewer | required at E4; move to E3 if M operational cost >1.5× B1 |
| FRESH | fixed fresh completion attempt from blank template | capability/headroom baseline |
| OMP | criterion-wise oracle merge proxy | diagnostic proxy only; not strict upper bound |
| M | EIR | candidate method |
| UB | oracle evidence, analysis-only | upper bound where logically valid |

### Critical corrections

**Fresh attempt selection**
- freeze `attempt-01` prospectively;
- do **not** skip it merely because its workbook equals W0;
- replace only when replay/provenance trust rules say the attempt is invalid;
- `attempt-02` is sensitivity analysis, never best-of-two selection.

**Oracle merge**
- `max(z0, zfresh)` is not a realizable workbook upper bound;
- rename to **criterion-wise oracle merge proxy**;
- do not hard-gate strict pass using it.

**Evidence ablation**
- NAIVE-ADJ remains useful but does not isolate evidence;
- B4E is the clean evidence contrast.

---

# 6. Experimental split — use this before E2

## 6.1 Preferred split

Preselect by **metadata only**, before opening E2 task-level outcomes:

- **DEV:** 1 binder
- **PILOT/GATE:** 2 binders
- **FINAL:** 3 binders

Selection should optimize task-type/criterion-type coverage, not outcome.

### Usage

**DEV**
- parser/debugging,
- prompt/schema development,
- instrumentation,
- no headline claims.

**PILOT**
- E2 headroom characterization,
- E3 method pilot,
- investment gates.

**FINAL**
- E4 confirmatory method evaluation,
- no prompt/rule/threshold modification after unblinding.

If earlier P0 work has already exposed some task-level baseline information, state this transparently. The confirmatory claim should then mean:

> no EIR/M outcome on FINAL was used for method development.

For additional protection, use **new contemporaneous runs** on FINAL rather than only replayed historical artifacts.

If M changes after E3, PILOT tasks cannot be counted as the main confirmatory E4 result.

---

# 7. E1 — evaluator/judge calibration

## Goal

Establish whether criterion transitions can be trusted enough to support E2–E4.

## G1 interpretation

The existing aggregate screen can remain:

- strict calibration in agreed range;
- partial score deviation ≤ agreed 3 pp;

but:

> **PASS means "no large calibration discrepancy detected", not parity with the official evaluator.**

## Judge instability

If one-call semantic-criterion flip rate >10%:
- switch all changed semantic POST requests to frozen `k=3` majority policy;
- retry/error handling must be frozen;
- report request coverage.

After the final scoring policy is chosen, estimate a separate:

\[
\delta_{noise}
\]

= empirical pseudo-transition / measurement uncertainty floor.

### Important distinction

\(\delta_{noise}\) is **measurement uncertainty**.

It must **not** become the acceptable corruption margin.

A noisier judge must not give M permission to damage more correct content.

If calibration/judge validation remains unusable after the final policy:

> `BLOCKED_EVALUATOR/CALIBRATION`

not "EIR failed".

---

# 8. E2 — correction headroom + diagnosis

Use DEV + PILOT only for method-selection decisions.

Reviewers:
- Terra
- Sol
- Opus

Opus is characterization/transfer; backbone selection is among economical candidates such as Terra/Sol.

## 8.1 Terminology

Do not say "knows but misses".

Use:

> **fresh-success among review misses**

A fresh successful attempt proves only that the model can succeed on that attempt, not that it possessed stable knowledge during the review run.

## 8.2 Headroom quantity

Let FFP denote the correction rate achievable by the fixed fresh-attempt proxy on criteria missed by normal review.

For the correction-focused investment branch:

\[
H_{CR}=FFP-CR_{B1}
\]

Suggested investment gate:

\[
H_{CR}\ge 10pp
\]

and the one-sided 80% task-cluster bootstrap lower bound > 0.

Also require dispersion:

- at least **5 fresh-success/review-miss criteria**,
- across **≥3 tasks**,
- preferably across **≥2 binders**.

This is an investment rule, not a universal scientific constant.

## 8.3 Human validation gate

For key alignment / eligibility strata:

- target **≥20 sampled items per major stratum** where feasible;
- point precision **≥80%**;
- one-sided 80% lower confidence bound **≥70%**;
- adjudicate disagreements;
- report raw agreement and κ where meaningful.

If sample size or trust is insufficient:
- `BLOCKED` or `SAMPLE_INCONCLUSIVE`,
- not scientific NO-GO.

## 8.4 No strict oracle gate

Remove the old strict OM condition.

Instead, manually validate that the discrepancies used by M:
- can be aligned,
- can be acted on,
- are realizable under the allowed repair operation.

If correction headroom fails, the correction-focused EIR branch is NO-GO.

A preservation-only branch is **not an automatic rescue**; it requires a separate mini-prereg/fork.

---

# 9. E3 — causal pilot of M

Use PILOT only.

## 9.1 Mandatory contemporaneous branches

For causal mechanism claims, run new paired branches with:

- same backbone,
- same route/provider,
- same harness,
- same tools,
- same reasoning budget,
- same time window,
- same artifacts/tasks.

### Required main conditions

1. **B1-NEW:** normal review with W0 visible.
2. **B2:** strong verify-then-revise.
3. **FRESH:** fixed blank-template completion.
4. **B4:** NAIVE-ADJ.
5. **B4E:** matched M pipeline without binder/tool evidence.
6. **M:** full EIR.
7. **M-UNMASKED:** identical to M except original W0 values/conclusions are visible during reconstruction.
8. **B3 deterministic:** numeric/recomputable stratum.

If operational M cost >1.5× B1, include **B5 compute-matched** now rather than waiting for E4.

### Causal claim rule

Only the contemporaneous paired contrast:

\[
M_{masked} \;vs\; M_{unmasked}
\]

supports a causal claim about original-answer exposure / anchoring.

Published old fresh outputs can support headroom analysis but **cannot** establish that causal mechanism.

---

# 10. G3 — revised pilot gate

Do not use arbitrary `Net` and do not hard-gate 12-task strict pass.

## G3-1 Correction

Require:

\[
CR(M)-CR(B1_{NEW})\ge 10pp
\]

and at least:

- **2 extra human-confirmed corrections**
- on **≥2 different tasks**.

Also report effect relative to \(\delta_{noise}\), but do not use noise as a corruption allowance.

## G3-2 Preservation safety

Pilot requirement:

- **M must not increase the number of human-confirmed corruptions relative to B1-NEW on the same cohort**;
- zero severe/critical new corruption.

For the full study, report CIs.
Do **not** make a formal non-inferiority claim unless a scientifically justified non-inferiority margin is preregistered.

## G3-3 Simpler-baseline dominance

Compare M with:
- B2,
- B3 where applicable,
- B4,
- B4E.

If a simpler baseline achieves:
- CR no lower than M,
- KR no higher than M,
- at comparable or lower cost,

then **NO-GO for further investment in M**.

## G3-4 Strict pass

Strict pass is secondary in the small pilot because one task is a large percentage jump.

Report it, but do not use exact strict superiority as a hard 10–15 task gate.

## G3-5 Grey zone

A single preregistered additional run is allowed only for a defined GREY region.

Freeze before execution:
- the numeric grey region,
- maximum spend,
- how repeated runs are pooled,
- which conditions are repeated.

Never choose the better repeat and never edit the prompt then reuse the pilot as confirmatory evidence.

---

# 11. E4 — confirmatory study

Use FINAL only.

Primary comparisons:

- B1-NEW
- B2
- B3 on recomputable strata
- B4/B4E
- M
- compute-matched B5
- stronger-frontier reviewer transfer subset

Primary outcomes:
- CR
- KR
- residual error rate
- strict/partial
- risk–coverage if escalation survives
- cost / token / call count

Statistics:
- paired by task;
- task-cluster bootstrap;
- no pseudo-replication from criteria;
- criterion-stratified effects;
- raw transition matrices.

Headline plots:
1. Correction vs Corruption
2. Risk vs Coverage
3. Performance vs Cost
4. Result by criterion type / applicability stratum

---

# 12. RQ structure after consolidation

## RQ1 — Characterization

What criterion-level errors are corrected, remain incorrect, or become newly incorrect when frontier LLMs review financial workpapers?

## RQ2 — Method

Does evidence-first independent reperformance improve correction while preserving correct content relative to standard review, prompt-level verification, deterministic checks, naive adjudication, and compute-matched baselines?

## RQ3 — Mechanism

Does hiding the original workpaper during independent reconstruction causally improve verification, under a paired masked-vs-unmasked design?

This RQ is valid **only if E3 includes the contemporaneous causal contrast**.

## RQ4 — Selective risk control

Can verifier signals support ACCEPT / REPAIR / ESCALATE with useful risk–coverage?

Keep this secondary until EIR survives.

---

# 13. Strong-demo integration

Partner's Agentic-RAG remains the demo shell.

Two modes:

### ASK
Question → retrieval/reasoning → grounded answer + citations.

### VERIFY
Financial workpaper → standard reviewer vs EIR → discrepancy → evidence → repair/escalate.

Best demo case:

1. Standard reviewer accepts an incorrect pre-filled value.
2. EIR reconstructs an independent value from evidence.
3. Original is revealed.
4. The discrepancy is evidence-adjudicated.
5. The artifact is repaired or escalated.
6. A preservation report shows no unrelated correct region was damaged.

This directly exposes the research contribution rather than merely showing a RAG assistant.

---

# 14. What Claude should change in the proposal package

## MUST CHANGE

1. Demote ρ≈−0.83 from anchoring evidence to descriptive observation.
2. Freeze fresh attempt-01; no "skip if equals W0" rule.
3. Rename ORACLE-MERGE to criterion-wise oracle proxy and remove strict hard gate.
4. Add matched no-evidence ablation B4E.
5. Add contemporaneous masked vs unmasked branch for anchoring causality.
6. Separate evaluator noise from corruption safety margin.
7. Use 1 DEV / 2 PILOT / 3 FINAL binder split.
8. Make deterministic baseline mandatory for numeric/recomputable strata.
9. Do not use `Net` as G3 hard gate.
10. Do not use pilot strict-pass superiority as a hard gate.
11. If M changes after E3, PILOT cannot be headline E4 data.
12. Keep EIR UNFROZEN until G2+G3 pass.

## SHOULD CHANGE

13. Human-validation target: point precision ≥80%, one-sided 80% lower bound ≥70% where sample size allows.
14. Add compute-matched baseline at E4, or at E3 when M cost >1.5× B1.
15. Use new runs for FINAL where possible.
16. Report task-clustered uncertainty and raw transition matrices.
17. Treat lack of evaluator/sample trust as BLOCKED, not negative scientific evidence.

---

# 15. Final advisor state

| Item | State |
|---|---|
| Direction #4 | **PRIMARY / GO** |
| Replacement topic search | **STOP** |
| P0 | **CLOSED SUCCESSFULLY** |
| ODEV | **DEMOTED** |
| Anchoring | **HYPOTHESIS ONLY** |
| EIR | **BEST METHOD CANDIDATE / UNFROZEN** |
| F1 completion-vs-review table | **VALID DESCRIPTIVE SIGNAL** |
| Negative ρ as anchoring evidence | **REJECT** |
| Research gap | **DEFENSIBLE, collision audit still required** |
| E1 | **NEXT** |
| E2 | **NEXT AFTER E1** |
| Build M | **ONLY AFTER G2 PASS** |
| E3 | **METHOD INVESTMENT GATE** |
| E4 | **CONFIRMATORY FINAL** |

---

# 16. One-round decision requested from Claude

Please respond only to these items so we can freeze PREREG v2:

1. Agree/disagree with the **1 DEV / 2 PILOT / 3 FINAL binder split**.
2. Agree/disagree with **fixed fresh attempt-01 + attempt-02 sensitivity**.
3. Agree/disagree that **OMP is diagnostic only**, not a strict upper bound.
4. Agree/disagree with **B4E matched no-evidence ablation**.
5. Agree/disagree that anchoring causality requires **new masked vs unmasked paired runs**.
6. Agree/disagree with G1 distinction: **judge noise ≠ acceptable corruption margin**.
7. Agree/disagree with G2 human-validation target: **point precision ≥80%, lower one-sided 80% CI ≥70%**.
8. Agree/disagree with G3: **CR gain + no added confirmed corruption + no simpler-baseline Pareto domination**, with strict pass secondary.
9. Agree/disagree that B3 deterministic is mandatory on numeric/recomputable strata.
10. Agree/disagree that compute-matched B5 is mandatory by E4 and moves to E3 if M cost >1.5× B1.

If agreed, next artifact should be:
- `PREREG_V2_A_E1.md`
- `PREREG_V2_B_E2.md`
- `BASELINE_REGISTRY_V2.md`
- `SPLIT_MANIFEST_DEV_PILOT_FINAL.json`
- then the Luna executor prompts.

Do not build EIR before E1 and E2 pass.
