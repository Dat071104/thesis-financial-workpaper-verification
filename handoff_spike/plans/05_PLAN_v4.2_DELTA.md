# Plan v4.2 delta: integrating the independent audit of v4.1

> **Author:** Claude Opus 5.5 (plan owner), 2026-11-01 evening.
>
> **Status:** a delta on top of `04_ADVANCED_PLAN_v4.1_FINAL.md`. Everything in v4.1 stands unless changed here.
>
> It still takes effect only after the students' D1 record and the supervisor's response.
>
> It changes nothing in T0 (PREREG 23, prompt 25, gates, caps, pins, seeds).
>
> **Input:** `../cross_review_audit/00_README.md`.

## 0. Verdict on the audit

The audit is **good and mostly right**. It is the first review to name the gap between the method we *propose* (full EIR) and the method we actually *test*.

| Audit point | My decision | Why |
|---|---|---|
| P0: EIR not tested end-to-end | **Accept, with a cheaper fix than the audit proposes** (§1) | The audit suggests a pilot on FAB DEV or a new cohort. FAB DEV has only 8 judge-graded tasks. The exact-gold binders from Study 2 test EIR with no judge and with more units, reusing calls we already make |
| P0: π* needs sign conditions and real prevalence | **Accept** (§2) | Correct. The 50% error rate in the design is artificial |
| P0: timeline | **Noted; not blocking** (§6) | The owner says time is not a concern. May stays the default; a March contingency is kept |
| P1: K4-D baseline too weak (only buggy v1) | **Accept** (§3) | Add a strong deterministic field-matching baseline. Position K4-D as software assurance unless the typed checks add measurable value. Cite the HCOMP 2026 oracle-backed checker-field study |
| P1: exact gold ≠ observable gold | **Already in v4.1; restated as a hard gate** | The displayed-pack solvability audit can never be cut to reach n |
| P1: RQ4 metadata confound | **Accept** (§4) | A real confound: A3 must not get information that A2b lacks |
| P1: human panel / 46 cases representativeness | **Already limited in v4.1** | The downgrade labels and the stem-family analysis stay |
| P1: Study 2 controls (target rule, per reviewer × preparer, synthetic vs FAB error types) | **Accept** (§2) | Cheap; strengthens external validity claims |
| P2: VM / cash inconsistency | **Accept** (§5) | One forecast; VM only when needed |
| "No more AI panels" | **Agree** | The plan is at diminishing returns. The next information comes from the spike, T0 and humans |
| Ranking: C4 + C3 strongest; C5, C6 supporting | **Agree** | Matches v4.1 §2 once Study 2b is added |

## 1. Study 2b: cell-level EIR ablation on the same binders (closes the P0 EIR gap)

Study 2 already produces, for each target (one wrong-draft cell and one correct-draft cell per binder) and each reviewer:
- a **hidden** answer, which is exactly EIR's FRESH step;
- a **visible** answer, which is a strong-prompt standard review that sees the draft.

EIR needs only one more step: **when FRESH ≠ draft**, run blind A/B adjudication (both orders, candidates unlabeled) plus the typed checker, then apply the preservation policy.

| Arm | Built from | Extra calls |
|---|---|---|
| R: standard review | Study 2 visible call | 0 |
| F: FRESH replaces the draft | Study 2 hidden call | 0 |
| E: EIR = FRESH → compare → blind A/B (2 orders) → checker v2 → REPAIR / ACCEPT / UNRESOLVED | hidden call + adjudication only where FRESH ≠ draft | at most 120 targets × 2 reviewers × 2 orders = 480 |
| E−c: EIR without checker | same adjudication calls, deterministic checker switched off | 0 (the checker is deterministic) |

**Outcomes (exact gold, judge-free):** for each arm, measure:
- the **fix rate** on wrong-draft targets;
- the **break rate** on correct-draft targets;
- the **unresolved rate**;
- the **cost per target**.

Report per reviewer and binder-level uncertainty.
- **Primary for 2b** (registered with PREREG-G): EIR versus R on the break rate, with the fix rate as co-reported.
- **Ablations:** E vs F (value of adjudication and preservation) and E vs E−c (value of the checker).

**Claim limit:** cell-level EIR on synthetic exact-gold binders, an oracle-assisted evidence pack, two named reviewers. **Not** full-workbook EIR on FAB FINAL. That remains a conditional extension.

**Cost:** under $3 (I). Same gate as Study 2 (15 Dec, or earlier under §6).

**Note on SOL-03:** A/B adjudication here is EIR's legitimate second stage, run *after* FRESH. The hidden condition stays free-response with no candidates.

**Result: the thesis identity becomes "evaluation-first, with a judge-free component-level test of the proposed method."** EIR superiority is claimed only for this setting, and only if 2b shows it.

## 2. Study 2 statistical analysis plan: corrections

- **Primary curve, not a single threshold:** Δ(π) = (1 − π)·B − π·H, plotted over π ∈ [0, 1], with a binder-bootstrap band.
- **Sign cases are registered before TEST:**

| Observed | Reported conclusion |
|---|---|
| H > 0 and B > 0 (both CIs exclude 0) | Trade-off; report π* = B / (B + H) with a bootstrap CI |
| H > 0, B ≤ 0 | Hiding the draft is never worse |
| H ≤ 0, B > 0 | Showing the draft is never worse |
| H < 0, B < 0 | Reversed trade-off; report as found |
| B + H ≈ 0 or a CI spanning 0 | π* undefined or unstable; report Δ(π) only |

- **Real-world prevalence anchors** for reading Δ(π). The 50% error rate in the design is artificial. Two anchors:
  - (a) the preparers' observed error rate on eligible cells in the candidate pool;
  - (b) the criterion-level FAIL rate of FAB input drafts, from T0 PRE grading, used only as a descriptive figure from the authorized handoff.

  π* is never presented as a deployment rule without stating which prevalence applies.
- **Target selection:** frozen random choice among eligible cells (not "easiest error"). Report the eligibility funnel.
- **Reporting:** per reviewer and per preparer. Pooling is secondary.
- **Representativeness check:** compare synthetic error types (COPY / AGGREGATE / ARITHMETIC; wrong operand / wrong period / arithmetic slip) with the error types humans label in Study 1. Descriptive only.
- **Insufficient sample:** if fewer than 40 eligible binders, report the achieved n and the Δ(π) curve only; no π*.

## 3. K4-D: stronger baseline and honest positioning

| Checker | What it binds |
|---|---|
| v1 (current) | Label anywhere in quote + row + header + title (the lexical bug) |
| **v1.5 (new baseline)** | Deterministic field match: account, period and column must match the cited cell. VALUE only |
| v2 (typed) | v1.5 plus COMPUTED operand binding and recomputation |

- **Report:** false support and false reject for each checker on the held-out suite.
- **Claim:**
  - If v2 beats v1.5 only on COMPUTED cases, claim exactly that.
  - If v2 ≈ v1.5, K4-D is a **software-assurance contribution** (defect found, fixed, regression-tested), not a new verification algorithm.
- **Related work:** add the HCOMP 2026 "From Answers to Audit Opinions" oracle-backed checker-field evaluation (400 cases) as the closest prior work.

## 4. RQ4-VN: remove the metadata confound

- **Same information for both arms:** A2b and A3 both receive the same structured validity records (instrument, effective interval, entity class, fiscal-year rule) in addition to the same raw text.
- **Only the policy differs:** A3 runs a deterministic validity check *before* answering and must abstain or re-retrieve if it fails. A2b self-critiques freely.
- **Optional diagnostic A2a:** self-critique with raw text only, to show the value of the metadata itself (descriptive).
- **Key audit:** a lecturer or practitioner checks the regime-transition keys, especially those depending on fiscal-year start (MoF guidance). If nobody is available, the downgrade label applies.

## 5. Money and VM: one forecast

| Line | Max | Expected |
|---|---:|---:|
| Study 1 judge diagnostics | $8 | $2–6 |
| Study 2 + 2b (gated) | $40 | $4–15 |
| RQ4-VN | $10 | $3–8 |
| Builder isolation | $30 | $0–30 |
| Reserve | $12 | $0 |
| **Total new cash** | **$100** | **$10–60** |

**VM rule:**
1. Start with an isolated local environment: a WSL distro with no drive automount and no keys ($0).
2. Rent the **Vietnamese VM** (owner's provider, prepaid, about 8 vCPU / 16–32 GB) only if the local spike shows a real CPU, RAM or isolation bottleneck, or if builders must run while the laptop is busy with T0.
3. Same data rules either way: synthetic and DEV only, no T0 keys, no FINAL, no rubrics.

## 6. Timeline

**Owner, 11/01:** time is not a concern, because AI builders speed up the work. The v4.1 calendar (May defence) stays the default; confirm the faculty dates when convenient.

The speed-up applies to code, specs, analysis scripts and checks. It does **not** apply to:
- human labels (G1/G2 packets, Study 1 break confirmations);
- the students' own English writing;
- practitioner sittings;
- competence checks.

Those stay on the human clock, and the 15 Dec hours rule still governs Study 2/2b.

Contingency only, in case the faculty date turns out to be **March 2027**: It is feasible only with the hours rule measured over 4 weeks instead of 6:

| Milestone | May defence (v4.1) | March defence (v4.2-M) |
|---|---|---|
| Spike report | 22 Nov | 22 Nov |
| RQ4 corpus / policy freeze | 30 Nov / 12 Dec | 30 Nov / 6 Dec |
| Study 2 + 2b GO/STOP | 15 Dec | **1 Dec** |
| RQ4 run | 16–22 Dec | 8–14 Dec |
| Study 2 + 2b run and analysis | by 20 Jan | **2 Dec–10 Jan** |
| Scope freeze | 15 Feb | **10 Jan** |
| Full student draft | 5 Apr | **10 Feb** |
| Substantive freeze | 15 Apr | **20 Feb** |
| Defence | May | March |

**Under March, cut first:**
1. A2a;
2. silent/decoy diagnostics;
3. E−c;
4. then the whole Study 2/2b if the 1 Dec rule fails.

Writing starts in November, not January.

## 7. Training and the Vietnamese dataset (owner question, 11/01)

- **The RQ4-VN set (46 cases) is an evaluation set.** Fine-tuning on it would contaminate the test, and 46 cases are far too few to train on.
- **Fine-tuning GPT models:**
  - As far as I know (I), OpenRouter is an inference router and does not offer fine-tuning. Fine-tuning an OpenAI model goes through OpenAI's own fine-tuning API, if that model supports it.
  - That route is allowed (you train *their* model on *your* data). But it is paid, closed and not reproducible, and it adds little thesis value.
- **Distillation is not allowed:** using GPT (or Claude) **outputs** to train another model is barred by provider terms. This is a settled project rule and stays.
- **Using GPT to *draft* Vietnamese questions is fine,** provided every answer key is written and checked by the students against the primary clause. A model-generated key is not gold, and errors in such keys are exactly what RQ4 studies.
- **If a training pilot happens:**
  - an open model (Qwen class), LoRA;
  - inputs from open preparers, labels from exact generator gold;
  - Kaggle free GPU, $0;
  - only after Study 2 passes and only under a May defence;
  - otherwise it becomes the master's proposal.

## 8. Final scope (after 4 review rounds plus Sol plus this audit)

| Tier | Item | Note |
|---|---|---|
| **Core: evidence** | Study 1 on FAB (T0 + addendum) | Descriptive; does not depend on Study 2 |
| **Core: engineering** | Exact-gold environment (P-GEN-1 + solvability gate) and K4-D (v1 / v1.5 / v2) | Valid test results required |
| **Core: supporting** | RQ4-VN, metadata-matched | Independent keys; downgrade label if no expert check |
| **Core: credibility** | External humans, reproducibility package, authorship record | |
| **Gated research upside** | Study 2 (H, B, Δ(π)) + **Study 2b (cell-level EIR ablation)** | One gate. The strongest contribution if it runs (C3 + C4 + an EIR test) |
| **Optional** | Training pilot (open models only); full EIR on FAB FINAL; extra models | Only after the core is secured |

**Is the scope optimal?** For grade per student-hour, yes: this is close to the optimum. Further breadth (training, more models, more panels) lowers expected quality. The remaining risk is execution and the real deadline, not design. Stop AI panels. The next decisions come from:
- the faculty deadline;
- the D1 record;
- the 22 Nov spike;
- T0 results.
