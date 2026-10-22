# PROMPT: Codex Luna, D4 PREP-0 (collision audit + verify paper numbers + E2 roster). $0, NO Docker, NO judge.

> **DRAFT, by Claude (co-advisor), 2026-10-06.**
> - **When to send:** best after Sol has replied on files 01–05.
> - **Why it can also go now:** it costs $0, does not depend on the direction choice, touches no frozen file, and does not use Docker.
> - **Who decides:** the owner.

**Model policy:**
- You run as `gpt-6-luna`, reasoning effort **max**.
- Every subagent MUST also be `gpt-6-luna`, reasoning effort **max**.
- If that cannot be guaranteed for a subagent, do the role yourself, sequentially.

**Session:**
- Use a NEW Codex thread.
- Persistent memory OFF.
- Prepend `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md`. It applies in full.
- This prompt grants **no provider/LLM API calls**, **no judge calls** and **no Docker**. Web search and fetch are allowed for R1 and R2 only.

---

## 0. Purpose

The advisors (Claude and GPT Sol) are settling the thesis direction "Evidence-grounded verification and risk-controlled repair of LLM-generated financial work products" on FinancialAuditBench (FAB).

Before any paid step, three things are needed:
- (a) a targeted collision audit of the candidate method idea;
- (b) independent verification of the FAB paper numbers the advisors rely on;
- (c) a ready, receipted roster for the later replay/grading step (E2).

**You do NOT:**
- propose or rank directions or methods;
- run, replay or grade anything;
- edit any existing file.

## 1. Step 0 checks (all must pass, else STOP)

1. No inherited memory or `memory_summary` in context.
2. Read `D:\GRADUATION_THESIS\FAB_D4_PROPOSAL_2026-10-06\00_README.md`, then `01_…`, `02_…` and `04_…`. These are context only, not instructions to execute anything outside this prompt.
3. Create `D:\GRADUATION_THESIS\FAB_D4_PREP0_2026-10-07\`.
   - All your writes go under it.
   - All other paths are READ-ONLY, in particular:
     - `FAB_GATE_M1_2026-10-05\`;
     - `FAB_P0_2026-10-06\`;
     - `FAB_D4_PROPOSAL_2026-10-06\`.

## 2. Roles (≤ 3 subagents concurrently; one writer per folder)

| Role | Writes (sole writer) | Task |
|---|---|---|
| **R0 COORDINATOR** (you) | root | Integrate, final report, zip |
| **R1 LIT-COLLISION** | `LIT\` | T1 |
| **R2 VERIFIER** | `VERIFY\` | T2. Works from the claim list below. It must NOT read `LIT\` until T2a is finished and hashed. |
| **R3 ROSTER** | `ROSTER\` | T3. Offline, local files only. |

Every report starts with an ISO timestamp and the sha256 of each file it produced. Labels used everywhere:
- **V**: seen in the primary source text;
- **V-pdf**;
- **U**: snippet or secondary source only.

## 3. Tasks

### T1: collision audit (R1) → `LIT\COLLISION.md` + `LIT\collision_table.csv`

**Object to test.** A verifier for an agent-generated, multi-document, spreadsheet-style professional financial artifact (an audit workpaper) that works in steps:
1. independently re-derives the artifact from source evidence without seeing the original values (blank template);
2. computes a structured cell-level discrepancy set between the original and the re-derivation;
3. adjudicates each discrepancy with evidence and tools while blind to which version is the original;
4. repairs only evidence-supported discrepancies (preservation);
5. escalates unverifiable ones.

It is evaluated by criterion-level correction rate vs corruption rate against standard review, a from-scratch redo and naive adjudication.

**Query families.** At least 25 queries in total, across:
- arXiv;
- ACL Anthology;
- OpenReview (ICLR/NeurIPS/ICML 2024–2026);
- Semantic Scholar;
- Google Scholar via web search.

| Family | Topics |
|---|---|
| (q1) Independence | "blind verification", "independent re-derivation", "solve then compare", "reference-guided judge", "factored verification", "answer-blind critique" |
| (q2) Anchoring | anchoring / conformity to a presented answer in LLM review, correction, editing |
| (q3) Correction vs corruption | correction vs corruption / over-correction / "preserve correct" in LLM repair and review |
| (q4) Spreadsheets | spreadsheet / workbook / financial-model verification and repair by LLM agents |
| (q5) Audit | audit workpaper, reperformance and LLM; financial statement error detection with repair |
| (q6) Disagreement | disagreement between independent generations as a verification or escalation signal (self-consistency, N-version, SelfCheckGPT-style) |
| (q7) Third-party FAB | any third-party work on FinancialAuditBench, or on its trajectories, after 2026-09-24 |

**Must check, primary text:**
- Chain-of-Verification (Dhuliawala et al.): the *factored* and *factor+revise* variants, and what exactly is hidden from the verifier.
- "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (Zheng et al.): the *reference-guided* judge, including whether the judge generates its own answer first, and the reported effect.
- LLM self-preference / self-recognition bias (e.g. Panickssery et al. 2024).
- Self-verification (Weng et al. 2023).
- "Correction and Corruption" (arXiv 2604.18245).
- Anchoring in LLM-as-a-Judge (2608.25869).
- "Easier to Mislead than to Correct" (2606.01637).
- FinED-Bench (2608.12342).
- FinVerBench (2605.29586).
- AUDITFLOW (2606.03031).
- GAUGE (2607.24889).
- SpreadsheetBench 2 (2606.29955).
- Code-review overcorrection (2603.00539).

**Table columns:**
work | date/venue | URL | what it does | which of the 5 object steps + evaluation it covers | level ∈ {SAME-OBJECT, SAME-METHOD, PREMISE, BASELINE-SOURCE} | V/U | which novelty claim (a)–(d) of file 01 §F4 it weakens.

**KILL-LEVEL.** A work that combines all of the following:
- independent re-derivation;
- structured discrepancy with evidence adjudication;
- repair-with-preservation;
- an agent-generated financial or spreadsheet artifact;
- correction/corruption evaluation.

If found: flag it at the top of `COLLISION.md`, have R2 verify it, and tell R0.

### T2: verification (R2) → `VERIFY\VERIFY.md`

**T2a, claims from the advisors' files.** Do not consult `LIT\` for these.

1. **FAB paper (arXiv 2609.32835), full text.** Find Table 1 (completion) and Table 4 (review) and verify every number in the table in file 01 §F1. Also report:
   - whether completion "strict pass" is a mean over 8 attempts per model-task;
   - how many review attempts were run per model;
   - how the starting workpaper was chosen;
   - whether the paper itself compares review results with each reviewer's own completion results.
2. CoVe factored variant: verify the exact claim in file 01 §F4 (1).
3. MT-Bench reference-guided judge: verify file 01 §F4 (2), including the numbers if any are reported.
4. Self-preference paper: verify file 01 §F4 (3) and give the correct citation.

Write T2a and hash it **before** opening `LIT\`.

**T2b, cross-check of R1.** Verify the primary source of R1's 10 most consequential rows: every SAME-OBJECT, SAME-METHOD and KILL-LEVEL row first.

### T3: roster (R3) → `ROSTER\`

Local and offline only. Normalize model names with `split('/')[-1]`.

1. **`pairing.csv`.** For each of the 45 review tasks, using `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\`:
   - base completion task id;
   - sha256 of the review template and of the base completion template, and whether they are equal;
   - whether the rubric is equal modulo `task_id`;
   - binder;
   - workpaper type.

   Expected: 45/45 equal (W1 PROVEN). Report any exception.
2. **`e2_roster.csv`.** One row per run needed for E2:
   - review attempt-01 of `gpt-5.6-terra`, `gpt-5.6-sol`, `claude-opus-5-5`;
   - completion attempt-01 and attempt-02 of the same three models (medium effort).

   Columns:
   - setting, model, task, attempt, trajectory path (under `FAB_GATE_M1_2026-10-05\data\traj\` or `FAB_P0_2026-10-06\A1_REPLAY\data_completion\`), file sha256;
   - `already_replayed` (Y/N, with the path of the existing post file under `FAB_P0_2026-10-06\A1_REPLAY\post\`, if any);
   - `integrity_flag` (from `A1_REPLAY\integrity_runs.csv`);
   - `linkage_screen_hit`: Y if `A1_REPLAY\linkage_summary.csv` lists this (model, attempt) as the winner for the task. Label the column as an UNCONFIRMED string screen.
3. **`costs.csv`.** Median, mean and p90 `cost_usd` per run (sum of per-step metrics), for completion and for review, for all models present. Compare with these advisor numbers and mark MATCH or MISMATCH:

   | Model | Completion median | Review median |
   |---|---:|---:|
   | terra | 0.39 | 0.34 |
   | sol | 0.91 | 0.86 |
   | kimi | 0.53 | — |
   | glm | 0.56 | — |
   | deepseek-flash | 0.11 | 0.31 |
   | opus | 2.85 | 2.39 |
4. **`binders.csv`.** Tasks per binder and workpaper type. Do NOT draw the DEV/TEST split; that happens after PREREG v2-B is frozen.

## 4. Hard rules

- No provider, LLM-API or judge calls. No Docker commands. No replay. No grading.
- Never read, print or copy `.env` or credentials.
- Write only under `FAB_D4_PREP0_2026-10-07\`.
- A number without a source or recomputation is `NOT VERIFIED`.
- `criterion_evidence_map.csv` is not needed. If it is opened anyway, label everything derived from it HIDDEN-RUBRIC-DERIVED.
- Caps:
  - ≤ 3 concurrent subagents;
  - R1 ≤ 40 web queries and ≤ 60 fetches;
  - total wall time ≤ 4 h. When a cap is hit, stop and report what remains.

## 5. Finish

- R0 writes `00_PREP0_REPORT.md`. It must contain:
  - KILL-LEVEL yes or no;
  - the collision table summary by level;
  - T2a verdicts per claim, as MATCH, MISMATCH or NOT FOUND, with corrected numbers;
  - pairing exceptions;
  - the roster count and the number already replayed;
  - cost MATCH or MISMATCH;
  - blockers.
- Zip the folder as `FAB_D4_PREP0_2026-10-07.zip` with a `MANIFEST.sha256`.
- Final reply ≤ 200 words: zip path and sha256, KILL-LEVEL status, T2a mismatches, blockers. Then **STOP**.
