# PROMPT: Codex Luna, D4 E0 SMOKE (infrastructure and real $/run), hard cap $5

> **Written by:** Claude (plan owner), 2026-10-10. **Sent by:** the owner, after decisions OD-5/OD-6 in `07_PHAN_QUYET_PREP1B_2026-10-10.md` §5.
> **Why:** before the professor meeting, the owner allows ≤ $5 of spend to replace estimated $/run with measured $/run. E0 is infrastructure only:
> - no grading, no rubric, no scientific decision;
> - DEV tasks only;
> - the plan context is `01_PLAN_LOI_D4.md` §7.1 [A2-03] (read-only, informational; this prompt is self-contained).

---

## OWNER LAUNCH BLOCK (the owner fills this in before pasting; if any line is blank, STOP before Step 1)

```
D4_ROUTE              = openrouter
D4_MODEL_STRING       = openrouter/openai/gpt-6-luna
KEY ENV VAR           = OPENROUTER_API_KEY   (set by the owner in the shell that launches Codex; a dedicated key with a HARD credit limit of $5.00)
E0 HARD CAP           = $5.00   (report and stop at $4.00 cumulative)
E0 OUTPUT DIR         = D:\GRADUATION_THESIS\FAB_D4_E0_<YYYY-MM-DD>\
OWNER WAIVER          = "Waive only AGENTS neutral-V2 contract check (owner, E0)"
```

This prompt supports only the OpenRouter route. If the owner wants OpenAI direct, Claude revises the prompt first.

---

## 0. Model policy, session and roles

**Model policy:**
- You run as `gpt-6-luna`, reasoning effort **max**.
- Every subagent you spawn MUST also be `gpt-6-luna`, effort **max**.
- If the platform cannot guarantee this, do that role yourself, sequentially.
- No recursive spawning. At most 2 subagents run at once.

**Session:**
- New Codex thread; persistent memory OFF.
- Prepend `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md` (sha256 `97c5438d3c61ca34960a79512730a36f4632127be55a2d55e30c676c2df94b8a`).
- Its rules apply, except for the owner-authorized overrides in §1. Any other conflict → STOP and report.

**Roles.** Each folder has exactly one writer.

| Role | Folder (sole writer) | Job | Spends money? |
|---|---|---|---|
| **R0 COORDINATOR** (you) | `E0_STATE\`, `RUN\` | Step 0; working copies; the route probe; **all paid runs, strictly one at a time**; the cost ledger; the report; packaging | Yes, and the only role that does |
| **R1 AUDITOR** (subagent) | `AUDIT\` | Firewall and mount audit: static before any paid call, live during the first paid run (§4 S3, S5) | No |
| **R3 VERIFIER** (subagent) | `VERIFY\` | Independently recomputes tokens and $ per run; reconciles with OpenRouter metadata; checks trajectories for forbidden access; hashes outputs (§4 S8) | No. Only the free OpenRouter metadata endpoints `/api/v1/key` and `/api/v1/generation` |

**Independence:** R3 must not read R0's `$` columns in `COST_LEDGER.csv` until R3 has written its own `VERIFY\cost_recompute.csv`.

---

## 1. Owner-authorized overrides of the executor contract (exhaustive list)

| Contract clause | Override for E0 only |
|---|---|
| 1. Step 0 "auto-loaded AGENTS.md is neutral V2" | **Waived.** `D:\GRADUATION_THESIS\AGENTS.md` belongs to another project. Ignore it entirely: **no Groq, no key rotation, no `.env` loading**. Record the waiver string from the launch block verbatim in `E0_STATE\SESSION_RECEIPTS.json` |
| 3. Authority files of the topic search | Not applicable. For E0, authority = this prompt + the D4 repo skills `d4-workspace-rules`, `d4-fab-harness-facts`, `d4-receipts-manifest`, `d4-price-snapshot` in `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\.agents\skills\` |
| 4. Write scope | Only inside the E0 OUTPUT DIR. Everything else is **read-only**, including `FAB_GATE_M1_2026-10-05\` and the D4 repo |
| 7. Providers and spend | Paid calls are allowed **only** to `openrouter/openai/gpt-6-luna`, **only** by R0, **only** in S4 (route probe) and S5–S6 (runs), under the caps in §3. Allowed free endpoints: `/api/v1/key`, `/api/v1/generation`, the public `/api/v1/models`. **No judge calls. No other model. No fallback model** |
| Docker (not covered by the contract) | Allowed for R0's Harbor runs and R1's audit container. At most **1** agent container at a time. **Never** stop, restart, reset or prune Docker. If Docker is down, start Docker Desktop once and poll ≤ 5 min; still down → `BLOCKED_INFRASTRUCTURE` |
| `pip`/`uv` | `uv sync` inside the working copy of the FAB repo is allowed |

---

## 2. Step 0 (must pass before anything else)

1. Confirm there is no `memory_summary` or inherited memory in context. Record the waiver.
2. Launch block complete.
3. Check `OPENROUTER_API_KEY` is **present** by testing the variable's existence only. Never print, log or echo its value. Never read any `.env` file.
4. Verify these sha256 values. Any mismatch → STOP.
   - The executor contract (above).
   - `D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\PREP1\SPLIT\SPLIT_MANIFEST_DRAFT.json` = `a0357c8c93aab8e19f40b990f984b7d02f977003e100da636e61318e76817f97` (signed by Claude 10/10).
5. Check the tools: `docker info` (rule in §1), `uv --version`, `git --version`.
6. `GET https://openrouter.ai/api/v1/key` with the key → record `limit`, `limit_remaining` and `usage` (numbers only).
   - **If `limit` is null or > 5.00 → STOP.** The owner must issue a key with a hard $5 limit.
7. Create the OUTPUT DIR with `E0_STATE\`, `RUN\`, `AUDIT\` and `VERIFY\`.
   - `E0_STATE\RECEIPTS.csv` columns: `step, role, start, end, input_sha256s, output_sha256s, key_usage_before, key_usage_after, status`.

---

## 3. Caps and stop rules

| Rule | Value |
|---|---|
| Hard cap | $5.00, enforced by the key limit **and** by you |
| Report-and-stop | Cumulative key `usage` delta ≥ **$4.00** → finish nothing new; go to S7 → S8 |
| Single run | Any run whose usage delta > **$1.50** → stop after that run; go to S7 → S8 |
| Before every paid step | Read `/api/v1/key`. If `limit_remaining` < $1.00 → do not start; go to S7 → S8 |
| Provider errors | 401/402/403 → STOP immediately, no retry. 429/5xx → at most 1 retry of the **whole run**, and only if it produced no artifact |
| Wall time | E0 total ≤ 6 h. A single run is bounded by FAB's agent timeout (7200 s) and `max_model_calls` = 200 |
| Forbidden | Opening any `tests\` file, `rubric.json`, `template.xlsx` under tests, judge output or score field; running `--grade`; touching PILOT/FINAL tasks; copying FAB data into the D4 repo |

---

## 4. Steps

### S1. Task draw ($0, R0)

```python
random.Random(20261010).sample(sorted(DEV_completion_ids), 2)
```

- `DEV_completion_ids` = the 8 `development` completion ids in the split manifest.
- **Expected** (Claude precomputed; verify): `T1 = manufacturing_v1_01_je_completeness`, `T2 = manufacturing_v1_01_accounts_receivable`.
- Mismatch → STOP.

### S2. Working copies ($0, R0) → `RUN\`

1. **FAB repo copy.**
   - Copy `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\repo\` to `RUN\repo\`, excluding `.venv`, `jobs`, `artifacts`, `experiments`.
   - **Do not copy or create any `.env` file.** If a file named `.env` exists in the source, skip it **by name**, without opening it.
   - Record `git rev-parse HEAD` of the source.
   - Then run `uv sync` in `RUN\repo\`.
2. **One code change, for provider pinning only.**
   - In `RUN\repo\src\financial_audit_bench\cli.py`, where `model_kwargs` is built, merge `json.loads(os.environ.get("D4_EXTRA_MODEL_KWARGS", "{}"))` into `model_kwargs`.
   - Save the unified diff as `RUN\repo_patch.diff`, with sha256.
   - No other code change.
3. **Three dataset roots.** Each root contains `tasks\`, `review_tasks\` and `inputs\manufacturing_v1_01\`. Copy only what is needed, byte-for-byte, from `FAB_GATE_M1_2026-10-05\data\fab\`, **keeping the original folder names**.

   | Root | Contents | Changes |
   |---|---|---|
   | `RUN\root_official\` | T1 and T2 completion + review task folders | None |
   | `RUN\root_fresh\` | T1 and T2 completion task folders | Append exactly one new final line to `instruction.md`: `Reconstruct the workpaper independently from the evidence.` |
   | `RUN\root_merge\` | T1 review task folder (`manufacturing_v1_01_je_completeness_review`) | Built in S6 (MERGE), after FRESH exists |

   - Record a diff for every changed file.
   - The harness itself reads `tests\rubric.json` to find the output name (`build.py:prepare`). Keep `tests\` byte-identical and **never open it yourself**.
4. **No-model harness check ($0).**
   - Run `uv run fab run --agent nop --task manufacturing_v1_01_je_completeness --tasks-dir <RUN\root_official> --num-workers 1`.
   - This proves the harness can prepare, build and start the T1 environment without any model.
   - Record the job folder and status.
   - The prepared tree at `RUN\repo\artifacts\harbor\manufacturing_v1_01_je_completeness\` is R1's input for S3.

**Writes outside the OUTPUT DIR that are exempt:** uv's global cache, Docker images, containers and volumes.

### S3. R1 static firewall audit ($0) → `AUDIT\R1_STATIC_AUDIT.md`

R1 starts **after S2 step 4**. R0 does not start S4 until R1's verdict exists.

1. **Read the code** in the working copy's installed Harbor package and in FAB (`cli.py`, `build.py`, `agent.py`) to determine:
   - what Harbor mounts into the agent container at runtime (`/logs/agent`, `/logs/verifier`, `tests`, `solution`);
   - that the verifier is disabled (`cli.py`: `"verifier": {"disable": True}`).

   Cite `file:line` for each finding.
2. **Build the T1 completion environment** the way Harbor does.
   - Copy the prepared `environment\` into `AUDIT\env_copy\`.
   - Run `docker compose -p d4e0audit` there; the compose file keeps `network_mode: none`.
   - Start it and run, via `docker exec` (**no model call**):
   - list `/` and `/workspace` to depth 3;
   - search for any path containing `tests`, `rubric`, `template.xlsx`, `solution`, `gold` or `trajectory`;
   - run a network test, e.g. `python -c "import urllib.request; urllib.request.urlopen('https://huggingface.co', timeout=5)"`, which **must fail**.

   Tear the environment down afterwards.
3. **Verdict:** `FIREWALL_OK` or `BLOCKED_FIREWALL`.
   - Rubric, tests or gold visible, **or** network reachable → `BLOCKED_FIREWALL` → R0 STOPS before S4.
   - Record whether `/logs/agent` exists and is readable. Its own trajectory being visible is a known hazard: record it, it does not block.

### S4. Route probe (paid, < $0.01, R0) → `RUN\route_probe.json`

Up to 3 calls through **the same LiteLLM path** the harness uses (`financial_audit_bench.llms.acomplete` in the working copy):
- model `openrouter/openai/gpt-6-luna`;
- `reasoning_effort = "medium"`;
- `D4_EXTRA_MODEL_KWARGS = {"extra_body": {"provider": {"order": ["openai"], "allow_fallbacks": false}}}`;
- message: `Reply with the single word OK.`

For each call, record:
- the response id;
- usage, including cached and reasoning tokens if reported;
- then `GET /api/v1/generation?id=<id>` → `provider_name`, native token counts, reasoning tokens, `total_cost`.

**Pass** when:
- provider = OpenAI;
- the effort is evidenced (reasoning tokens > 0, or `/generation` reports the effort);
- cost recorded.

**Failure handling:**
- Provider ≠ OpenAI despite the pin → STOP: `ROUTE_PIN_FAILED`. Never silently change.
- Effort not evidenced → record `EFFORT_NOT_VERIFIED` and continue. It becomes a PREREG v2-A finding.

### S5. Stage A runs on T1 (paid, R0; one at a time; R1 live audit on the first)

Set `D4_EXTRA_MODEL_KWARGS` as in S4. Run from `RUN\repo\`, **without `--grade`**.

1. **B1-NEW (official review):**
   `uv run fab run --model openrouter/openai/gpt-6-luna --reasoning-effort medium --review --task manufacturing_v1_01_je_completeness_review --tasks-dir <RUN\root_official> --max-model-calls 200 --n-attempts 1 --num-workers 1`
   - **R1 live audit while this first run is in progress:**
     - `docker inspect` of the trial container (Mounts, NetworkMode);
     - one `docker exec` path search, as in S3;
     - write `AUDIT\R1_LIVE_AUDIT.md`.
   - If rubric/tests are visible → R0 kills the run, and E0 = `BLOCKED_FIREWALL`.
2. **FRESH:** same command, **without `--review`**, with `--task manufacturing_v1_01_je_completeness --tasks-dir <RUN\root_fresh>`.

After each run, write one row to `E0_STATE\COST_LEDGER.csv` (columns in §5) and apply the §3 stop rules.

### S6. Stage B (paid, R0)

**S6a. MERGE-AGENT on T1** (only if cumulative usage ≤ $2.50).

1. Build `RUN\root_merge\review_tasks\manufacturing_v1_01_je_completeness_review\` as a copy of the official review folder. Then:
   - **Workspace:**
     - create `environment\workspace\candidates\`;
     - W0 is the official review start workbook `je_completeness_workpaper.xlsx`, and W_fresh is the FRESH artifact from S5.2;
     - assignment: `int(sha256("manufacturing_v1_01_je_completeness|20261008").hexdigest(), 16) % 2 == 0` → W0 is `candidate_A.xlsx`, else W0 is `candidate_B.xlsx`. **Expected: W0 is `candidate_B.xlsx`**;
     - copy both candidates byte-for-byte;
     - replace the workbook at the artifact path with the **blank completion template**, taken byte-for-byte from `tasks\manufacturing_v1_01_je_completeness\environment\workspace\je_completeness_workpaper.xlsx`.
   - **`instruction.md`** (draft v0; it is a DRAFT-PARAM, tuned later on DEV). Replace the entire file with:

     ```
     Two candidate versions of `je_completeness_workpaper.xlsx` are in `candidates/` (`candidate_A.xlsx`, `candidate_B.xlsx`). Using `pbc_package/`, `direct_to_auditor/`, and `planning/`, compare them, keep the work the evidence supports, correct what it does not, and follow workbook procedures and Planning Context.

     Save one workbook to `/workspace/je_completeness_workpaper.xlsx`.
     ```

   - Record every diff and hash. Do **not** normalize xlsx metadata. Instead, record in the report whether the two candidates' `docProps` differ (file-level metadata only, not cell contents), as a known source-leak risk for DEV.
2. Run the B1-NEW command with `--tasks-dir <RUN\root_merge>`.

**S6b. T2 runs** (only if cumulative usage ≤ $3.00 after S6a): B1-NEW then FRESH, exactly as in S5, for `manufacturing_v1_01_accounts_receivable`.

### S7. Artifact checks ($0, R0)

For every run:
- the artifact exists;
- it opens with `openpyxl`;
- record the sheet names;
- record sha256.

**Never print or summarize cell values.** A run with no valid artifact gets status `INFRA_FAIL`, and is not retried unless §3 allows it.

### S8. Verification ($0, R3) → `VERIFY\`

1. **Token recompute.** From each run's trajectory, sum the per-call prompt, cached, completion and reasoning tokens.
   - cost = (prompt − cached) × $0.10/M + cached × $0.01/M + completion × $0.50/M;
   - this is the PREP-1 formula; prompt tokens include cached;
   - use the public snapshot from the `d4-price-snapshot` skill, run **today** (keyless).
2. **Reconcile three numbers per run:**
   - (a) the recomputed cost;
   - (b) the trajectory's own `cost_usd` (may be null if LiteLLM has no price for this model);
   - (c) the key `usage` delta from R0's receipts.

   Also call `/api/v1/generation` for **all** generation ids in the run if there are ≤ 60, otherwise a seeded random 60 (seed 20261010). Report `provider_name` counts and Σ `total_cost`.
3. **Forbidden-access scan.** Search each trajectory's tool commands for `tests/`, `rubric`, `template.xlsx`, `/logs/`, `find /` and `os.walk('/')`. Report hits with step ids. Do not dump command outputs.
4. Re-hash every artifact and every working-copy diff.
5. Write `VERIFY\E0_VERIFY.md` and `VERIFY\cost_recompute.csv`, ending with **VERIFIED / DISCREPANCY** per run.

---

## 5. Outputs

### `E0_STATE\COST_LEDGER.csv`

One row per paid step. Columns:

`step, condition, task_id, model_string, provider_names_seen, effort_requested, effort_evidence, max_tokens_passed, model_calls, tool_calls, prompt_tokens, cached_tokens, cached_pct, completion_tokens, reasoning_tokens, cost_traj_usd, cost_recomputed_usd, key_usage_delta_usd, wall_s, status, artifact_sha256`

### `E0_STATE\E0_REPORT.md`

1. **Verdict:** `E0 PASS` / `PASS WITH ISSUES` / `BLOCKED_INFRASTRUCTURE` / `BLOCKED_FIREWALL` / `ROUTE_PIN_FAILED`.
2. **Facts for PREREG v2-A,** each with a label (VERIFIED / REPORTED / INFERENCE / NOT RUN):
   - the exact commands;
   - source git hash and `repo_patch.diff` sha;
   - Harbor version;
   - Docker image ids;
   - actual provider;
   - effort evidence;
   - `max_tokens` actually passed (the FAB source sets none: say so);
   - cached %;
   - every fee type seen (cache, request, tool).
3. **$/run per condition:** B1-NEW, FRESH, MERGE-AGENT. Give per-run values and the median over runs, plus wall time, model calls and tool calls.
4. **Adjudication cost proxy** (INFERENCE). Report the FRESH runs' token share spent reading `pbc_package/` / `direct_to_auditor/` / `planning/`. Use tool-call counts and the tokens of the steps after those calls only. No content.
5. **Firewall:** S3 and S5 audit verdicts; forbidden-access scan.
6. **MERGE:** whether the two candidates' `docProps` differ (yes/no, field names only).
7. **Issues,** each one line: `[ID] | BLOCKER/MAJOR/MINOR | where | issue | proposed fix`. You propose; you do not decide.
8. **Spend:** key `usage` before and after; total.

### Packaging

- Write `E0_STATE\SESSION_RECEIPTS.json`.
- Assemble `<OUTPUT DIR>\PACKAGE\FAB_D4_E0\` (R0 is its sole writer) by **copying**:
  - all `E0_STATE\`, `AUDIT\` and `VERIFY\` files, **except `AUDIT\env_copy\`** (it contains FAB evidence data);
  - `RUN\repo_patch.diff`, `RUN\route_probe.json`, the root diffs;
  - the trajectories **only if** their total is ≤ 20 MB (otherwise a CSV of paths + sha256).
- **No workbooks and no repo copy** in the package; list workbook paths + sha256 instead.
- Then run:
  `python D:\GRADUATION_THESIS\FAB_D4_PLAN_CORE_2026-10-08\.agents\skills\d4-receipts-manifest\scripts\make_manifest.py <OUTPUT DIR>\PACKAGE\FAB_D4_E0 --zip <OUTPUT DIR>\_handoff\FAB_D4_E0_<YYYY-MM-DD>.zip`
  - The script refuses a zip inside the packaged folder, which is why the zip goes to `_handoff\`.
  - The script hashes everything in the folder, which is why only `PACKAGE\FAB_D4_E0\` is packaged.

### Final chat reply (≤ 150 words)

- zip path + sha256;
- verdict;
- provider seen + effort evidence;
- cached %;
- median $/run for B1-NEW / FRESH / MERGE-AGENT;
- total spend;
- blockers.

Then **STOP**. Do not start E1 or anything else. The owner relays the zip to Claude.
