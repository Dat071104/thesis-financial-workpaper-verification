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
