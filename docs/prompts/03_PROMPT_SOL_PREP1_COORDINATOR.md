# PROMPT: Sol (gpt-6.1-sol) as controller and advisor of D4 PREP-1. $0. Workers are gpt-6-luna subagents.

> **Written by:** Claude (plan owner), 2026-10-08.
> **Sent by:** the owner, only after deciding to lift the HOLD for PREP-1.
> **Supersedes:** every earlier PREP-0 and PREP-1 draft.
>
> **Plan reference (read-only context):** `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\` (`00`, `01`, `02`). PREP-1 prepares the evidence and inputs that PREREG v2 needs. It does not run any experiment.
>
> **Repo:** `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\` is the project repo (it will be pushed to GitHub). **All PREP-1 outputs go inside it** (§1.4).
>
> **Skills:** reusable skills live in `<repo>\.agents\skills\`:

| Skill | Purpose |
|---|---|
| `d4-workspace-rules` | Common rules for every D4 task |
| `d4-coordinator-verify` | How you dispatch workers and verify their outputs |
| `d4-receipts-manifest` | Report headers, MANIFEST, zip |
| `d4-lit-collision-audit` | Procedure for T1 |
| `d4-fab-harness-facts` | Known FAB facts, for T2, T3, T6, T7 |
| `d4-price-snapshot` | Script for T5 |

> If Codex does not load the skills automatically, read the `SKILL.md` files directly. Give each worker the paths of the skills it needs.

---

## 0. Roles

- **You = Sol, running as `gpt-6.1-sol` (controller): coordinator, advisor and checker.**
  - Load `d4-workspace-rules` and `d4-coordinator-verify` first.
  - Note: `gpt-5.6-sol` is a FAB reviewer model that appears in the data, not you.
  - You decide how to split the work.
  - You spawn worker subagents.
  - You choose each worker's reasoning effort per task.
  - You **independently verify** every output before accepting it.
  - You write the final report.
  - You never propose or redesign the method, baselines or gates. If something looks wrong, record a finding (§5) for Claude and the owner.
- **Workers: always `gpt-6-luna`.**
  - Effort is chosen by you per task. Suggested defaults:

    | Task type | Effort |
    |---|---|
    | Hashing, listing, copying tables | low / medium |
    | Rosters, split, price parsing | medium / high |
    | Harness code inspection | high |
    | Literature collision audit, paper verification | xhigh / max |

  - No recursive spawning. Workers do not spawn further subagents.
  - At most 4 workers run at the same time.
  - Each output folder has exactly one worker writing to it.
  - Give each worker only the task text and the paths it needs. Do not pass this whole prompt.
- **Session:**
  - New thread; persistent memory OFF.
  - Prepend `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md`. It applies to you and to every worker.

## 1. Hard rules (any breach → stop and report)

1. **$0.**
   - No LLM or provider API calls of any kind: no OpenRouter chat/completions, no OpenAI or Anthropic API, no judge.
   - No Docker. No replay. No grading. No agent runs.
   - Web search and fetch are allowed only for T1, T2 and T5.
2. **Credentials.** Never read, print, copy or transmit `.env` or any credential. Never send an auth header.
3. **Read-only.** Everything outside the two writable folders (rule 4) is READ-ONLY, in particular:
   - all other `FAB_*` folders;
   - `AUTO_69`;
   - frozen PREREG/manifest files;
   - `FAB_D4_PIPELINE\`;
   - inside the repo: the files `00_`–`03_`, `README.md`, `.gitignore` and `.agents\`.
4. **Output folders (the only writable places):**
   - `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\PREP1\`, with subfolders `LIT\`, `VERIFY\`, `DATA\`, `SPLIT\`, `PRICES\`, `HARNESS\`, `COST\`;
   - `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\_handoff\`, for the zip only.

   **Repo hygiene:**
   - never copy FAB data, trajectories or binders into the repo;
   - text outputs only;
   - each file ≤ 5 MB.
5. **No outcomes.**
   - Never compute or display any grade, pass/fail, score, transition or workbook comparison.
   - Rubric files may be opened only for the counts in T3.3 and the equality hashes in T3.1. Never print rubric content.
   - Everything derived from a rubric is labelled `HIDDEN-RUBRIC-DERIVED` and is evaluator metadata only.
6. **Labels.** Every claim carries one label:
   - `V`: seen in the primary source;
   - `V-pdf`: seen in the primary PDF;
   - `U`: snippet or secondary source only;
   - `NOT VERIFIED`.

   A number without a source or recomputation is `NOT VERIFIED`.
7. **Caps.**
   - Total wall time ≤ 6 h.
   - T1 ≤ 50 web queries and ≤ 80 fetches.
   - T5 ≤ 20 fetches.

   When a cap is hit, stop that task and report what remains.

## 2. Inputs (read-only)

| What | Path |
|---|---|
| Plan | `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\01_PLAN_LOI_D4.md` (§2 M spec, §4 split, §6 evaluator) and `02_REGISTRY_LOI_D4.md` |
| FAB data | `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\` (`review_tasks\`, `tasks\`, `inputs\`, `data\*.parquet`) |
| FAB code | `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\repo\` |
| FAB trajectory metrics | `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\W2\review_inspection.csv` |
| Completion trajectories | `D:\GRADUATION_THESIS\FAB_P0_2026-10-06\A1_REPLAY\data_completion\` |

## 3. Tasks

All task paths below are relative to `<repo>\PREP1\`.

### T1: collision audit → `LIT\COLLISION.md` + `LIT\collision_table.csv` + `LIT\queries.csv` (skill `d4-lit-collision-audit`)

**Object to test:** a verifier for an agent-generated, multi-document, spreadsheet-style audit workpaper that works in steps:
1. reconstructs the workpaper independently from evidence, without seeing the original values (official blank template);
2. aligns the two versions into cell-level discrepancy blocks;
3. runs a fresh, provenance-blinded adjudication session with evidence and tools, using a forced A/B choice per block;
4. repairs only when evidence is STRONG and its citation passes a deterministic check; otherwise keeps the original and escalates.

It is evaluated by criterion-level correction rate and corruption rate against: standard review, a strong verify-then-revise prompt, a from-scratch redo, a no-evidence adjudication, a naive merge, a budget-matched review and deterministic recalculation.

**Query families (≥ 30 queries in total):**

| Family | Topics |
|---|---|
| (q1) Independence | independent / blind re-derivation, solve-then-compare, factored verification, reference-guided judging |
| (q2) Anchoring | anchoring or conformity to a presented answer in LLM review and editing |
| (q3) Correction vs corruption | correction vs corruption, over-correction, "preserve correct content" |
| (q4) Spreadsheets | spreadsheet / workbook verification and repair by LLM agents |
| (q5) Audit | audit workpaper, reperformance and LLMs; financial error detection with repair |
| (q6) Disagreement | disagreement between independent generations as a verification or escalation signal |
| (q7) Third-party FAB | any third-party work on FinancialAuditBench or its trajectories since 2026-09-24 |
| (q8) Edit vs regenerate | "edit vs regenerate" / "review vs from-scratch" for LLM agents |

**Must check (primary text):**
- CoVe (factored variant: exactly what is hidden);
- MT-Bench reference-guided judge;
- self-preference (arXiv 2404.13076);
- arXiv 2604.18245;
- arXiv 2608.25869;
- PCAOB AS 1105 .19/.20;
- FinED-Bench 2608.12342;
- FinVerBench 2605.29586;
- AUDITFLOW 2606.03031;
- GAUGE 2607.24889;
- SpreadsheetBench 2 2606.29955;
- code-review overcorrection 2603.00539.

**Table columns:**
work | date/venue | URL | what it does | which object steps (1–4) and which evaluation it covers | level ∈ {SAME-OBJECT, SAME-METHOD, PREMISE, BASELINE-SOURCE} | label | which novelty statement it weakens.

**KILL-LEVEL** = a single work that combines independent reconstruction, evidence-adjudicated discrepancies, preservation-gated repair, an agent-generated financial or spreadsheet artifact, and correction/corruption evaluation. If one is found, flag it at the top of `COLLISION.md`.

### T2: verification → `VERIFY\VERIFY.md`

The T2 worker must not read `LIT\` before T2 is written and hashed.

1. **FAB paper (arXiv 2609.32835), full text.** Quote the relevant passage for each item:
   - (a) completion "strict" definition: is it a mean over 8 attempts?
   - (b) number of review attempts per model;
   - (c) **exact rule for choosing each review task's starting workpaper (W0)**: eligible models, efforts and attempts; random or not; seed; any conditioning on outcome;
   - (d) the strict pass rate (13/45?) and partial score (87.34?) of W0 before review, and how many tasks are strict-eligible (44? the `je_risk` UNDETERMINED task);
   - (e) the rubric scope statement (checks are a subset of all correctness);
   - (f) judge model and effort.
2. **W0 provenance.** Does the released FAB data record which model and attempt produced each W0? Search `review_tasks\*\task.toml`, `instruction.md`, environment metadata and `data\review.parquet`. Do not open `tests\`. If a field exists, write `VERIFY\w0_provenance.csv`.
3. **Judge configuration from code.**
   - In `repo\src\financial_audit_bench\benchmark\grading\judge.py`: model, effort, temperature, vote count, prompt template sha256, output parsing.
   - How grading routes when there is no OpenAI key.

### T3: dataset facts (offline) → `DATA\`

1. **`pairing.csv`.** One row per review task (45), with:
   - base completion task;
   - binder;
   - workpaper type;
   - sha256 of the review template and of the completion template, and whether they are equal;
   - whether the rubric file is equal modulo `task_id` (hash compare only).

   Expected: 45/45 equal. Report any exception.
2. **`binders.csv`.** Task counts per binder and workpaper type.
3. **`criteria_counts.csv`** (`HIDDEN-RUBRIC-DERIVED`, counts only). Per task:
   - number of criteria;
   - number LLM-judged vs number deterministic;
   - number of judge requests (if derivable from code).

   This is used only for evaluator budgeting.

### T4: split draft (offline, metadata only) → `SPLIT\`

Run exactly this code, then record the Python version, code sha256 and timestamp:

```python
import random
mfg = sorted(["manufacturing_v1_01", "manufacturing_v1_02", "manufacturing_v1_03"])
stf = sorted(["staffing_v1_01", "staffing_v1_02", "staffing_v1_03"])
rng = random.Random(20261007)
dev = rng.choice(mfg)
mfg_rest = [b for b in mfg if b != dev]
pilot = [rng.choice(mfg_rest), rng.choice(stf)]
final = [b for b in mfg_rest if b not in pilot] + [b for b in stf if b not in pilot]
```

Write `SPLIT_MANIFEST_DRAFT.json` with:
- binders and task ids per split;
- counts (expected: DEV 8, PILOT 15, FINAL 22);
- `"status": "DRAFT — requires Claude + Sol signatures"`.

### T5: price and route snapshot → `PRICES\` (skill `d4-price-snapshot`; run its script)

- Fetch `https://openrouter.ai/api/v1/models`. It is public; **no key, no auth header**.
- For each of these models, record prompt / completion / cache-read / request prices and the context length:
  - `openai/gpt-6-luna` (backbone);
  - `openai/gpt-5.6-luna` and `openai/gpt-5.6-luna:batch` (judge);
  - `anthropic/claude-sonnet-5.5` (second judge, X5).
- Also try each model's public endpoints listing: providers, quantization, caching support, and whether `reasoning_effort` is supported. If anything requires auth, record `NOT AVAILABLE WITHOUT KEY`.

### T6: harness capabilities (read-only code inspection) → `HARNESS\HARNESS_CAPS.md` (skill `d4-fab-harness-facts`; re-verify every listed fact)

Answer each question with file:line references. **Do not change any code.**

| # | Question |
|---|---|
| (a) | How is each model prefix routed: direct OpenAI Responses, direct Anthropic, or LiteLLM/OpenRouter? Will `openrouter/openai/gpt-6-luna` run with no change? |
| (b) | Is `reasoning_effort=medium` passed through on that route? |
| (c) | Can OpenRouter provider pinning (`provider.order`, `allow_fallbacks:false`) be passed? Where? |
| (d) | When is prompt caching applied? Does the luna route get it? |
| (e) | What are the budget parameters (`max_model_calls`, `max_tokens`), and where are per-call usage and cost recorded? |
| (f) | Which paths can the agent see inside the container? Are `tests\`, the rubric, gold files or `/logs/agent/` visible to the agent? |
| (g) | How is the judge invoked? What minimal change would let it (i) use the `:batch` variant and (ii) use a second judge model (Sonnet) with the same prompt? Describe only. |
| (h) | How would a new condition (custom instruction or a custom input workbook) be launched? Which files define the task instruction and the starting workbook? |

### T7: FAB token profile (offline) → `COST\token_profile.csv`

From `review_inspection.csv` and the completion trajectories, for every model × setting, report:
- median and mean prompt, cached and completion tokens;
- median model calls;
- median, mean and p90 `cost_usd`.

Then add `COST\luna_estimate.md`: re-price the terra, gpt-5.6-sol and Opus token profiles at gpt-6-luna prices (from T5), to give a per-run range. Label it INFERENCE. E0 will measure the real figure.

## 4. Your verification duties (Sol) before accepting any output

1. **T1:** re-open the primary source of every SAME-OBJECT, SAME-METHOD and KILL-LEVEL row, plus 5 random other rows.
2. **T2:** re-check each quoted passage against the paper yourself.
3. **T3:** re-hash 5 random `pairing.csv` rows.
4. **T4:** re-run the split code yourself and confirm identical output.
5. **T5:** confirm the prices of 2 models directly.
6. **T6:** open the cited file:line for every answer.
7. **T7:** recompute 2 models' medians.
8. **Rules:** confirm no hard rule was broken (no API call, no `.env` access, no writes outside the output folder).

Record each check as PASS or FAIL. A failed check sends the task back to its worker **once**. If it fails again, mark the task `UNVERIFIED`.

## 5. Final deliverables (you write these)

**1. `00_PREP1_REPORT.md`:**
- KILL-LEVEL yes or no; collision summary by level;
- T2 verdicts per claim (MATCH / MISMATCH / NOT FOUND, with quotes), including **the FAB W0 rule** and W0 provenance;
- pairing exceptions;
- split counts;
- prices;
- harness answers (a)–(h);
- the luna per-run estimate;
- blockers.

**2. `01_SOL_REVIEW.md`:** your findings for Claude and the owner, one line each:

`[ID] | BLOCKER/MAJOR/MINOR | file:section | issue | concrete fix | consequence if not fixed`

Then:
- the table of verification checks from §4;
- the readiness list: which parameters PREREG v2-A (E0 + E1) still lacks;
- a closing verdict: **PREP-1 PASS / PASS WITH ISSUES / FAIL**.

Both files go in `<repo>\PREP1\`.

**3. Packaging** (skill `d4-receipts-manifest`):

```
python .agents/skills/d4-receipts-manifest/scripts/make_manifest.py PREP1 --zip _handoff/FAB_D4_PREP1_<YYYY-MM-DD>.zip
```

Run it from the repo root. It writes `PREP1\MANIFEST.sha256` and the zip.

**Final chat reply (≤ 250 words):**
- zip path and sha256;
- verdict;
- KILL-LEVEL status;
- the FAB W0 rule in one line;
- harness answers (a), (d), (f) in one line each;
- the luna per-run estimate;
- blockers.

Then **STOP**. Do not start E0 or anything else. The owner relays the zip to Claude, who writes PREREG v2.
