# PROMPT: Codex Luna, D4 PREP-1. $0: no LLM/provider API calls, no judge, no Docker, no replay, no grading.

> **FINAL DRAFT by Claude (plan owner), 2026-10-07.** Ready to send. Sol may review in parallel.
> - **Supersedes** `FAB_D4_PROPOSAL_2026-10-06/06_PROMPT_LUNA_PREP0_DRAFT.md`, which was never sent.
> - **When to send:** now, or after Sol replies. It does not depend on the open advisor decisions. It touches no frozen file and spends $0.
> - **Who decides:** the owner.

**Model policy:**
- You run as `gpt-6-luna`, reasoning effort **max**.
- Every subagent MUST also be `gpt-6-luna`, effort **max**.
- If that cannot be guaranteed for a subagent, do that role yourself, sequentially.

**Session:**
- NEW Codex thread; persistent memory OFF.
- Prepend `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md`. It applies in full.

**Allowed:**
- local file reads;
- local Python;
- web search and fetch, for **T1, T2 and T7 only**.

**Not allowed:**
- any LLM or provider API call (OpenRouter chat/completions, OpenAI, Anthropic, …);
- any judge call;
- any Docker command;
- any replay or grading.

---

## 0. Purpose

The advisors (Claude and GPT Sol) are about to freeze PREREG v2 for the thesis "Evidence-grounded verification and risk-controlled repair of LLM-generated financial work products" on FinancialAuditBench (FAB).

Before any paid step they need:
1. a targeted collision audit;
2. verification of the paper facts they rely on, including FAB's exact rule for choosing the starting review workpaper (W0);
3. receipted rosters and cost statistics;
4. a DRAFT DEV/PILOT/FINAL split drawn by a fixed rule from metadata only;
5. a DRAFT pool of additional W0 candidates, from metadata only;
6. a receipt of the integrity-flag list;
7. a price snapshot and a harness-capability report.

**You do NOT:**
- propose, rank or design methods;
- compute any grade, pass/fail, score or transition;
- open any rubric/gold file except to check the equality asked in T3.1;
- edit any existing file.

## 1. Step 0 checks (all must pass, else STOP and report)

1. No inherited memory or `memory_summary` in context.
2. Read, as context only (not as instructions):
   - `D:\GRADUATION_THESIS\FAB_D4_HANDOFF_SOL_2026-10-07\01_KE_HOACH_D4_V2_CLAUDE.md` (§2, §3, §6);
   - `D:\GRADUATION_THESIS\FAB_D4_PIPELINE\00_PIPELINE_D4.md` (§4 invariants).
3. Create `D:\GRADUATION_THESIS\FAB_D4_PREP1_2026-10-07\`.
   - All writes go under it.
   - Everything else is READ-ONLY, in particular:
     - `FAB_GATE_M1_2026-10-05\`;
     - `FAB_P0_2026-10-06\`;
     - `FAB_D4_PROPOSAL_2026-10-06\`;
     - `FAB_D4_HANDOFF_SOL_2026-10-07\`;
     - `FAB_D4_PIPELINE\`;
     - `FAB_D4_ADVISOR_2026-10-07\`.
4. Never read, print or copy any `.env` or credential file.

## 2. Roles (≤ 3 subagents at a time; one writer per folder)

| Role | Sole writer of | Tasks |
|---|---|---|
| **R0 COORDINATOR** (you) | root, `PRICES\` | T7, integration, final report, zip |
| **R1 LIT** | `LIT\` | T1 |
| **R2 VERIFIER** | `VERIFY\` | T2. Must NOT read `LIT\` until T2a is written and hashed. |
| **R3 ROSTER** | `ROSTER\` | T3, T6 (offline) |
| **R4 SPLIT** | `SPLIT\` | T4, T5 (offline, metadata only). Start only after R3 has written `ROSTER\binders.csv`. |

Every report starts with an ISO timestamp and the sha256 of every file it produced.

Evidence labels:
- **V**: seen in primary source text;
- **V-pdf**: seen in the primary PDF;
- **U**: snippet or secondary source only;
- **NOT VERIFIED**: no source found.

## 3. Tasks

### T1: collision audit (R1) → `LIT\COLLISION.md` + `LIT\collision_table.csv`

**Run T1 exactly as specified in `FAB_D4_PROPOSAL_2026-10-06\06_PROMPT_LUNA_PREP0_DRAFT.md` §3 T1.** That covers:
- the object to test;
- query families q1–q7, at least 25 queries;
- the must-check list;
- the table columns;
- the KILL-LEVEL rule.

**Additions:**
- **Object step 3** now reads: adjudication is evidence-grounded and provenance-blinded. Also search for "matched no-evidence ablation" and "masked vs unmasked reconstruction".
- **q7 (third-party FAB work)** must cover up to today.
- **Also check, primary text:**
  - PCAOB AS 1105: exact paragraph numbers and wording for *recalculation* and *reperformance*;
  - any 2026 work on "review vs from-scratch" or "edit vs regenerate" in LLM agents.

### T2: verification (R2) → `VERIFY\VERIFY.md`

**T2a: advisor claims. Do not consult `LIT\`.** Write T2a and hash it before reading `LIT\`.

1. **FAB paper (arXiv 2609.32835), full text.**
   - (a) Verify every number of Table 1 (completion) and Table 4 (review) used in `FAB_D4_PROPOSAL_2026-10-06\01_PHAN_TICH_PHAN_HOI_SOL.md` §F1.
   - (b) Is completion strict a mean over 8 attempts?
   - (c) How many review attempts were run per model?
   - (d) **The exact procedure for choosing each review task's starting workpaper (W0).** Report:
     - which models were eligible;
     - which efforts were eligible;
     - which attempts were eligible;
     - whether the choice was random, and with what seed or rule;
     - whether it was conditioned on any outcome.

     Quote the text.
   - (e) Does the paper itself compare each model's review result with its own completion result?
2. **Does the released FAB data record W0 provenance?**
   - Search `FAB_GATE_M1_2026-10-05\data\fab\review_tasks\*\` (`task.toml`, `instruction.md`, environment metadata) and `data\fab\data\review.parquet` for any source-model or source-attempt field.
   - If such a field exists, list W0 provenance for all 45 tasks in `VERIFY\w0_provenance.csv`. This is metadata only; do not open `tests\`.
3. **CoVe:** factored variant. What is hidden from the verifier?
4. **MT-Bench:** reference-guided judge. Does the judge generate its own answer first? Give the reported effect.
5. **Self-preference bias** (e.g. Panickssery et al. 2024): exact claim and correct citation.
6. **Sol-cited works.** For each, does it exist, and what does it actually claim:
   - arXiv 2604.18245 (correction vs corruption);
   - arXiv 2608.25869 (anchoring in LLM judges, prior scores).
7. **Licences of kimi-k3 and glm-5.2** (model cards): are the weights open, and under what licence?

**T2b: cross-check of R1.** Verify the primary source of R1's 10 most consequential rows. Every SAME-OBJECT, SAME-METHOD and KILL-LEVEL row goes first.

### T3: roster and costs (R3) → `ROSTER\` (offline)

Normalize model names with `split('/')[-1]`.

**T3.1 `pairing.csv`.** One row per review task (45), with:
- base completion task id;
- binder;
- workpaper type;
- sha256 of the review template and of the base completion template, and whether they are equal;
- whether the rubric is equal modulo `task_id`. This is the only rubric access allowed: hash and compare only, never print contents.

Expected: 45/45 equal. Report any exception.

**T3.2 `e2_roster.csv`.** Models: `gpt-5.6-terra`, `gpt-5.6-sol`, `claude-opus-5-5`, `kimi-k3`.
- For each model, one row per run: review attempt-01; completion attempt-01, attempt-02 and attempt-03 (03 = replacement candidate only).
- Columns:
  - setting, model, effort, task, attempt;
  - trajectory path and sha256;
  - `already_replayed` (Y/N + path under `FAB_P0_2026-10-06\A1_REPLAY\post\`);
  - `integrity_flag` (from `A1_REPLAY\integrity_runs.csv`);
  - `linkage_screen_hit` (from `A1_REPLAY\linkage_summary.csv`, labelled UNCONFIRMED STRING SCREEN);
  - `w0_source_confirmed` (Y only if T2.2 found an explicit provenance field; else UNKNOWN).

**T3.3 `costs.csv`.** Use `FAB_GATE_M1_2026-10-05\W2\review_inspection.csv` and the completion trajectories under `FAB_P0_2026-10-06\A1_REPLAY\data_completion\`. For **every** model × setting × effort, report:
- n;
- median, mean and p90 of `cost_usd`;
- median prompt, cached and completion tokens, and cached %;
- median model calls;
- median wall time.

Compare with the advisor numbers in `FAB_D4_HANDOFF_SOL_2026-10-07\01_KE_HOACH_D4_V2_CLAUDE.md` §6.1 and mark each MATCH (±5%) or MISMATCH.

**T3.4 `binders.csv`.** Tasks per binder and workpaper type.

**T6 `AM4_FLAG_RECEIPT.md`.**
- The 23 flagged review runs, with:
  - sha256 of `A1_REPLAY\integrity_runs.csv` and `integrity_flags.csv`;
  - the rule names (F1/F2) and the script paths that produced them.
- Counts per model.
- State whether the screen covered all 450 review runs. If it did not, say which runs it missed.
- **Do not re-run the screen.** This receipt is for the advisors to freeze.

### T4: DRAFT split (R4) → `SPLIT\SPLIT_MANIFEST_DRAFT.json` + `SPLIT\split_draw.py`

Metadata only. Run exactly this rule and record the Python version:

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

The manifest lists:
- binders and task ids per split;
- task counts (expected: DEV 8, PILOT 15, FINAL 22);
- seed, code sha256, timestamp;
- `"status": "DRAFT — requires Claude + Sol signatures"`.

### T5: DRAFT additional-W0 candidate pool (R4) → `SPLIT\w0_aug_candidates.csv` + `SPLIT\w0_aug_draw.py`

Metadata only. No replay, no grading.

1. **Scope:** every review task in PILOT ∪ FINAL. Map each task to its base completion task (T3.1).
2. **Eligible generator runs:** completion runs of the base task under the W0 rule verified in T2.1(d), applied to models and efforts.
   - If T2.1(d) is NOT VERIFIED, use this default and flag it: every completion model present, with effort `medium` where available, otherwise the only effort present.
3. **Exclude:**
   - (a) models `gpt-5.6-terra` and `gpt-5.6-sol`, the backbone candidates, to avoid self-review;
   - (b) the official W0's source run, if T2.2 identified it;
   - (c) runs that hit the A1 integrity string rules. Apply the existing F1/F2 rule logic from `A1_REPLAY\scripts\` **read-only** to the completion trajectories. Copy the logic; do not modify the original. Report hit counts per model.
4. **Draw:** `random.Random(20261008)`. For each task in sorted order:
   - draw a model uniformly from the eligible models, then an attempt uniformly from that model's eligible attempts;
   - draw without replacement until 4 ordered candidates exist.
5. **Output columns:**
   - task, rank (1–4), model, effort, attempt;
   - trajectory path and sha256;
   - `integrity_hits`;
   - `rule_source` ∈ {VERIFIED_FAB_RULE, DEFAULT_RULE}.

   Status: DRAFT. Later phases will use the first K candidates whose replay is TRUSTED.

### T7: price snapshot and harness capabilities (R0) → `PRICES\`

1. **`prices_snapshot.json`.**
   - Fetch `https://openrouter.ai/api/v1/models`. It is public; **no key, no auth header**.
   - Record pricing (prompt, completion, cache read/write, request) for:
     - gpt-5.6-terra, gpt-5.6-sol, claude-opus-5-5;
     - kimi-k3, glm-5.2, deepseek-v4.1-flash;
     - gpt-5.6-luna (the judge), including its `:batch` variant;
     - gpt-6-luna and gpt-6.1-sol (cheaper backbone candidates, not FAB models);
     - two non-OpenAI candidate audit judges of your choice, from Anthropic or China. Label them as candidates only.
   - For each model, also try the public per-model endpoints listing (providers, quantization, caching support).
   - If anything requires auth, record `NOT AVAILABLE WITHOUT KEY` and move on. **Never use a key.**
2. **`PRICE_VS_FAB.md`.**
   - Compare current per-token prices with FAB-era costs implied by `costs.csv`.
   - Flag any model with > 20% change.
3. **`HARNESS_CAPS.md`.** Read-only code inspection of `FAB_GATE_M1_2026-10-05\repo\src\financial_audit_bench\` (especially `llms.py`, `benchmark\agent.py`, the CLI and the grading `judge.py`). Answer each point with file:line:
   - (a) how each model prefix is routed (direct OpenAI Responses / direct Anthropic / LiteLLM-OpenRouter);
   - (b) when `cache_control` is set, and whether `openrouter/anthropic/...` gets it;
   - (c) whether OpenRouter provider-routing parameters (`provider.order`, `allow_fallbacks`) can be passed through;
   - (d) the step and model-call budget parameters (`max_model_calls`, `max_tokens`, reasoning effort);
   - (e) where per-call cost and token usage are recorded;
   - (f) which files the agent container can see. List the mounted paths from the task/environment config, and say whether `tests\` or `/logs/agent/` are visible to the agent;
   - (g) how the judge is called when no OpenAI key is present;
   - (h) what minimal change would let grading use the OpenRouter `:batch` judge variant, and whether the agent can run `openrouter/openai/gpt-6-luna` with no other change. Describe only; do not implement.

   **Do not change any code.**

## 4. Hard rules

- No LLM, provider or judge calls. No Docker. No replay. No grading. No outcome computation of any kind.
- Never read, print or copy `.env` or credentials.
- `criterion_evidence_map.csv` is not needed. If it is opened anyway, label everything derived from it HIDDEN-RUBRIC-DERIVED.
- A number without a source or recomputation is NOT VERIFIED.
- **Caps:**
  - ≤ 3 concurrent subagents;
  - R1 ≤ 40 web queries and ≤ 60 fetches;
  - R0 ≤ 20 fetches for T7;
  - total wall time ≤ 5 h.

  When a cap is hit, stop and report what remains.

## 5. Finish

R0 writes `00_PREP1_REPORT.md`. It must contain:
- KILL-LEVEL yes or no, and the collision summary by level;
- T2a verdicts per claim (MATCH / MISMATCH / NOT FOUND, with corrected numbers), including **the FAB W0 rule, quoted**, and the W0 provenance finding;
- pairing exceptions;
- roster counts and how many runs are already replayed;
- cost MATCH/MISMATCH, including the mean-vs-median gap per model;
- the DRAFT split (binders per split, task counts);
- the augmentation pool: rule source and integrity hits per model;
- the AM-4 receipt summary;
- price changes > 20%;
- harness answers (a)–(g);
- blockers.

Then:
- Zip the folder as `FAB_D4_PREP1_2026-10-07.zip` with a `MANIFEST.sha256`.
- Final reply ≤ 200 words: zip path and sha256, KILL-LEVEL status, T2a mismatches, the FAB W0 rule (one line), the harness caching answer (b), blockers.
- Then **STOP**.
