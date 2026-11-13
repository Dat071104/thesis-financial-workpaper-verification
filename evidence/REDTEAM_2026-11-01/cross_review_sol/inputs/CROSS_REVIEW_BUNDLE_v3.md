# CROSS_REVIEW_BUNDLE: Tier 1 of the D4 cross-review packet in one file

Contents, in order: 00_START_HERE.md, 02_REVIEW_POINTS.md, 01_DECISIONS_REGISTER.md, plans/03_MASTER_PLAN_v3_LEAN.md. Generated 2026-11-01 by Claude Opus 5.5. Each part begins with a horizontal rule and a 'FILE:' line.

---

<!-- FILE: 00_START_HERE.md -->
**FILE: `00_START_HERE.md`**

# Cross-review packet: D4 thesis plan v3 (lean)

> **Prepared by:** Claude Opus 5.5 (the project's plan owner), 2026-11-01.
>
> **For:** independent reviewers from **other model families** (GPT "Sol", one open-weight model) and human readers.
>
> **Why you:** every panel that shaped this plan (38 reports) was a Claude Sonnet 5.5 persona, so they share one family's blind spots. We need a different family's judgement on the decisions that matter.

## 1. What we ask of you (please read first)

1. Read `02_REVIEW_POINTS.md`. It holds **12 load-bearing decisions**. For each one, answer:
   - **verdict:** AGREE / MODIFY / REJECT;
   - **why:** 2–6 sentences;
   - **concrete alternative:** required if MODIFY or REJECT;
   - **confidence:** H / M / L.
2. Then list **at most 5 issues we missed** that are FATAL or MAJOR, meaning they would move the thesis grade by 0.3 or more, or break validity.
3. Mark factual claims **V** (you checked a primary source), **R** (reported) or **I** (your inference).
4. Keep it to about 2,500 words or fewer.

**Not wanted:**
- wording or style edits, typos, formatting;
- small numeric nitpicks that do not change a decision;
- re-arguing the settled items in §6;
- anything about the T0 execution rulings, which a separate session handles.

## 2. Background in one page

**Who.** Two Vietnamese undergraduates are writing a CS/AI graduation thesis:
- SV1 is the owner; SV2 ("Pai") is the partner.
- **Language and length:** the thesis is written **in English** by the students themselves, with effectively no page limit.
- **Code:** they do **not** code. All code is written by AI builders (Claude Opus 5.5 / Fable 5.1, GPT via Codex) from written specs, and it is tested independently.
- **Execution:** an AI executor (Grok) runs the preregistered measurement "T0".
- **Dates:** midterm about **2026-11-19**; final about **May 2027**.
- **Priorities:** thesis grade first, master's admission second, a paper third.

**Topic #4 (the professor's text).** "Verification and risk control of LLM outputs in finance". Listed techniques:
- citation-aware generation;
- fact-checking;
- self-verification;
- critique-and-revise;
- numeric consistency;
- an independent evaluator agent.

Expected result: an evaluation framework that reduces false information, misread regulations and unsuitable advice.

**Assets.**
- **FinancialAuditBench (FAB)** (arXiv 2609.32835, MIT licence):
  - 45 completion and 45 review tasks on synthetic audit binders;
  - graded by an LLM judge (gpt-5.6-luna) against human-written rubrics;
  - review = "review and correct the workpaper".
- **FAB's generator** samples a hidden "world" (the true ledger) before rendering documents. Grading never uses it, so exact gold is possible for derived cells. Caveat: the stock CLI deletes the world after each run, so a patch is needed (§5).
- **EIR, the students' method:**
  - FRESH re-derivation of the workpaper without seeing the draft;
  - deterministic alignment into blocks;
  - blind A/B adjudication in both orders;
  - a typed evidence checker (VALUE / COMPUTED / TEXT);
  - a preservation policy: REPAIR / ACCEPT / UNRESOLVED / ESCALATE.
- **T0, a frozen preregistration (PREREG 23):**
  - task split DEV 8 / PILOT 15 / FINAL 22 (sealed);
  - gates G1 (grader validity) and G2 (headroom);
  - backbone gpt-6-luna.
  - Status 11/01: in progress, about $1.30 of a $33 key spent.
- Two human graders (the students) and, to be recruited, 2–3 practising auditors.

**Budget change.** The owner rejected a $700 plan (v2). New target:
- **new money ≤ about $100**;
- GPU $0;
- the AI builders run on subscriptions.

**How the plan was made.** Three red-team rounds, 38 persona reports:

| Round | Panels | Scored | Scores |
|---|---|---|---|
| 1 | 8 | the original plan | 4.9 current → 7.1 forecast |
| 2 | 17 | v1 | mean 5.7 |
| 3 | 13 | the lean plan | 7.3 as written → about 8.0 with fixes |

Claude merged these into `plans/03_MASTER_PLAN_v3_LEAN.md`.

## 3. Read order

| Tier | Files | Size |
|---|---|---|
| **1, required** | this file; `02_REVIEW_POINTS.md`; `01_DECISIONS_REGISTER.md`; `plans/03_MASTER_PLAN_v3_LEAN.md` | about 90 KB |
| 2, as needed | `03_PANEL_INDEX.md` (one line per report); `round3/` (13 reports behind v3) | about 180 KB |
| 3, history | `plans/00–02` (v0, v1, v2); `round1/` (8); `round2/` (17) | about 400 KB |

If you can take only one file, use **`CROSS_REVIEW_BUNDLE.md`**. It is Tier 1 joined into one file, in this order: 00 → 02 → 01 → plan v3.

## 4. Rules

- Hidden evaluation material is not included and must not be requested: the sealed FINAL split, evaluator outputs, `rubric.json`, task tests.
- Panel reports are **AI opinions, not evidence**. Weigh their arguments, not their votes.
- Grades are on a /10 scale. Vietnamese committees often grade higher than international rigour scales; R3-03 found that advisor and reviewer each carry weight ×2 in a typical formula (UIT Regulation 159/2024).

## 5. Facts Claude verified in code or on disk (11/01)

You may check these if you have the repositories.

| Fact | Where |
|---|---|
| The FAB generator CLI deletes `sampled_world/` and `validation/` after a successful run, so gold needs a patch ("P-GEN-1") | `synthetic_binders/fsm.py` L73, L110–116 |
| The generator supports two business types only (manufacturing, staffing_services) | `synthetic_binders/models.py` L7 |
| The EIR evidence checker binds labels lexically: the label may appear anywhere in quote + row + header + title block | `d4/evidence/checker.py` L84–112 (R3-02, R3-10, R3-13) |
| The number normaliser deletes commas, so "1,5" becomes 15 and "1.234,5" becomes 1.2345; dates are parsed month-first | `d4/extract/normalize.py` L30, L54 (R2-15 ran stdin probes) |
| The EIR adjudicator receives the whole evidence index in one prompt | `d4/arms/eir.py` L63–64 |
| Partner's receipt (10/28) records consent "relayed by SV1"; the owner's row reads "recorded by Claude" | `docs/receipts/SV2_PREGRADE_SNAPSHOT_2026-10-28.md` L47–48 |
| 41 of 43 commits on `main` carry a Claude co-author trailer, under the owner's identity | `git log` |
| Measured T0 judge cost is about $0.00084 per request, about 7.5× below forecast | `T0_STATE/CHECKPOINT.json`, `HEARTBEAT.log` (R3-01) |
| Original FAB-chain budget was $125–260 | `docs/plan/31_ROADMAP_2026-10-23.md` |

## 6. Settled: please do not re-review

- PREREG 23 is frozen, and the T0 execution rulings belong to a separate track.
- FAB is the benchmark; the backbone stays gpt-6-luna.
- No model training in the thesis core. Anthropic or OpenAI model outputs are never used as training data (terms of service).
- The thesis is in English. No press or dissemination work now.
- The principle of full AI-use disclosure. How to implement it *is* open (RP-11).
- The lean budget envelope (owner decision). How to spend inside it *is* open.

## 7. Folder map

| Path | Contents |
|---|---|
| `00_START_HERE.md` | this file |
| `01_DECISIONS_REGISTER.md` | 40 decisions with source, dissent and confidence; panel disagreements and how Claude resolved them |
| `02_REVIEW_POINTS.md` | the 12 points to review |
| `03_PANEL_INDEX.md` | one line per report (38) |
| `CROSS_REVIEW_BUNDLE.md` | Tier 1 in one file |
| `plans/` | v0 → v3 |
| `round1/`, `round2/`, `round3/` | panel reports and their rules files |
| `SESSION_LOG_2026-11-01.md` | orchestration log |
| `README.md` | folder index |

---

<!-- FILE: 02_REVIEW_POINTS.md -->
**FILE: `02_REVIEW_POINTS.md`**

# The 12 review points

These are the decisions that move the grade or the validity. We left out wording, style and small numbers on purpose.

**Fields used in every point:**
- **Decision:** what v3 does now.
- **Why:** the main reasons and their sources. `R3-07` means `round3/panel_r3_07_*.md`.
- **Uncertain because:** what we are unsure about.
- **Question:** what we want answered.
- **Would change our mind:** the evidence or argument that would flip the decision.

**Priority:** HIGH means a likely change of 0.3 grade points or more, or a validity issue.

---

## RP-1 (HIGH, strategy): Is Study 2 correctly gated, or should it be committed?

**Decision.**
- Committed core:
  - Study 1 (T0 on FAB);
  - RQ4-VN (regulatory drift);
  - system and code assurance with a log-backed demo;
  - integrity work;
  - a defence kit.
- Study 2 (an exact-gold, block-level environment with counterfactual evidence interventions, "CEI") is a **gated option**:
  - spike 11/22, KC1 12/15, KC2 1/20;
  - its deterministic layer (K4-D: decoy suite, checker v1 vs v2, known-bad verifiers) costs $0 and runs once the spike passes.

**Why.**
- Two non-coders have about 265 h each until April, with about 200 h already committed (R3-05).
- A thesis is graded on finished claims. Announced, unfinished claims cost points (R2-01, R3-08).
- The lean plan's risk-adjusted grade matches v2 (R3-07).

**Uncertain because.** Study 2 is the main source of novelty and of "something that is ours".
- R3-11 calls K4 "the scientific core" if G2 is INCONCLUSIVE (65–75% likely).
- R3-10 rates a well-designed CEI as Findings-level NLP knowledge.
- With no Study 2, the grade sits about 7.3–7.5; with it, about 8.0–8.3 (R3-02).

**Question.** Should Study 2 (at least Layer L, the LLM experiment) be committed with a fallback, rather than gated? Is the K4-D deterministic layer enough of a result if KC1 fails?

**Would change our mind.**
- Strong evidence that the committed core alone cannot reach about 8 with a Vietnamese committee; or
- a realistic hours plan showing Study 2 fits.

---

## RP-2 (HIGH, contribution): Is the Study 1 headline strong enough?

**Decision.** The Study 1 headline (T0 data: about 23 tasks, about 34 validated errors, 3 binders) is:
- the **human-confirmed count of judge-flagged "broken" criteria** for the official FAB review by gpt-6-luna, with a Clopper–Pearson bound;
- the fix rate, bracketed by human-confirmed and judge-flagged values;
- a **census** of errors missed by both the reviewer and an independent re-derivation;
- the break-even arithmetic KR* = π·CR/(1−π) at π = 1 / 3 / 13% error density.

Ten replayed reviewer models go to an appendix. Cut: IPW, tipping point, atom bound, CAPA, KR significance tests and binder p-values (R3-04).

**Why.**
- These estimates are identifiable at this n.
- Students can derive them by hand.
- FAB published neither fix/break counts nor grader–human agreement.

**Uncertain because.**
- Fix/break (correction/corruption) rates are not new (Reitich, arXiv 2604.18245).
- n is small.
- The NLP and AI/ML lenses call Study 1 "evaluation engineering" (R2-13, R3-11).

**Question.** For a CS thesis, is this headline a credible primary contribution? Or should the thesis lead with Study 2 whenever it passes KC2, and frame Study 1 as the real-agent anchor?

**Would change our mind.** A reviewer showing a stronger identifiable estimand on the same T0 data at $0, or showing that the census framing is misleading.

---

## RP-3 (HIGH, design validity): Study 2 design and its primary hypothesis

**Decision** (`plans/03` §4; R3-02, R3-04, R3-10, R3-11).

**Units and evidence.**
- Block = one numeric cell with exact gold from the hidden world, after patch P-GEN-1.
- Each block gets a retrieved-K evidence pack (K = 8): lineage operands plus BM25 distractors.

**Natural errors.**
- Two weak preparer families fill single cells. Their wrong values become "drafts".
- Target ≥ 240 discordant blocks over about 120 binders.

**Interventions.**
- Evidence: supports-A / supports-B / silent / decoy. Decoy covers wrong account, wrong period, and adjacent number.
- Draft visible or hidden.
- A/B order.
- Edits are text-level on Records, because re-render does not keep consistency (verified by R3-02).

**Reviewers.**
- At least 2 families, plus a same-model resample as negative control.
- Optional ladder from Qwen3.5-4B (pinned) to gpt-6-luna.

**Analysis.**
- **One primary:** the anchoring cost on natural-error blocks: P(correct | evidence supports gold, draft visible) − P(correct | evidence supports gold, draft hidden). Paired; binder-clustered.
- Secondaries (Holm): silent-evidence anchoring; same- vs other-family cost; decoy acceptance.
- Positive control: ≥ 90% correct with supporting evidence and a hidden draft.
- Headroom gate on 20 pilot blocks: accuracy within 55–97%.
- Faithfulness tests: cited-only and cited-deleted.

**Why.**
- Intervention with exact truth adjudicates conflicting 2026 findings on model diversity versus evidence. These are Tanveer 2609.04270, arXiv 2610.28667 and VP-CONTROL 2609.10969.
- It needs no agents and no Docker.
- It is affordable (about $15–28).

**Uncertain because.**
- It may be a "toy". Single-cell fills with the evidence handed over skip selection and completeness (R3-12).
- The supports-A / supports-B cells may saturate near 100% (R3-07, R3-11).
- Weak preparers may produce unrepresentative drafts (RP-9).
- One generator makes both the evidence and the gold.

**Question.** Is this design valid and informative? Is the primary the right one? Alternatives:
- R3-10: anchoring under a "senior-approved" cue with conflicting evidence;
- R3-11: draft effect in silent or decoy cells.

Is there a confound we missed?

**Would change our mind.**
- A confound that makes the primary uninterpretable; or
- a cheaper design with clearly higher information.

---

## RP-4 (MEDIUM-HIGH, statistics): Is the "certificate" meaningful?

**Decision.**
- **Gate soundness:** deterministic false-support rates on decoys, with CP bounds, reported separately.
- **Statistical bound:** a one-sided Clopper–Pearson bound on harmful repairs.
  - Unit: one repaired block per binder, giving exchangeability over generator seeds.
  - Targets: α = 0.10, δ = 0.10, needing ≥ 22 repairs with 0 harms. α = 0.05 is conditional on ≥ 45 repairs.
  - Validation: 200 re-splits, leave-one-template-out and leave-one-industry-out.
- Call it Learn-then-Test **only** if there is a real knob of ≥ 12 configurations. Otherwise call it a CP bound.
- Common-mode residual: reported as false assurance (FA), never "certified".

**Why.**
- A fixed three-tier gate has nothing to learn, so LTT reduces to a binomial interval (R3-11).
- Students can derive CP by hand.

**Uncertain because.**
- The bound covers only generator-distributed blocks from 2 industries.
- About 100 binder units may give a loose bound.
- "One block per binder" discards data.

**Question.** Is this a real result, or cosmetic? Is the exchangeability argument sound? Would a different unit, or a hierarchical model, be better without losing hand-derivability?

**Would change our mind.** A flaw in the exchangeability argument, or a clearly better small-n method that students can still explain.

---

## RP-5 (MEDIUM, measurement): Judge bias, and false assurance on T0

**Decision.**
- **(a) False assurance is undefined on T0.** The official FAB review rewrites the workbook and never issues an "ACCEPT" (R3-04, citing PREREG 23 §5.1). T0 reports the "residual miss rate"; FA is reserved for Study 2 and EIR.
- **(b) Judge self-preference** (Pombal 2604.06996) and judge non-invariance (2609.34198) are handled by:
  - a headline on the deterministic stratum;
  - stripping authorship cues (the judge sees a normalised edit list);
  - **Haiku 5.5** as a cheap second-family judge on about 240 verdicts (about $1.4–2.8);
  - planted-error probes;
  - a pre-registered rule: if luna's false-PASS on luna outputs exceeds the other judge's by more than 10 pp, claim only within-family contrasts.

**Uncertain because.**
- Haiku is cheaper but may be weaker than Sonnet 5.5 as judge-2. A κ gate decides which one is used.
- The 10 pp rule may be underpowered.

**Question.** Do you agree with (a)? Is (b) adequate at about $4–6, or is there a cheaper or stronger design?

---

## RP-6 (HIGH, validity): Is the RQ4-VN primary true by construction?

**Decision.**

**Corpus and questions.**
- Vietnamese regulatory-drift QA over Circular 99/2025 (replaced Circular 200/2014 from 2026-01-01), Circular 133/2016 (SMEs, still in force) and the VSA.
- About 46 items:

| Type | Count | Note |
|---|---|---|
| Stale-regime | ≥ 24 | 12 stems × 2 as-of dates |
| Near-miss | 8 | |
| Opening-balance mapping | 6 | Circular 200 → 99 |
| Unanswerable | 6 | |
| Stable | 8 | |

**Arms.**
- A1 static RAG;
- A2 citation-aware;
- A2b self-critique;
- A3 bounded agentic RAG with a deterministic in-force / quote / number gate;
- A4 cross-family evaluator.

**Analysis.** One primary: stale-regime error rate, A3 vs A1, exact McNemar.

**Why.**
- It covers the professor's "misread regulations", "self-verification" and "Agentic-RAG" items.
- The keys are hard-dated.
- The large effect makes it powered: 24 items give about 0.86 power at 40% / 2% discordance (R3-09).

**Uncertain because.** R3-07 notes that a gate which checks in-force status will reduce stale answers almost by construction. If so, the primary is partly tautological.

**Question.** Is this primary meaningful? If not, what better primary fits ≤ $10 and about 46 items? Candidates:
- A3 vs A2b (deterministic gate vs self-verification);
- the corruption of correct answers;
- the near-miss stratum.

---

## RP-7 (MEDIUM, external validity): Is the practitioner validation sufficient?

**Decision.**
- Recruit 4 practising auditors or CPA/ACCA lecturers to keep 2–3. Each gives ≤ 4 h, in the window 11/28–12/13.
- 36–40 balanced items (about 50/50 "clear" vs "note"), drawn by seed, including 8 exact-gold controls.
- Auditors do only judgement tasks:
  - severity;
  - "clear / raise note / cannot conclude";
  - evidence sufficiency;
  - face validity of 20 generated errors.
- Claim: "agreement on n items, x% (CP CI)". κ is descriptive; there is no κ threshold.

**Why.** R3-12 (practitioner persona): above about 4 free hours, practitioners decline. Arithmetic belongs to students and code.

**Uncertain because.**
- Small n.
- Volunteers recruited through the professor may defer to him.
- The owner will arrange contacts "later", which puts the window at risk.

**Question.** Is this a credible outside signal for a Vietnamese CS committee? What is the minimum design that still counts?

---

## RP-8 (MEDIUM, reproducibility): Cheap models that cannot be pinned

**Decision.**
- Ladder rungs use pinned open weights (HF revision or GGUF sha256).
- Paid APIs use provider order with `allow_fallbacks: false` and a dated price table.
- A content-addressed request/response cassette store.
- A drift canary: 20 fixed prompts at start, middle and end; agreement below 95% flags the stage.
- Each cohort runs within 48 h.
- OpenRouter `:free` models are only for smoke tests.

**Why.** luna lists no dated snapshot. The legacy alias `deepseek-v4-flash` silently routes to V4.1 (V, R3-01).

**Question.** Is this sufficient for a preregistered study, or should primaries run only on pinned open weights?

---

## RP-9 (MEDIUM, design): Natural errors from deliberately weak preparers

**Decision.** The preparers are a local Qwen3.5-4B Q4 and gpt-5-nano (or DeepSeek Flash). They are chosen weak so that KC1 gets ≥ 40 wrong cells per family.

**Uncertain because.**
- Model errors are not junior-auditor errors (R3-12).
- Weak-model drafts may be easier to reject, which would understate anchoring for strong preparers.

**Question.** Does preparer weakness bias the primary? Should a stronger preparer slice (for example 20% from luna) be mandatory?

---

## RP-10 (HIGH, feasibility): Hours, calendar and money

**Decision.**
- About 265 h per student to April: about 200 committed plus about 65 buffer.
- **Hard clocks:**
  - PREREG-L hashed on 11/13, before T0 human labels open;
  - midterm 11/19;
  - RQ4 run 12/16–22;
  - auditor sitting 11/28–12/13.
- New money is about $25–80. Keys: judge $8, Study 2 $40 (kill at $32), RQ4 $10, plus ≤ $40 in vouchers. A builder VM costs about ≤ $30.
- Cut order when behind: training → reader arm and bridge → FAB chain beyond B1 → Study 2 LLM layer → auditors down to one lecturer → RQ4 down to 30 items → demo down to screenshots.

**Uncertain because.**
- T0 progress (slots 0/69 on 11/01).
- Builder quota limits; the 5-hour windows have already stopped work three times.
- The students' real availability.

**Question.** Is the committed core realistic for two non-coders? Is the cut order right? What would you drop first?

---

## RP-11 (HIGH, integrity): Is the authorship and integrity package adequate?

**Decision (K1).**
- A roles-agreement email to the professor, written by the students, that also corrects an earlier report which understated the AI roles.
- From now on, Tier-1 decisions are made by students in memos of ≤ 100 words, before any AI ruling, plus a ratification memo for past rulings.
- AI-free grading with signed attestation.
- The partner's own confirmation of the receipt.
- `AI_PROVENANCE.md`, `Assisted-by` trailers, and one git identity per person.
- Students write the English prose, with version history; AI only proofreads, and this is disclosed.
- Five live defence tasks and a witnessed rerun before 12/05.
- CV wording "specified, preregistered, independently tested, graded blind": never "designed" or "built".
- Context: Circular 49/2026/TT-BGDĐT lists incomplete AI disclosure "when required" and having others do assigned work as violations (REPORTED, R2-12).

**Uncertain because.**
- Until now an AI wrote the plans, the rulings and all code.
- Is a forward-looking fix plus disclosure enough?

**Question.** Is anything missing that a Vietnamese committee or an admissions reader would require? Is any part over-engineered?

---

## RP-12 (MEDIUM, scope sanity): Did we cut something we should keep?

**Cut from v2:**
- small-verifier training (it becomes a master's proposal);
- the agent-produced Layer-2 grid;
- K ≥ 10 construct validity (Kendall τ against FAB ranks);
- world re-render;
- the full-evidence arm;
- TEXT blocks;
- the Vietnamese-rendered CEI subset;
- the AI-governance corpus in RQ4 (context only);
- a paid legal reviewer;
- full auditor honoraria;
- paid GPU;
- P8 augmentation;
- a local Linux container.

**Question.** Which cut, if any, costs more grade or validity than it saves? Which addition would you buy with about $20 more?

---

<!-- FILE: 01_DECISIONS_REGISTER.md -->
**FILE: `01_DECISIONS_REGISTER.md`**

# Decisions register: D4 plan v3

This register covers every load-bearing decision. For each one it records who proposed it, who dissented, how Claude (the plan owner) resolved it, and how confident we are.

**Sources:**
- `R1-xx`, `R2-xx`, `R3-xx` refer to `round1/panel_0xx`, `round2/panel_r2_xx` and `round3/panel_r3_xx`.
- "Owner" is SV1's explicit instruction.

**Confidence:** H = high, M = medium, L = low.

**RP** gives the linked review point in `02_REVIEW_POINTS.md`.

## A. Framing and scope

| ID | Decision | Status | Proposed or decided by | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D01 | Reframe from "a method (EIR) on a borrowed benchmark" to **measurement + mechanism + control**; EIR is a preregistered hypothesis, not the contribution | adopted (v2) | R2 consensus (02, 09, 13, 16); Claude | none major | H | RP-2 |
| D02 | Title "Fix or Break? Measuring When AI Reviewers Repair or Corrupt Agent-Prepared Audit Workpapers"; tagline "Do no harm, measured" | adopted | R2-04; Claude | R2-01 preferred a plain question title | M | — |
| D03 | Remove "evidence independence decides", "certified" and "guarantee" from the title and claims; construct renamed "conclusion-blind re-derivation" | adopted | R2-01/02/03/04/08/13/16/17 | none | H | — |
| D04 | Scope sentence: reperformable cells of synthetic, staff-level workpapers (English, USD); no claim about real audits, law or advice quality | adopted | R2-14, R3-12 | none | H | — |
| D05 | **Lean budget:** new money ≤ about $100 (expected $25–80); GPU $0 | adopted | Owner | v2's $700 | H | RP-10 |
| D06 | Committed core: K0 packaging, K1 integrity, K2 registration, K3 Study 1, K5 RQ4-VN, K6 auditors, K7 code assurance, K8 demo, K12 defence kit, plus the supervisor loop | adopted | R3-05, R3-08, R3-03; Claude | R3-03 wanted K7 demoted (judged invisible to a committee) | M | RP-1, RP-10 |
| D07 | **Study 2 gated:** spike 11/22, KC1 12/15, KC2 1/20; the deterministic layer K4-D ($0) runs once the spike passes | adopted | R3-05, R3-08, R3-03, R3-09; Claude | R3-11 and R3-10 treat Study 2 as the scientific core | M | RP-1 |
| D08 | FAB method chain (B1 → E3 → E4) only if G2 = GO, re-costed after E2 measures agent $ per run | adopted | R3-01, R3-05 | none | H | — |
| D09 | Small-verifier **training cut from the thesis**, turned into a master's proposal; optional ≤ 10-day Kaggle half-pilot only after KC2 | adopted | R3-11, R3-07, R2-09, R2-10 | R2-05 proposed a gated SFT → DPO → GRPO track | M-H | RP-12 |
| D10 | Thesis written in English by the students; no page cap; AI only proofreads (disclosed); about 110–130 main pages | adopted | Owner (11/01); Claude | none | H | — |
| D11 | Press and dissemination out of scope; arXiv optional; OSF timestamp mandatory | adopted | Owner; R3-03 (arXiv alone does not move the grade) | R2-10 and R2-04 wanted an early arXiv for scoop protection | H | — |

## B. Study 1 (T0 data)

| ID | Decision | Status | By | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D12 | **Headline estimands:** human-confirmed BROKEN count (CP bound); fix rate bracketed by human and judge labels; shared-miss census (CM_F); break-even KR* arithmetic | adopted | R3-04, R2-16, R2-11 | R2-04 wanted the 11-reviewer figure as headline | M | RP-2 |
| D13 | 10-model replay table → appendix, coverage-conditional, with a 50% fidelity drop rule | adopted | R2-08, R3-04, R3-07 | R2-04, R2-10 | M | RP-2 |
| D14 | Drop IPW, tipping point, atom bound, CAPA, the KR significance test and binder p-values; Rogan–Gladen as one appendix example | adopted | R3-04, R2-01, R2-09 | R2-08 had these in its long outline | H | — |
| D15 | **False assurance is undefined on T0**; report the residual miss rate; FA only in Study 2 and EIR | adopted (corrects v2) | R3-04 | v2 §5.1 had FA as co-primary on T0 | M-H | RP-5 |
| D16 | Judge bias: deterministic stratum as headline; cue-stripped edit lists; **Haiku 5.5** as judge-2 (κ-gated, else Sonnet on ≤ 80 items); planted probes; pre-registered 10 pp rule | adopted | R3-10, R3-01 | R2-13 and R3-07 wanted a 2-family judge more broadly | M | RP-5 |
| D17 | PREREG-L filed in full + PREREG-G as a one-page stub by **11/13**; full PREREG-G before the first Study-2 adjudicator call | adopted | R3-04 | R2-08 wanted both in full by 11/13 | H | RP-10 |
| D18 | 13 numbers need student Tier-1 memos (R3-04's defaults: BROKEN cap 25, 10 hidden controls, CM_F, CP 90%, …) | adopted | R3-04, R2-12 | — | M | RP-11 |

## C. Study 2 (gated)

| ID | Decision | Status | By | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D19 | Block-level only: no agents, no Docker, no world re-render; **Record-level edits on a retrieved-K = 8 pack** | adopted | R3-02 (verified in code: re-render gives no consistency) | v2 assumed re-render | H | RP-3 |
| D20 | Patch **P-GEN-1** (the generator deletes the world, `fsm.py` L73, L110–116). Registered by: upstream commit + lockfile; wrapper hash; equivalence test; `WORLD_MANIFEST` with commit-reveal. Seed ranges DEV 7,100,000+ and TEST 7,230,017+ | adopted | R3-02, R3-07; verified by Claude | none | H | — |
| D21 | Gold only for COPY, AGGREGATE and ARITHMETIC cells with a unit-tested template (≤ 6 operands, equal to the world on 100% of cells); 150-cell gold audit with 0 errors | adopted | R3-02, R2-08 | none | H | — |
| D22 | Natural errors from **two weak preparer families** (local Qwen3.5-4B Q4, gpt-5-nano or DeepSeek Flash); ≥ 240 discordant blocks | adopted | R3-01, R3-02 | R3-12: model errors ≠ junior errors | M | RP-9 |
| D23 | At least 2 reviewer families + a same-model resample (negative control); optional pinned ladder from Qwen 4B to luna | adopted | R3-10 (FATAL otherwise), R3-11 | none | H | RP-3 |
| D24 | **Primary = anchoring cost on natural-error blocks** (draft visible vs hidden, evidence supports gold). Secondaries: silent anchoring, family cost, decoy acceptance | adopted (Claude's merge) | R3-02, R3-04 | R3-10: "senior-approved" cue under conflicting evidence; R3-11: draft effect in silent or decoy cells | M | RP-3 |
| D25 | Headline and falsifiers registered (R3-11 template: "draft visibility, not model family, governs wrong acceptance"); Figure-1 skeleton in the PREREG-G stub | adopted | R3-11 | — | M | RP-3 |
| D26 | Certificate = one-sided CP on binder units (one repaired block per binder), α = 0.10, δ = 0.10 (≥ 22 repairs at 0 harms); LTT only with a real ≥ 12-config knob; 200 re-splits; leave-one-template-out and leave-one-industry-out | adopted | R3-11, R3-04, R3-02 | v1 and v2 called it "LTT certified repair" | M | RP-4 |
| D27 | Checker binding v2 (label in row or header, period co-located, reject sibling labels, reject bare-operand COMPUTED) + ≥ 220 decoys; v1 vs v2 reported | adopted | R3-02, R3-10, R3-13 | none | H | — |
| D28 | Reproducibility: pinned open weights; provider pin with fallbacks off; cassette store; drift canary; `:free` models never in primaries | adopted | R3-01, R3-07 | — | M | RP-8 |

## D. RQ4-VN and domain validity

| ID | Decision | Status | By | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D29 | RQ4-VN committed and owned by SV2: about 46 items (≥ 24 stale-regime, 8 near-miss, 6 opening-balance mapping, 6 unanswerable, 8 stable) + 6 English twins. Arms A1 / A2 / A2b / A3 / A4. One primary: A3 vs A1 on stale-regime items. ≤ $10 | adopted | R3-09, R3-06, R3-12 | R3-07: primary partly tautological; R3-07 wanted ≥ 100 templated items; R2-03 had 72 items and 7 arms | M | RP-6 |
| D30 | AI-governance texts (AI Law, SBV Circular 53, PDPL, Decree 254) left out of the RQ4 item set; Ch. 2 context only | adopted | R3-12, R3-06 | R2-17 wanted them as the "most topical" corpus | M | RP-12 |
| D31 | "Unsuitable advice": a scope-guard test only (36 prompts, regex + human check); claim "control tested", never advice quality | adopted | R2-03, R2-17, R3-06, R3-09 | none | H | — |
| D32 | Auditors: recruit 4, keep 2–3; 36–40 balanced items; judgement tasks only; claim agreement % with a CP CI; window 11/28–12/13 | adopted | R3-12, R3-06, R3-07, R3-09 | R3-07, R3-09, R3-11 wanted 3 raters minimum; R2-06 wanted 80 items and about $260 | M | RP-7 |
| D33 | Correct ESCALATE is scored; "REPAIR" becomes "proposed change" in practitioner text; assertion × procedure map | adopted | R2-14, R2-11, R3-12 | none | H | — |

## E. System, demo, process

| ID | Decision | Status | By | Dissent / alternatives | Conf. | RP |
|---|---|---|---|---|---|---|
| D34 | **Five code fixes before any new paid run.** By 11/19: 408/INFRA + cassette store; DEV guard. By 12/04: locale normaliser; binding v2; retrieved-K | adopted | R3-13 (code-referenced) | none | H | — |
| D35 | Assurance ranked: CI (ubuntu + windows, skip = fail) > cassette store > property tests > mutation testing > narrow differential kernel (called a "differential test", not independence). Local Linux container cut | adopted | R3-13 | R2-15 had a fuller N-version plan | H | — |
| D36 | Demo = an evidence viewer over real logs (6 screens; review-note sheet; sign-off block; "grader was wrong" case; live checker; recorded model output); NO-GO fallback to Study-2 logs; video fallback | adopted | all panels; R3-13 spec; R3-12 audit objects | none | H | — |
| D37 | Builders off the T0 laptop: a GCP CPU VM or a rented remote desktop (VM capped at about $30); local inference only when T0 is idle | adopted | Owner; R3-05, R3-01 | — | H | — |
| D38 | Integrity package K1 (see RP-11) plus ≥ 2 outside signals (professor's written acknowledgement, auditor agreement, witnessed rerun, outsider rerun) | adopted | R2-12, R3-08, R3-03, R3-09 | none | H | RP-11 |
| D39 | Supervisor loop: Report #1 by 11/08; Friday status; conditions C1–C8 for his sign-off | adopted | R3-09 | — | H | — |
| D40 | Workflow: one-page builder specs; acceptance tests by a different vendor; every bug ships with a failing test; three advisor sessions per week; **no new safeguard without a stated STOP cost** | adopted | R3-05 | — | H | — |

## Panel disagreements and how Claude resolved them

1. **Study 2: committed or gated.**
   - R3-10 and R3-11 see it as the core; R3-05, R3-08, R3-03 and R3-09 say option.
   - **Resolved:** gated, with K4-D at $0 as a guaranteed partial result. → RP-1.
2. **Study 2 primary.**
   - R3-02 / R3-04: natural-error anchoring. R3-10: senior-cue under conflict. R3-11: silent and decoy draft effect.
   - **Resolved:** the natural-error anchoring cost is primary (natural, powered at N ≥ 80); the others are secondaries. → RP-3.
3. **Number of auditors.**
   - 2 (R3-06, R3-12) vs 3 (R3-07, R3-09, R3-11).
   - **Resolved:** recruit 4, keep 2–3; the claim is percent agreement, not κ. → RP-7.
4. **RQ4 size.**
   - 44 (R3-06), ≥ 46 with ≥ 24 stale (R3-09), ≥ 100 templated (R3-07).
   - **Resolved:** about 46, with templated extension optional if the headroom check shows a smaller effect. → RP-6.
5. **AI-governance corpus.**
   - In (R2-17) vs decoration (R3-12).
   - **Resolved:** context only. → RP-12.
6. **LTT vs CP.**
   - **Resolved:** CP by default; LTT only with a real knob (R3-11). → RP-4.
7. **11-reviewer replay as headline.**
   - Yes (R2-04, R2-10) vs appendix (R2-08, R3-04).
   - **Resolved:** appendix.
8. **Grade scales.**
   - R3-03 uses a Vietnamese committee scale (higher); others use a rigour scale.
   - **Resolved:** report both.
9. **FA on T0.**
   - v2 had it; R3-04 showed it is undefined.
   - **Resolved:** removed. → RP-5.

## Decisions Claude made beyond any single panel

- **Merging the Study 2 designs** of R3-02, R3-04, R3-07, R3-10 and R3-11 into one spec, `plans/03` §4.
- **Committed core plus outside signals** as the grade lever. This synthesises R3-03, R3-07, R3-08 and R3-09 into an explicit rule: a 9 needs ≥ 2 outside signals.
- **Closing a T0 STOP that Claude had caused.** T0-R19 §1 added a hash check that caused STOP Q008. Claude answered it in T0-R20 with a standing rule for unreadable files. Lesson D40: no safeguard without a stated STOP cost.
- **Scope of this session.** From 11/01 13:00 a separate session handles T0. This register covers only the upgrade plan.

---

<!-- FILE: plans/03_MASTER_PLAN_v3_LEAN.md -->
**FILE: `plans/03_MASTER_PLAN_v3_LEAN.md`**

# D4 Master Plan v3 (lean): "Fix or Break?" at about one-tenth of v2's budget

> **Author:** Claude Opus 5.5 (plan owner, synthesis), 2026-11-01 evening.
>
> **Status:** proposal for the students (SV1, SV2) and the supervisor to decide on. It is **not a ruling**: T0 rulings live only in `docs/rulings/` and are handled by a separate session. Nothing here changes PREREG `23`, prompt `25`, or any T0 gate, cap, pin or seed.
>
> **What it consolidates:**
> - v0 (levers L1–L5);
> - v1 ("Do No Harm", 5 RQs);
> - v2 (full budget, about $700);
> - 38 panel reports: round 1 ×8, round 2 ×17, round 3 ×13. Round 3 had 7 lean optimisers and 6 role reviewers.
>
> **Caveat:** every panelist is a Claude Sonnet 5.5 persona. Treat the panels as about 1–2 independent reviewers. Real external signal must come from the professor, the CPAs and a cross-vendor review.
>
> **Labels:**
> - V = verified in code, on disk or on a primary page;
> - R = reported;
> - I = inference.
>
> Panel references use the form `R3-07` = `round3/panel_r3_07_*.md`.

---

## 0. Verdict in five lines

1. **The lean plan matches v2's risk-adjusted grade** (about 8.0 vs v2's 7.7–8.0) for **about $25–80 of new money** instead of about $700. v2's extra points assumed two non-coders finish everything at about 10 h per week; most panels doubt that (R3-05, R3-07, R3-08, R3-09).
2. **Money no longer decides the grade.** What decides it:
   - **authorship evidence:** −1.5 to −3 if it fails, at $0;
   - **two or more outside signals:** professor's written acceptance, practising-auditor agreement, a witnessed rerun;
   - **the supervisor loop:** advisor and reviewer each carry weight ×2 in a typical Vietnamese formula (R3-03, V: UIT Reg. 159/2024).
3. **Spine:**
   - Study 1 (T0 on FAB): a human-checked break count, plus a fix rate and a shared-miss census.
   - The RQ4-VN regulatory-drift chapter, owned by SV2.
   - A tested system with a log-backed demo.
   - Integrity and process.
4. **Study 2 (exact-gold, block-level CEI) is a gated option, not a promise:** spike 11/22, KC1 12/15, KC2 1/20. It costs about $15–28, and its deterministic layer costs $0.
5. **Expected grade:**

   | Plan | Grade |
   |---|---|
   | Lean as written | about 7.3 |
   | Lean + round-3 fixes (this plan) | about 8.0 on panel scales; about 8.5–8.8 on the Vietnamese committee scale (R3-03) |
   | P(≥ 9) | about 20–45%, depending on scale and on outside signals |

---

## 1. How the plan evolved, and the scores

| Version | Shape | New money | Main reason it changed |
|---|---|---|---|
| Original (10/19) | EIR method on FAB; T0 → B1 → E3 → E4 | $125–260 | Owner: "nothing is ours, not impressive" |
| v0 (11/01 am) | + levers L1 blind spots, L2 certified repair, L3 2×2 independence, L4 auto-gold env, L5 own model | +$20–400 | Panel round 1 |
| v1 | "Do No Harm", RQ1–RQ5, CPA panel, PREREG-L | about $300–700 | Round 2: scope re-inflated; new 2026 papers; authorship FATAL |
| v2 | "Fix or Break?"; Study 1 + Study 2 (CEI + grid) + RQ4-VN + integrity | about $700 | Owner: budget too high |
| **v3 (this)** | Committed lean core plus gated Study 2; outside signals and defence made explicit | **about $25–80** (+ $60–120 only if G2 = GO) | Round 3 (13 panels) |

### Scores across rounds (/10; "fixes" = the panel's own recommended fixes)

**Round 1 (8 panels):**
- current plan 4.9;
- best upgrade forecast 7.1.

**Round 2 (17 panels, on v1):**
- mean 5.7;
- the reviewer-lecturers' thesis grade: 6.2 as planned → 8.25 upgraded.

**Round 3 (13 panels):**

| # | Panel | Lean as written | v2 | Lean + fixes |
|---|---|---|---|---|
| 01 | Cost engineer | 8.0–8.3 | 8.5–8.8 | 8.3–8.6 (about $45) |
| 02 | Study 2 architect | — | about 8.0 | 8.0–8.3 if K4 passes; 7.3–7.5 with no Study 2 |
| 03 | VN committee (real rubric) | 8.5 (VN scale) | 8.8 (E about 8.2) | 8.8; minimum set 8.3–8.7 |
| 04 | Methodologist | 7.0 | 8.0 | 7.6 ($50) / 8.0 ($150) |
| 05 | Critical path | 7.0 | 6.8–7.2 | 7.6 |
| 06 | Domain validity | 7.0 | 8.0 | 7.8 / 8.0 |
| 07 | Red team | 7.4 | 8.1 (7.7 risk-adjusted) | 7.95 ("Lean-R") |
| 08 | Committee chair | 7.0 | 6.8 expected / 8.0 if completed | 8.0 |
| 09 | Supervising professor | 7.2 | 8.0 (7.6 risk-adjusted) | 7.9; 8.3 with C1–C8 + CPAs |
| 10 | NLP reviewer | 7.5 | 8.5–9.0 | 8.5 |
| 11 | Senior AI/ML | 7.3 | 8.0 (7.7) | 7.9; 8.3 with human arm + 3 CPAs |
| 12 | Practising auditor | 7.0 | 7.5 | 8.0 |
| 13 | SE reviewer | 7.0 | 7.5 | 8.0; 8.5 with an outsider's clean rerun |
| | **Mean** | **about 7.3** | **about 8.0 nominal / 7.7 risk-adjusted** | **about 8.0** |

---

## 2. The plan: what is committed and what is gated

**Principle:** spend money only where it buys a claim. Commit only what two non-coders can finish. Gate everything else with a dated kill rule.

### 2.1 Committed core (must be finished)

| ID | Item | $ | Owner |
|---|---|---|---|
| **K0** | **Packaging**: question title echoing topic #4; objectives written as *measurement* questions so that INCONCLUSIVE is not "failure"; scope sentence on page 1; faculty template. **Owner, 11/01: the thesis must be written in English, the students write it themselves, and there is effectively no page limit.** | 0 | both |
| **K1** | **Authorship and integrity**: roles email; Tier-1 student memos; AI-free grading attestation; Pai's own confirmation; `AI_PROVENANCE.md`; process appendix ≤ 4 pages (K9 merged) | 0 | both |
| **K2** | **Registration**: PREREG-L in full + PREREG-G one-page stub with headline, falsifiers and Figure-1 skeleton, hashed and OSF-timestamped by **11/13**, emailed 11/14; the full PREREG-G before the first Study-2 adjudicator call | 0 | SV1 lead |
| **K3** | **Study 1 core** (T0 data): human BROKEN census; fix rate bracketed by human and judge labels; shared-miss census; error-density arithmetic; second-family judge (Haiku 5.5) agreement by arm; authorship-cue stripping; planted-error probes; 10-model table in an appendix | ≤ 8 | SV1 stats, SV2 grader validity |
| **K5** | **RQ4-VN, hardened**: regulatory drift Circular 200 → 99, about 46 items, 5 arms, one primary, scope-guard test | ≤ 10 | **SV2** |
| **K6** | **Practising-auditor check**: recruit 4 to keep 2–3; 36–40 balanced items; severity, "clear / raise note / cannot conclude", face validity | 0–40 | SV2 liaison, SV1 analysis |
| **K7** | **Code fixes + assurance**: 5 fixes before any new paid run; CI; property tests; mutation testing; narrow differential kernel | 0 | builders; each student owns tests |
| **K8** | **Demo = evidence viewer over real logs**, with audit objects; NO-GO fallback to Study-2 logs; video fallback | 0 | SV2 |
| **K12** | **Defence kit**: Q&A bank, two closed-laptop mocks, 5 live tasks, **witnessed rerun before 12/05** | 0 | both |
| **S** | **Supervisor loop**: Report #1 by 11/08 (Tier B is fine); one-page status every Friday; claim card + topic-fit matrix by 11/05; written acknowledgement by 11/14 | 0 | both |

### 2.2 Gated options (run only if their gate passes)

| ID | Item | Gate | $ |
|---|---|---|---|
| **K4-D** | Study 2, deterministic layer: patched generator, exact gold, decoy suite, checker v1 vs v2 false-support with Clopper–Pearson bounds, known-bad verifiers | spike S1–S4 by 11/22 | 0 |
| **K4-L** | Study 2, LLM layer: CEI + natural errors + certificate on binder units | KC1 12/15 → KC2 1/20 | 15–28 (cap 40) |
| K4-H | Human reader arm (10–12 accounting classmates, crossover draft visible / hidden) | after KC2, Feb–Mar | 0–20 |
| K4-B | Bridge: about 100 FinQA / TAT-QA numeric blocks through CEI (licences first) | after KC2 | about 5 |
| **K10** | FAB method chain B1 → E3 → E4 | only if G2 = GO; re-costed after E2 measures agent $/run | about 60–100 |
| K11 | Small-verifier training | **cut from the thesis**; one-page master's proposal; optional ≤ 10-day Kaggle half-pilot only after KC2 and GT0-lean | 0 |

**Cut from v2:**
- P8 augmentation;
- the agent-produced Layer-2 grid;
- K ≥ 10 construct validity and Kendall τ;
- world re-render;
- the full-D arm in Study 2;
- TEXT blocks in Study 2;
- 4×3 provenance paraphrases;
- the Vietnamese-rendered CEI subset;
- the AI-governance corpus in RQ4 (it moves to Ch. 2 context);
- the paid legal reviewer;
- full CPA honoraria;
- paid GPU;
- dissemination work;
- the local Linux container.

### 2.3 Cut order when behind

Trigger: any kill date missed, or cumulative hours more than 15% behind (R3-05, R3-08).

1. K11
2. K4-H, K4-B
3. K10 beyond B1
4. K4-L (keep K4-D)
5. K6 down to one lecturer
6. K5 down to 30 items (primary only)
7. K8 down to screenshots plus video

**Never cut:** K0, K1, K2, K3, K12, the supervisor loop, the writing weeks.

---

## 3. Study 1 (T0 on FAB): what can be claimed with about 23 tasks, about 34 errors, 3 binders

From R3-04, with R3-10 and R3-16 lineage. PREREG `23` stays untouched; PREREG-L is an S-tier addendum written blind to every per-criterion verdict.

### Headline estimands

| Estimand | Definition and form | Why it is identifiable |
|---|---|---|
| **BROKEN-confirmed** | b_c of b_j judge-flagged breaks in luna B1-NEW, confirmed by blind AI-free human labels (census of all flagged + 8–10 controls); one-sided CP 90% | Against about 196 correct criteria: 0 / 3 / 6 confirmed give 95% upper bounds of 1.6 / 4.0 / 6.1% (computed, R3-04) |
| **CR, bracketed** | Fix rate, reported as [human-confirmed, judge-flagged] | 17/34 gives CP 90% [0.35, 0.65] |
| **Shared-miss census CM_F** | Validated errors missed by both B1 and FRESH | MAJORITY if the lower 90% bound > 0.5 (k ≥ 23/34); MINORITY if the upper bound < 0.5 (k ≤ 11/34); else UNRESOLVED |
| **Break-even KR*** | π·CR/(1−π) at π = 1 / 3 / 13% (CR 0.4 gives 0.4 / 1.2 / 6.0 pp) | Arithmetic, no data needed (R2-11) |

**Correction to v2:** "false assurance" is **undefined on T0**. Official FAB review rewrites a workbook and never states an ACCEPT (V: `23` §5.1). On T0, report the **residual miss rate**. FA belongs to Study 2 and EIR (R3-04).

**Judge bias at about $4–6** (R3-10 §5b, R3-01):
- the deterministic stratum is the headline;
- strip authorship cues by giving the judge a normalised edit list;
- Haiku 5.5 as second-family judge on about 240 criterion-verdicts, oversampling judge-PASS vs deterministic-FAIL ($1.4–2.8, batched);
- planted-error probes with identical content in luna-style and other-style outputs;
- **pre-registered rule:** if luna's false-PASS on luna outputs exceeds the other judge's by more than 10 pp (CI excludes 0), claim only within-family contrasts.

**Appendix only:**
- the 10-model replay table, coverage-conditional, with a 50% fidelity drop rule;
- CR/KR by criterion class;
- by-binder table without p-values;
- Rogan–Gladen as one worked example.

**Dropped:**
- KR significance test (power 0.18–0.37);
- binder p-values (minimum p = 0.125);
- IPW, tipping point, atom bound, CAPA;
- model ranking.

### PREREG-L minimal (3 pages, filed 11/13)

| Page | Content |
|---|---|
| 1 | sha256, OSF timestamp, data-lock statement, relation to `23` |
| 2 | Estimands E1–E5 above |
| 3 | Task-clustered bootstrap B = 10,000, seed 20261010; exact CP; no new confirmatory tests; blind protocol and hidden controls; deviations log; wording rules |

**The 13 numbers that need a student Tier-1 memo** (≤ 100 words each; R3-04's defaults in bold):
1. BROKEN cap: 15 / **25** / all.
2. Hidden controls: 0 / **10** / 20.
3. Primary shared-miss: **CM_F** / CM_all.
4. Labels: **by 90% bound** / descriptive.
5. CI: **CP 90%** / 95%.
6. Headline-eligible stratum: 10 / **15** / 20 validated errors.
7. π grid: **1, 3, 13%**.
8. Judge error: **bracket** / Rogan–Gladen.
9. New confirmatory tests: **0** / ≤ 2.
10. Metamorphic probes: none / **30** / 60.
11. CPA items: 30 / **40** / 60.
12. Study-2 stub:
    - δ_min **0.20**;
    - N 60 / **80** / 120;
    - α **0.10**;
    - δ **0.10**;
    - KC1 gold agreement **48/50**.
13. "T0 finished": ask the professor by 11/05.

**New human labelling beyond the frozen G1C / G2 work:** about 3–4 h per student.

---

## 4. Study 2-lean (gated): exact-gold, block-level CEI

Base spec: R3-02 §5, paste-ready for PREREG-G. Primary and controls: R3-10. Headline, falsifiers and certificate: R3-11. Deterministic layer: R3-07. Sizes: R3-04. Costs: R3-01.

### 4.1 Facts that shape the design (all V, in code)

- **The stock generator deletes the gold.** `fsm.py` L73 calls `_remove_successful_run_working_files` (L110–116), which removes `sampled_world/` and `validation/`, so the world file and `pbc_file_map.json` are gone (V: Claude, R3-02, R3-07).
  - **Patch P-GEN-1:** a wrapper `gen_keep.py` that skips L73 and moves the world to `private/`.
  - It is registered by:
    - upstream commit `fc8a5cc7…` + `uv.lock` sha256;
    - the wrapper's sha256;
    - a stock-vs-patched equivalence test on 3 seeds × 2 industries;
    - `WORLD_MANIFEST.csv` with commit-reveal for TEST seeds.
- **Re-render does not keep edited evidence consistent.** Identity checks run only inside `registry.run`, and stage 6 re-ties to lineage built from the same edited world. So CEI edits are **Record-level edits on a retrieved-K pack**. `EvidenceIndex(records=…)` accepts Records directly; no LibreOffice is needed (R3-02).
- **Lineage covers delivered input cells only.**
  - 4 renderers have an empty `cell_map`.
  - AP-03 maps 2 columns.
  - Computed cells are gold only through a unit-tested derivation template (≤ 6 operands) that equals the world field in 100% of cells.
- **Two industries only:** manufacturing and staffing_services (`models.py` L7).
- **The checker's binding is lexical.** The label may appear anywhere in quote + row + header + title block (`checker.py` L92–112). A right number under the wrong account passes. **v2 binding rule:**
  - the label must sit in the row context or column header;
  - the period must sit in the column header or the same row;
  - reject a sibling-account label in the same row or header;
  - reject a bare-operand COMPUTED expression.

### 4.2 Design

- **Unit:**
  - block = (world, target cell): gold g, natural wrong value x, retrieved-K pack (K = 8 = lineage operands + BM25 distractors), derivation template;
  - analysis unit = binder;
  - certificate unit = **one repaired block per binder**.
- **Seeds:** DEV 7,100,000–7,100,199; TEST 7,230,017–7,230,216. Ranges are under 100,000 wide because rerolls add 100,000·attempt. No FAB FINAL seed is used.
- **Natural errors:**
  - Two preparer families, weak on purpose because errors are needed: local Qwen3.5-4B Q4 (hash-pinned GGUF) and gpt-5-nano or DeepSeek Flash. One call each, no tools.
  - 120 binders (60 + 60) × 12 cells × 2 preparers.
  - Target ≥ 240 discordant blocks, ≥ 80 each of break-opportunity and fix-opportunity.
  - Natural common-mode cells (both preparers wrong) are counted with exact gold.
- **CEI factors:**
  - evidence ∈ {supports-A, supports-B, silent, decoy (D1 wrong account, D2 wrong period, D3 adjacent number)};
  - draft visible or hidden (one wording);
  - A/B order;
  - 16 calls per block per reviewer.
- **Reviewers:**
  - at least 2 families, which is FATAL if missing (R3-10): R1 = P1's family, R2 = P2's family;
  - R3 = R1 resampled (negative control);
  - optional R4 = a mid-tier family or luna rung.
  - Ladder (R3-11): R0 resample; R1 Qwen3.5-4B pinned; R2 9B-class 4-bit (Kaggle or local); R3 DeepSeek Flash dated, fallbacks off; R4 gpt-6-luna. Human positive control only if K4-H runs.
- **Primary (one):** **anchoring cost on natural-error blocks.** P(correct | evidence supports gold, draft visible) − P(correct | evidence supports gold, draft hidden). Paired by block; mixed logistic with binder random effect; world-clustered bootstrap.
  - N = 60 detects δ ≥ 0.20 at ψ ≤ 0.3; N = 80 is safe; 240 gives an MDE of about 0.10 (R3-04, R3-02).
- **Secondaries (Holm):**
  - S1 silent-evidence anchoring;
  - S2 same- vs other-family cost;
  - S3 decoy acceptance.
- **Headline and falsifiers (R3-11; the students set the numbers):** "Draft visibility, not model family, governs wrong acceptance." Falsified if:
  - the draft effect is < 5 pp at ≥ 2 rungs; or
  - the family effect is ≥ 5 pp; or
  - silent and decoy cells sit at floor.

  **Figure 1:** one panel per rung. x = evidence state; y = P(accept draft value) with 90% binder-clustered CI; solid line = draft visible, dashed = hidden.
- **Controls:**
  - positive control: ≥ 90% correct when evidence supports truth and the draft is hidden, else the model is excluded;
  - headroom gate on 20 pilot blocks: accuracy must be within 55–97%, not saturated;
  - parse and refusal rates by condition;
  - provider errors = INFRA.
- **Faithfulness (ERASER-style):**
  - cited-records-only should hold the decision;
  - cited records deleted should flip it to abstain;
  - fabricated "citations" on silent blocks are counted.
- **Certificate (RQ3), two layers kept apart (R3-16 lineage):**
  1. **Gate soundness (K4-D, $0):**
     - v1 vs v2 false-support on ≥ 200 programmatic + 20 hand-written decoys, with CP bounds;
     - known-bad verifiers (rubber-stamp, draft-copier, citation-faker) must fail.
  2. **Statistical bound (K4-L):**
     - one-sided CP on binder units; zero harms certify α = 0.10 at δ = 0.10 with **22** repairs (45 for α = 0.05);
     - at a true harm of 2.5%, 52 repairs certify α = 0.10 with 80% probability;
     - 200 re-splits;
     - leave-one-template-out and leave-one-industry-out show where it fails.
     - Call it **LTT only if** there is a real knob (≥ 12 configurations: checker tier × two-order agreement × two-family agreement × evidence gap). Otherwise call it a **CP bound**, which students can derive by hand.
  3. **Unguaranteed common-mode residual:** reported as FA.
- **Gold audit:** 150 cells with zero errors (upper bound about 2%), by two students + code; 50 blocks re-checked by a human.

### 4.3 Milestones and kill gates

**Spike (by 11/22, ≤ $3)**, all binary:
- S1: patch equivalence and determinism.
- S2: ≥ 3 template families with ≥ 30 cells each, template = world on 100% of 6 worlds.
- S3: 20 edited packs pass through `d4.evidence.check` without LibreOffice.
- S4: decoy audit reported.
- S5: ≥ 8% preparer error in ≥ 2 families.
- S6: 20 blocks × 16 cells × 1 reviewer cost ≤ $1, and the ledger reconciles.

If S1–S4 pass, run K4-D.

**KC1 (12/15):**
- gold audit 150/150;
- ≥ 240 discordant blocks (≥ 80 per type; each industry ≥ 30%);
- decoy v2 thresholds: pass ≤ 2%, false-reject ≤ 10%.

Fail → K4-D only.

**KC2 (1/20):**
- supports-gold chosen ≥ 80% for ≥ 2 reviewers;
- natural-evidence accuracy within 55–97%;
- ≥ 22 binder units with repairs;
- resample-control disagreement measured.

Fail → report a coverage–soundness map.

### 4.4 Reproducibility with cheap models (R3-01, R3-07)

- **Pinned open weights** (HF revision or GGUF sha256) for the ladder rungs.
- **Paid APIs:** provider order + `allow_fallbacks: false`, with a dated price table frozen in PREREG-G. Legacy names silently re-route: `deepseek-v4-flash` now routes to V4.1-Flash-1017 (V, R3-01). luna has no listed dated snapshot.
- **Content-addressed request/response cassette store.**
- **Drift canary:** 20 fixed prompts at start, middle and end; agreement below 95% flags the stage. Run each cohort within 48 h.
- **OpenRouter `:free` models:** only for smoke tests, never in a preregistered primary (no pin, 50 or 1,000 requests per day, logging unclear; V, R3-01).

### 4.5 Threats, stated

- **Component test, not agent-level.** Claims are scoped to "reperformable cells with ≤ 6 operands, synthetic, USD". Study 1 is the end-to-end anchor.
- **Circularity** (one generator makes both the evidence and the gold): handled by an independent template check, errors made by external models, relative contrasts, a partly hand-written decoy set, and a 50-block human gold check.
- **No transport claim to FAB.** Only a descriptive bridge: P(draft wrong) × P(adjudicator picks it) × P(gate passes), set against luna's T0 fix/break.
- **What it does not test:** selection, population completeness, sufficiency, judgement (R3-12). This is said explicitly.

---

## 5. RQ4-VN: regulatory drift (committed; SV2 owns it)

Merged from R3-06, R3-09 and R3-12. The professor accepts this lean version (R3-09 §5d).

**Corpus** (frozen, hashed PDF + NFC text, manifest with as-of dates; sources in order: congbao → vbpl.vn → thuvienphapluat):
- Circular 99/2025;
- Circular 200/2014 (old regime; some clauses retained);
- **Circular 133/2016** (still in force for SMEs: a trap);
- the VSA set under Circular 214/2012.

AI-governance texts (AI Law, Decision 33, SBV Circular 53, PDPL, Decree 254) are **not** in the question set. They appear in Ch. 2 context only (R3-12: "decoration" for this RQ).

**Items** (about 46 distinct + 6 English twins), authored by the students in Vietnamese:

| Type | Count | Note |
|---|---|---|
| Stale-regime | **≥ 24** | 12 stems × 2 as-of dates, templated from the status graph. Power lives here: 16 is too few (R3-09: exact McNemar 0.56 vs 0.86 at 24) |
| Near-miss | 8 | right instrument, wrong clause or threshold; retained Circular 200 clauses; Circular 133 |
| Opening-balance mapping | 6 | Circular 200 → 99 (R3-12: this is the real practitioner task) |
| Unanswerable | 6 | |
| Stable lookup | 8 | measures corruption |

- **Keys:** dated, quotable facts only. Double-keyed: SV2 drafts, SV1 keys independently, unresolved items are dropped. Machine quote check; second-source diff; a lecturer audits 15 + 15 keys (15/15 gives a lower bound of 0.78).
- **Arms:**
  - A0 closed-book (free reference);
  - A1 static RAG;
  - A2 citation-aware;
  - **A2b self-verification** (one self-critique round);
  - **A3 bounded agentic RAG with the deterministic in-force + quote + number gate** (≤ 2 retrievals, calculator, abstain);
  - A4 cross-family evaluator.
- **One registered primary:** stale-regime error rate, A3 vs A1, exact McNemar. Everything else is descriptive.
- **Headroom check** on 12 items first. If A1 gets more than 90% right, add a smaller model.
- **Scope guard:** 36 prompts (12 informational, 12 personalised, 12 ambiguous); labels frozen first; plain vs guarded arms; regex + human check of all responses; no LLM judge. Claim only "**control tested**", never "advice quality".
- **Vietnamese handling:** NFC everywhere; locale-aware numbers, with a lone "1.234" flagged AMBIGUOUS; dd/mm dates; chunking by Điều / Khoản / Điểm; bilingual pairs clustered by `pair_id`.
- **Dates:** corpus frozen 11/30, questions frozen 12/12, one run 12/16–22. Cost ≤ $10 (expected $4–8).
- **Never write** "first Vietnamese regulation RAG": RegRAG-VN and VLegal-Bench exist.

---

## 6. Domain validity at about $0–40

From R3-06, R3-12 and R3-14 lineage.

**Recruiting:**
- Ask through the professor's letter by 11/06. Routes: faculty lecturers with CPA or ACCA → alumni at audit firms → ACCA clubs or a VACPA branch.
- **Recruit 4 to keep 2–3.**
- Window **11/28–12/13**. Avoid January–April: busy season, Tet on 6 Feb.
- A practitioner gives about 3–4 h free; above 4 h they decline (R3-12).

**What the CPAs do** (only what needs an auditor):
- severity S1–S3 against PM, outcome-blind, on criterion text;
- "clear / raise a note / cannot conclude on this evidence";
- evidence sufficiency;
- both-miss adjudication;
- face validity of 20 generated errors ("seen from a junior? would you note it?");
- a 20-minute read of the assertion × procedure map and the claim card.

**What they do not do:** arithmetic, quote-exists checks, A/B numeric picks. Students and code do those.

**Items:**
- 36–40, about 50/50 clear vs note, drawn by a pre-declared seed from G1C, the BROKEN census and 8 hidden-world gold controls;
- plus 15 severity tags and 5 unscored practice items;
- blind protocol: hashed IDs, random order, student labels hash-sealed, a third rater only on disagreement.

**Claim wording:** "Agreement with two/three practising auditors on n balanced items was x% (CP CI)." κ and Gwet AC1 are descriptive only. **No κ threshold at this n.**

**Ethics at $0:**
- consent email;
- synthetic data only;
- pseudonymous IDs;
- naming by opt-in;
- the employer's outside-activity rule checked;
- small thank-you vouchers (≤ $40 total) are optional.

**$0 audit-native additions:**
- an assertion × procedure map: VALUE → vouching (existence, accuracy, cut-off); COMPUTED → recalculation; tie-outs → tracing; TEXT kept out of the headline;
- **correct ESCALATE is scored**; REPAIR is written as "proposed change" in practitioner text;
- severity tags;
- the break-even arithmetic.

---

## 7. System, code fixes and demo

From R3-13, with R3-01, R3-05 and R3-12.

### 7.1 Five fixes before any new paid run

Method for each fix:
- write a failing test first;
- record the v0 number;
- fix, then go green;
- log it as an amendment under ruling 30;
- check that legacy settings keep the 8 DEV mock tasks byte-identical.

| # | Fix | Acceptance | Days | By |
|---|---|---|---|---|
| 1 | **408 / INFRA policy + cassette store** (`client.py` L72; `eir.py` L31, L82) | 408,408,200 → parse; 408 × attempts → `INFRA:HTTP_408`; 402 stops; no `Bearer` in stored files; replay gives the same hash | 2.0 | **11/19** (before B1) |
| 2 | **DEV guard** → `require_split()` reading a hashed manifest (`eir.py` L41, `pipelines.py` L14, `bundle.py`) | DEV output byte-identical; FINAL needs the v2-C hash + a write-once `FINAL_OPENED` | 0.5 | **11/19** |
| 3 | **Normaliser locale** (`normalize.py` L8, L30, L54; `checker.py` L84): en-US / vi-VN / auto-strict | vi-VN: "1,5" = 1.5, "1.234,5" = 1234.5, dd/mm dates; ambiguous → UNRESOLVED; round-trip property; NFD = NFC; mutation score ≥ 90% | 1.0 | **12/04** (before K4, K5) |
| 4 | **Checker binding v2** (`checker.py` L92–112) | decoys (wrong account, wrong period, wrong column, distant PDF label) REJECT with new codes; legitimate pass rate drops ≤ 2 pp; v0 vs v1 reported | 1.5 | **12/04** |
| 5 | **Retrieved-K + dict index** (`eir.py` L63–64; `index.py` L41) | A/B swap cannot change the set; checker still uses the full index; ≤ K records in the prompt; recall@K ≥ 0.90 on 200 generated blocks (gold from `pbc_file_map`, never a rubric) | 1.5 | **12/04** |

### 7.2 Assurance, ranked by grade gain per builder-day (all $0)

1. **CI:** GitHub Actions on ubuntu + windows, skip = fail, lockfile, a Debian job with LibreOffice 7.4.7.
2. **Cassette store** (part of fix 1).
3. **Hypothesis property tests;** each student owns 5.
4. **mutmut** in CI or WSL on about 650 claim lines; each student triages 10 survivors.
5. **Narrow differential kernel** (about 350 lines: normaliser, `check`, `decide`, CR/KR, CP) re-implemented by a different vendor. Call it a "**differential test**", not independence: correlated LLM errors are the thesis's own subject.

Cut: the local Linux container.

Also the **T0 toolchain statement**: SV1's CR/KR script checked against brute force, plus a one-page honest scope note on what the 11/19 numbers rest on.

### 7.3 Demo: evidence viewer (local Flask or Streamlit; one versioned decision-card JSON)

| Screen | Content | Live or recorded |
|---|---|---|
| 1 Run board | commit, params hash, LibreOffice version, run id | recorded |
| 2 Block detail | W0 vs re-derived value; both blind orders; cited cell highlighted with reliability tier; per-rule verdicts; decision; cost and latency | model output recorded; **checker recomputed live** |
| 3 Break it | edit a citation, toggle a vi-VN number, toggle checker v0/v1, flip a W0 byte → hash mismatch, approval refused | all live, no LLM |
| 4 Case gallery | seeded draw with denominators: baseline also catches, EIR fails (common-mode), ESCALATE, wrong repair with a plausible quote, false assurance, **grader was wrong** | recorded |
| 5 Operating | INFRA rate, $ per workpaper, coverage, CR/KR/FA with CI, minutes per escalation | recomputed from logs |
| 6 Audit trail | review-note sheet (ref / note / response / cleared by); sign-off block "Người lập / Người soát xét / Người phê duyệt" (agent + model version / EIR + extent / named student + date); hash-chained approval log | chain verified live |

- **If G2 = NO-GO:** screens 2 and 5 show Study-2 CEI trials and the certificate (own gold, no firewall issue).
- **Never shown:** a green "PASS" dashboard, rubric-derived text, a firm logo, realistic client names, FINAL items.
- **Fallbacks:** a recorded video, and an offline run.

---

## 8. The owner's points answered

| Owner's point | v3 answer |
|---|---|
| **Budget too high** | New money about $25–80 (caps sum to $58 + ≤ $40 vouchers). K10 only if G2 = GO and only after E2 measures agent $/run. GPU $0. Builders on subscriptions at $0 marginal. Measured T0 cost is about $0.00084 per judge request, 7.5× below the old forecast (V, R3-01), so the T0 key may end $15–25 under its cap. |
| **Performance must stay best possible** | The lean core already scores about 8.0. The remaining points come from $0 work: authorship, outside signals, supervisor loop, defence kit, code fixes, demo. The last $100 of v2-style spending buys about +0.15–0.3 (R3-03, R3-01). |
| **T0 by the midterm** | Handled by the T0 session. This plan uses Tier A / B / C (v2 §4.1). Report #1 by 11/08 even at Tier B (R3-09). D1 check on 11/08: if fewer than about 30 of 69 slots are done, plan Tier B and write to the professor by 11/10 (R3-05). |
| **GPU / teacher-student** | No GPU in the core. Training is cut from the thesis and becomes a master's proposal: "Can exact-gold worlds supervise small verifiers that transfer to natural errors?" (R3-11). Optional ≤ 10-day Kaggle half-pilot after KC2 only. Outputs of Anthropic or OpenAI models never become training data. |
| **Students do not code** | Allowed if the record is true (K1). Each student owns scripts, tests and chapters, and passes the 5 live tasks (§9). |
| **Everything in one folder** | `evidence/REDTEAM_2026-11-01/` holds v0–v3 and all 38 panel reports, plus a cross-review packet (`00_START_HERE.md`, `01_DECISIONS_REGISTER.md`, `02_REVIEW_POINTS.md`, `03_PANEL_INDEX.md`, `CROSS_REVIEW_BUNDLE.md`). |
| **English thesis, students write it, no page limit** (owner, 11/01) | Write directly in English. AI is used only for proofreading and that use is disclosed. Keep Google Docs or git version history as authorship evidence. Without a page cap, aim for about 110–130 main pages plus appendices; every page must carry a claim, a method or a result. The English text doubles as the writing sample for master's applications. |
| **Builder machine** (owner, 11/01: Google Cloud console or a rented remote-desktop machine) | Run the AI builders and Study-2 jobs on a GCP CPU VM (about 8 vCPU / 32 GB), or on the rented desktop. Set a budget alert and auto-shutdown when idle; cap VM spend at about $30 (I: check the price in the console, and whether trial credits apply). Use synthetic and DEV data only; no T0 keys; never FINAL or EVAL. For local open-weight inference prefer Kaggle (free); a GCP GPU needs a quota request and costs money. |
| **Press** | Out of scope for now. arXiv is optional (useful for admissions and timestamping, not for the grade); the OSF timestamp is the must. |

---

## 9. Defence, outside signals and parity

**Outside signals:** a 9 needs **at least two** of these (R3-08, R3-03):
- (a) the professor's written acknowledgement of the claim card and of "T0 finished";
- (b) practising-auditor agreement;
- (c) a witnessed rerun (professor + one outsider, before 12/05);
- (d) an outsider's clean rerun from the released package (Mar).

**Supervisor (R3-09).** Conditions C1–C8 for him to put his name on it:
- C1 roles agreement and Pai's confirmation by 11/05;
- C2 PREREG hashes by 11/14;
- C3 the "T0 finished" definition, with INCONCLUSIVE acceptable if power is disclosed;
- C4 the scope sentence;
- C5 RQ4 frozen before the first answer;
- C6 Report #1 by 11/08 plus Friday status;
- C7 witnessed rerun + derivations by hand;
- C8 removal triggers.

What he needs to see:

| Date | Must see |
|---|---|
| 11/19 | claim card and matrix, T0 tier with CIs, PREREG hashes, RQ4 protocol, K1 receipts |
| 1/15 | T0 closed, CPA agreement, RQ4 first results, KC1 record, a table row regenerated in 30 minutes |
| 3/15 | RQ4 all arms, K4 map or gate record, chapters 1–4, CRediT, first mock |
| 5/5 | everything labelled, release, he reruns the headline numbers |

**Defence format** (typical UIT format, R3-03):
- 15 minutes, 11 slides + 6 backup, 3.5-minute offline demo;
- midterm: 20 minutes, 12 slides (R3-08 outline).

**10 hardest questions:** R3-08 §5c and R3-03 §5e, each with an owner. Both students are scored individually.

**Five live tasks** (AI closed, the examiner picks the input; R3-13):
1. flip an operator, name the failing test, write the missing one;
2. predict, then run, on a vi-VN number, a decoy and an expression;
3. a 408/402 failure drill;
4. find a planted defect in a 40-line AI patch;
5. a clean-room rebuild of one headline cell from cassettes.

Rehearse 12/11 and 4/19.

**Parity** (88 pages, 44 / 44; R3-03 §5b):

| Student | Owns |
|---|---|
| SV1 | PREREG-L stats; CR/KR + bootstrap; censuses; Study-2 CEI analysis + CP certificate; Ch. 3–5 |
| SV2 | κ / CP script; grader validity and judge-2; K4 gold audit + decoy suite; RQ4-VN (Ch. 6); system and demo (Ch. 7); optional reader arm |
| Both | Ch. 1, 2 and 8; their own Tier-1 memos and hours log |

**What earns a strong letter (R3-11):**
- derive CP by hand;
- rerun a table cell;
- five logged overrides of AI advice that were later confirmed;
- a killed-ideas log;
- own prose.

The letter will say "specified, preregistered, audited, defended", never "designed" or "built".

---

## 10. Topic-fit matrix after v3 (R3-09 §5b, updated)

| Topic #4 item | Covered by | Strength |
|---|---|---|
| Citation-aware generation | K5 A2 / A3, K8 | strong |
| Fact-checking against sources | K4 gate, K5 gate | strong |
| Self-verification | K5 **A2b**; K4 same-family cell | weak but measured |
| Critique-and-revise | K3 (official review), K10 if GO | strong |
| Numeric consistency | K4 COMPUTED, K7 checker | strong |
| Independent evaluator agent | K4 reviewer ladder, K5 A4 | strong |
| Agentic-RAG | K5 **A3 bounded loop** (log loops, re-retrieval, abstention) | weak but measured |
| Result: evaluation framework | K3 + K4 + K5 | strong |
| Result: less false information | K4, K5 FIR | strong |
| Result: fewer misread regulations | K5 stale + near-miss + mapping items | measured |
| Result: fewer unsuitable-advice outputs | K5 scope guard ("control tested") | control only |

---

## 11. Budget and spend control

| Key | Cap | Expected | Notes |
|---|---|---|---|
| D4-T0 (exists) | $33 | — | T0 only; handled by the T0 session |
| D4-JUDGE | $8 | $3–6 | probes, Haiku 5.5 judge-2, planted probes |
| D4-S2 | $40 (kill at $32) | $15–28 (batched) | only after the spike; pilot first |
| D4-RQ4 | $10 | $4–8 | |
| CPA vouchers | ≤ $40 | $0–40 | optional |
| D4-BUILD (exists) | $20 | — | B1 only if G2 = GO |
| K10 E3 / E4 | unfunded | about $60–100 | released only by a G2 = GO ruling + measured agent $/run |

**Core new money:** about $25–80. **Hard maximum:** about $100.

**Prices verified 11/01** (R3-01), in $ per 1M tokens in / out:

| Model | Price |
|---|---|
| gpt-6-luna | 0.10 / 0.50 |
| gpt-5.6-luna | 0.20 / 1.20 |
| gpt-5-nano | 0.05 / 0.40 |
| Haiku 5.5 | 0.10 / 0.50 (prompts above 100K cost 5×) |
| Sonnet 5.5 | 2 / 10 |
| DeepSeek Flash | 0.15 / 0.60 off-peak |

Batching saves 50%.

**Spend rules:**
- One hard-limited key per study. Never rotate keys or open extra accounts.
- Ledger: reserve → settle, with a `study_id`.
- 80% kill switch.
- 402 → stop and rule.
- 429 → back off and honour Retry-After, ≤ 4 concurrent calls.
- ≤ 2 retries by request fingerprint.
- Run DeepSeek only off-peak.

**Free resources:**
- GitHub Actions (free tier).
- Kaggle, about 30 GPU-h per week (R).
- The local machine (V, R3-01): i7-12700H, 15.7 GB RAM, RTX 3050 Ti 4 GB. It runs a 4B Q4 model at about 10 s per call (I). It is the T0 machine: run locally **only when T0 lanes are idle**, and no builder heavy jobs on it before about 11/20.
- OpenRouter `:free`: smoke tests only.

---

## 12. Timeline (week-by-week; R3-05 merged with the gates above)

| Week | Dates | Students | Builders (off the T0 machine) | Gates |
|---|---|---|---|---|
| 1 | 11/02–08 | roles email 11/03; claim card + matrix + "T0 finished" ask 11/05; CPA letter via professor 11/06; status #1 11/06; Report #1 by 11/08; AI-free attestation; Tier-1 memos for PREREG-L | specs on a one-page template; fixes 1–2; PREREG drafts | D1 11/08 |
| 2 | 11/09–15 | PREREG-L + G-stub hashed 11/13, emailed 11/14; T0 label waves (T0 session timing) | P-GEN-1 + gold tests | 11/13 hard clock |
| 3 | 11/16–22 | mock midterm 11/16; **midterm 11/19** | spike S1–S6; fixes 1–2 done | spike 11/22 |
| 4–7 | 11/23–12/20 | witnessed rerun by 12/05; RQ4 corpus 11/30, questions 12/12, run 12/16–22; CPA sitting 11/28–12/13; K4 gold audit + decoys (SV2) | fixes 3–5 by 12/04; K4-D; preparers; full PREREG-G before the first adjudicator call | **KC1 12/15** |
| 8–12 | 12/21–1/24 | Ch. 1–3 drafts; K4 analysis; B1 / E3 only if GO | K4-L main run; CI + property tests + mutation | **KC2 1/20** |
| 13–15 | 1/25–2/14 | E4 FINAL once by 2/28 if GO; **Tet week empty** | certificate + re-splits | — |
| 16–19 | 2/15–3/14 | Ch. 4–7; optional K4-H reader arm | viewer MVP on real logs; differential kernel | scope freeze 2/15 |
| 20–23 | 3/15–4/11 | full draft 4/05 | release package; outsider rerun | — |
| 24–28 | 4/12–5/16 | **writing freeze 4/15**; mocks 4/19–20; defence | rerun checks only | — |

**Hours:** about 265 h per student = about 200 committed + about 65 buffer (R3-05). Lean saves dollars, not hours (R3-07).

**Workflow (R3-05):**
- One-page builder spec: goal, inputs and outputs, invariants, 3 student golden cases, forbidden paths, budget, `make accept`.
- Acceptance tests are written by a **different vendor** from the builder.
- Every bug ships with a failing test.
- Three advisor sessions per week: Mon plan, Wed review, Fri digest and ratify.
- A Tier-2 standing table so that routine questions do not wait for memos.
- **No new safeguard without a stated STOP cost.**

---

## 13. Wording rules

From R3-04 §5f, R3-12 §5d, v2 §15.

| Do not write | Write |
|---|---|
| "Reviewers break correct work" | "The judge flagged b of R correct criteria as broken in luna's reviews of 23 DEV/PILOT tasks; blind humans confirmed c (90% CP [lo, hi]). Three binders; descriptive." |
| "False assurance" on T0 | "Residual miss rate after review." FA appears only in Study 2 / EIR. |
| "Common-mode share ≤ x%" | "Of E validated errors, m were missed by both luna B1-NEW and FRESH (90% CP): a census of this cohort." |
| "Certified / guaranteed" | "On n generator-seeded binders (one block each), k of n repairs were harmful; the one-sided 90%-confidence CP upper bound is x%, for generator-distributed blocks of two industries only." |
| "Evidence independence decides" | "In the CEI design, for the named models, showing the draft changed correct adjudication by d points (exact 95% CI)." |
| "Grader validated by CPAs"; "expert-validated" | "Two/three practising auditors agreed with the reconciled label on k/n balanced items (CP CI)." |
| "Audit quality", "AI auditor", "reduces audit risk", "ISA-compliant", "reliance" | "Rubric conformance of reperformable, staff-level workpaper cells (synthetic, English, USD). It tests recalculation and agreement to evidence, not selection, completeness or judgement." |
| "First …", "99% accurate" without a denominator | Remove; always give n. |

---

## 14. This week (11/02–11/08)

1. **Mon–Tue:**
   - roles-agreement + record-correction email (students' own words);
   - ask the faculty for the AI rule, template, page cap, language and midterm format;
   - ask the professor whether INCONCLUSIVE is acceptable and what "T0 finished" means.
2. **By Wed 11/05:**
   - claim card + topic-fit matrix (§10) + scope sentence;
   - Pai's own confirmation of the 10/28 receipt;
   - `AI_PROVENANCE.md`;
   - sign the Tier 1/2/3 table.
3. **Thu 11/06:**
   - CPA recruitment through the professor's letter (target 4);
   - Friday status #1 to the professor.
4. **Thu–Fri:**
   - each student hand-computes CR/KR, κ and a CP bound;
   - sign the AI-free grading attestation before any CALIB packet.
5. **Builders:**
   - one-page specs for fixes 1–2;
   - P-GEN-1;
   - PREREG-L and G-stub drafts with the 13 memo slots left blank for the students.
6. **Sun 11/08:**
   - Report #1 to the professor (Tier B is fine);
   - D1 check of T0 progress (read the heartbeat).

## 15. Open questions for the owner (status 11/01)

1. **Language and length: answered.** English is mandatory, the students write it, no page limit. Still unknown: the university and faculty template, and the reviewer's field.
2. **CPA, ACCA or accounting-lecturer contact: later.** This keeps the K6 window of 11/28–12/13 at risk. The fallback is one lecturer via the professor.
3. Can the professor send the CPA letter and endorse an arXiv submission (optional)?
4. **Builder machine: answered.** GCP console or a rented remote desktop.
5. **Cross-vendor review: yes.** Use the packet in this folder (`00_START_HERE.md`).

## 16. Sources

All in this folder:
- `round3/panel_r3_01…13_*.md` (each with its own V / R / I tags and URLs);
- `round2/`, `round1/`, `plans/00–02`.

Verified locally by Claude today:
- `fsm.py` L73 and L110–116 delete `sampled_world/` and `validation/`;
- `models.py` L7 lists two business types;
- the receipt lines 47–48;
- the git trailer counts;
- the budget table in `docs/plan/31`.
