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
