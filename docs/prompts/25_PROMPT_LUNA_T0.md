# PROMPT: Codex executor gpt-6.1-terra, D4 T0 (E1 evaluator + E1b early measurement + E2 headroom), hard cap $33

> **Written by:** Claude (plan owner), 2026-10-19; **r2 2026-10-22 after the Sol T0 review (ruling `26`)**; **r3 2026-10-28: executor model `gpt-6.1-terra` and launch block pre-filled (ruling `33`); no change to PREREG `23`, backbone, judges, caps or steps**; **r4 2026-10-29: §7 pause, checkpoint and resume (operational only; no change to `23`)**. **Sent by:** the owner, only after Claude has frozen `23_PREREG_V2_T0_2026-10-19.md` (done: r3, 2026-10-22, S4 fixes per ruling `26` appendix 2) and filled its sha256 into the launch block (done).
> **Authority:** the frozen PREREG-T0 (`23`) decides; this prompt only operationalizes it. If they conflict, `23` wins → record the conflict in `DEVIATIONS.md` and STOP if the conflict affects a gate.
> **Why:** the professor approved the direction and asked for results ASAP (`22`). T0 measures (i) evaluator reliability (G1), (ii) what review fixes, misses and breaks, on luna and on 10 published reviewer models (RQ1a), (iii) shared errors between preparer and re-deriver (RQ1b), and (iv) headroom for EIR (G2).

---

## OWNER LAUNCH BLOCK (the owner fills this in; any blank line → STOP before Step 1)

```
D4_ROUTE              = openrouter
AGENT MODEL           = openrouter/openai/gpt-6-luna   (effort medium; provider pinned OpenAI)
JUDGE MODEL           = openai/gpt-5.6-luna            (official FAB judge; effort medium; provider pinned OpenAI)
JUDGE-2 MODEL         = anthropic/claude-sonnet-5.5    (sensitivity judge; provider pinned Anthropic)
EXECUTOR MODEL        = gpt-6.1-terra, reasoning effort "Max" (5 of 6 in the Codex UI; NOT "Ultra"; owner decision 2026-10-29), for R0 and EVERY subagent (owner, 2026-10-28, ruling 33 §5; record the actual model + effort in T0_STATE\SESSION_RECEIPTS.json)
KEY SOURCE            = FILE:D:\GRADUATION_THESIS\_keys\D4_T0.key   (outside the repo; one line: OPENROUTER_API_KEY=...; created by the owner on day D)
KEY                   = D4-T0, HARD credit limit $33.00
T0 HARD CAP           = $33.00   (report-and-stop at $26.40 cumulative)
T0 OUTPUT DIR         = D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_2026-10-29\   (day D = 2026-10-29; filled by the owner)
REPO_ROOT             = D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification
PREREG                = D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\docs\plan\23_PREREG_V2_T0_2026-10-19.md
PREREG SHA256         = f00c12e987b6bfde96ccd4cf426ce8f9ac4a0613aff3ec62720d2c85371d02f5   (23 r3, frozen 2026-10-22; also in docs\plan\23_PREREG_V2_T0_2026-10-19.sha256; mismatch -> STOP)
GRADERS (A5-05)       = (a-strict): exactly two graders. SV1 = Dat (owner), SV2 = Pai (partner)
THIRD OPINION         = none
OWNER WAIVER          = "Waive only AGENTS neutral-V2 contract check (owner, T0)"
```

---

## 0. Model policy, session and roles

**Model policy (r3, 2026-10-28, ruling `33` §5: executor only; the backbone and judges in the launch block are unchanged):**
- You run as the launch block's EXECUTOR MODEL (`gpt-6.1-terra`) at effort "Max" (5 of 6). "Ultra" is not required; Max is the owner's choice, not a deviation.
- Persistent memory: the owner attests in the launch message that "Use memories" and "Generate memories" are OFF. If no memory summary is visible in your context, accept that attestation, record it in `SESSION_RECEIPTS.json`, and continue.
- **Do not try to verify model, effort or memory settings yourself.** Never open other chats, chat titles or summaries, app or computer-use instructions, or any file outside §1.1 and this OUTPUT DIR for that purpose. Record the owner's attestations as `OWNER_ATTESTED` and continue.
- Every subagent MUST use the same model and effort. If the platform cannot guarantee that, use the fallback below; never mix models across roles.
- Fallback, only if `gpt-6.1-terra` is unavailable in Codex: `gpt-6-luna`, effort max, for every role. Record which one ran.
- **R-EVAL must be a separate subagent context.** If the platform cannot provide a separate R-EVAL context, or cannot guarantee model and effort for it, do **not** do the role yourself: stop with `BLOCKED_FIREWALL` before the first hidden read (`23` §8.1). The "do that role yourself, sequentially" fallback is allowed only for R-AUDIT and R-VERIFY, which never touch rubric, tests or FINAL.
- No recursive spawning. At most 3 subagents at once.
- Context separation is a procedural measure, not OS-level isolation.

**Session:**
- New Codex thread; persistent memory OFF.
- Prepend `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md` (sha256 `97c5438d3c61ca34960a79512730a36f4632127be55a2d55e30c676c2df94b8a`).
- Its rules apply, except for the overrides in §1. Any other conflict → STOP and report.

**Roles.** Each folder has exactly one writer.

| Role | Folder (sole writer) | Job | Spends money? |
|---|---|---|---|
| **R0 COORDINATOR** (you) | `T0_STATE\`, `RUN\`, `SHARE_TO_BUILD\`, `PACKAGE\` | Step 0; working copies; route probes; **all agent runs**; shared spend ledger; report; packaging | Yes: agent runs and route probes only, through the shared ledger |
| **R-EVAL** (subagent, separate context) | `EVAL\`, `SEALED_FINAL\`, `HUMAN\OUT\`, `VERIFY_IN\` | Judge toolchain; every judge call (both judges); cohorts; metrics; human packets; the de-rubricked verifier package; gate computation | Yes: judge calls only, each one admitted by R0's `reserve()` (R0 is the **sole** ledger writer) |
| **R-AUDIT** (subagent) | `AUDIT\` | Firewall audit; E1b replays and replay fidelity; DEV export scan and receipts; forbidden-access scan of trajectories | No |
| **R-VERIFY** (subagent) | `VERIFY\` | Independent recompute of costs, cohorts, CR/KR, H_CR, G_R, LB80 and gate outcomes from `VERIFY_IN\` and the label files | No. Free metadata endpoints only (`/api/v1/key`, `/api/v1/generation`) |
| **Owner / graders** | `HUMAN\IN\` | Human labels: SV1 and SV2 only (plus the optional third opinion); the `SV2_PREGRADE_SNAPSHOT` drop | n/a |

**Firewall between roles:**
- **Only R-EVAL** may open `tests\`, `rubric.json`, or judge outputs, requests and reasons.
- R0, R-AUDIT and R-VERIFY never open rubric or tests. R-VERIFY reads only `VERIFY_IN\` (the de-rubricked package, `23` §8.3) and the label files.
- **FINAL:** only R-EVAL, only through a **script process**. Every FINAL request, cache, report, stdout, stderr and error log stays under `SEALED_FINAL\`. No FINAL rubric or verdict enters any LLM context; R-EVAL's context receives only the exit code and `SEALED_FINAL\AGGREGATES.json`. R-VERIFY may hash `SEALED_FINAL\` and read only `AGGREGATES.json`.
- No hidden content flows from R-EVAL back to R0 or to any builder.
- Nothing in `SHARE_TO_BUILD\` may contain a score, verdict, rubric excerpt, or any file derived from them. The package **contains no scores** and goes through the export gate (S5).
- `ACCESS_LOG.csv` records requests, cache, reports and every export, not only score files.

**Independence:** R-VERIFY writes its own recompute files **before** reading R-EVAL's gate numbers.

---

## 1. Owner-authorized overrides of the executor contract (exhaustive list)

| Contract clause | Override for T0 only |
|---|---|
| 1. Step 0 "auto-loaded AGENTS.md is neutral V2" | **Waived.** `D:\GRADUATION_THESIS\AGENTS.md` belongs to another project. Ignore it entirely: **no Groq, no key rotation**. Record the waiver string verbatim in `T0_STATE\SESSION_RECEIPTS.json` |
| 3. Authority | `23` (frozen) + this prompt + the D4 repo skills in `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\.agents\skills\` |
| 4. Write scope | Only inside the T0 OUTPUT DIR. Read-only: the source paths in table §1.1 (P01-P12). **Copy** scripts out; never write into those folders |
| 7. Providers and spend | Paid calls only to the three models in the launch block, only via OpenRouter, provider pinned, `allow_fallbacks = false`. **No other model. No fallback model** |
| Secrets | The key comes **only** from the launch-block KEY SOURCE. Never read any other `.env` (`shared_runtime\.env`, `AUTO_69_R417_CODEX\.env`, ...). If KEY SOURCE is a FILE, only the launcher reads that single owner-designated file and passes the key through the environment; every caller stays env-only. Never print, log, echo or put the key on a command line. Child processes get it through their environment only |
| Docker | Allowed. At most **2** agent containers and **2** replay/recalc containers at a time. Never stop, restart, reset or prune Docker. Never remove images or containers that T0 did not create. Label every T0 container `d4t0=1`. If Docker is down, start Docker Desktop once and poll ≤ 5 min; still down → `BLOCKED_INFRASTRUCTURE` |
| `pip`/`uv` | `uv sync` inside the working copies is allowed |

### 1.1 Source paths (= `23` §1.2; S3-10)

`REPO_ROOT = D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`. Use these paths only. Old relative forms (`PREP1\...`, `FAB_*\...`) are not valid inputs.

| ID | Content | Path |
|---|---|---|
| P01 | Split manifest | `REPO_ROOT\evidence\PREP1\SPLIT\SPLIT_MANIFEST_DRAFT.json` |
| P02 | FAB repo (source commit) | `REPO_ROOT\runs\FAB_GATE_M1_2026-10-05\repo\` |
| P03 | FAB data (`tasks\`, `review_tasks\`, `data\review.parquet`) | `REPO_ROOT\runs\FAB_GATE_M1_2026-10-05\data\fab\` |
| P04 | Published review trajectories (450) | `REPO_ROOT\runs\FAB_GATE_M1_2026-10-05\data\traj\review\` |
| P05 | E0 patches | `REPO_ROOT\runs\FAB_D4_E0_2026-10-11\RUN\` (`repo_patch.diff`, `harbor_patch.diff`, `fix_dockerfiles.py`) |
| P06 | P0 A3 judge toolchain | `REPO_ROOT\runs\FAB_P0_2026-10-06\A3_JUDGE\scripts\` |
| P07 | W0 recalc cache | `REPO_ROOT\runs\FAB_P0_2026-10-06\A3_JUDGE\work\recalc_cache\` |
| P08 | P0 A1 replay toolchain (incl. `04_tiers.py`) | `REPO_ROOT\runs\FAB_P0_2026-10-06\A1_REPLAY\scripts\` |
| P09 | P0 A1 replay Docker | `REPO_ROOT\runs\FAB_P0_2026-10-06\A1_REPLAY\docker\` |
| P10 | Executor contract (outside the repo, read-only) | `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md` |
| P11 | D4 skills (incl. `d4-receipts-manifest\scripts\make_manifest.py`) | `REPO_ROOT\.agents\skills\` |
| P12 | E0 firewall-audit procedure | `REPO_ROOT\docs\prompts\10_PROMPT_LUNA_E0_SMOKE.md` |

**Every command below states its cwd.** Record the resolved absolute path of each source in `T0_STATE\RECEIPTS.csv`. A missing path means STOP; never search for a similar file.

---

## 2. Step 0 (must pass before anything else)

1. Confirm there is no `memory_summary` or inherited memory. Record the waiver.
2. The launch block is complete.
3. The key is **present**: test existence only.
4. **Verify paths and sha256.** Check that every path P01-P12 in §1.1 exists (existence only). Then verify sha256. Any missing path or mismatch -> STOP.

   | File | sha256 |
   |---|---|
   | Executor contract (P10) | as in §0 |
   | PREREG `23` | the external file `docs\plan\23_PREREG_V2_T0_2026-10-19.sha256` **and** the launch block; both must equal the computed hash |
   | Split manifest (P01) | `a0357c8c93aab8e19f40b990f984b7d02f977003e100da636e61318e76817f97` |
   | `repo_patch.diff` (P05) | `e863e5e9c0b6cdd79c1c391144f4733e6388f782308d64657ac5f161ffca161f` |
   | `harbor_patch.diff` (P05) | `11e04e0c30fb17f8ba8fd60b42cbc3745c399154cd4f46d1487321697acfc554` |
   | `fix_dockerfiles.py` (P05) | `27fa7ea523352eb0311b563b4e038f6ad2bad68a3dcf33156df72e47fcc57fc7` |

5. **Tools:** `docker info`, `uv --version`, `git --version`.
6. **Images.** Check that `fabp0-replay:1` and `ofthemachine/libreoffice@sha256:cae768c2894b62c9de030b6f91b704408b7a9d9b1d20a64c2de4ba05acd4e0cc` exist.
   - If `fabp0-replay:1` is missing, build it from P09 (`...\A1_REPLAY\docker\`) as `d4t0-replay:1`.
   - Record image ids.
7. **Key check.** `GET https://openrouter.ai/api/v1/key` → record `limit`, `limit_remaining` and `usage` (numbers only).
   - **If `limit` is null or > 33.00 → STOP.**
8. **Split.** From the manifest, count the review tasks: DEV = 8, PILOT = 15, FINAL = 22. Any mismatch → STOP.
9. **Create the OUTPUT DIR.**
   - Folders: `T0_STATE\`, `RUN\`, `EVAL\`, `SEALED_FINAL\`, `HUMAN\OUT\`, `HUMAN\IN\`, `AUDIT\`, `VERIFY_IN\`, `VERIFY\`, `SHARE_TO_BUILD\`, `PACKAGE\`, `_handoff\`.
   - Files: `T0_STATE\RECEIPTS.csv`, `T0_STATE\DEVIATIONS.md`, `T0_STATE\ACCESS_LOG.csv`, `T0_STATE\SPEND_LEDGER.csv`.
10. **Firewall capability check** (`23` §8.1). Confirm the runtime can (a) give R-EVAL a separate subagent context and (b) run a script whose output goes to files under `SEALED_FINAL\` and does not return to any LLM context. If not -> `BLOCKED_FIREWALL` now, before any hidden read.

---

## 3. Caps and stop rules (= `23` §7)

| Rule | Value |
|---|---|
| Hard cap | $33.00 (key limit **and** you) |
| Shared ledger | `T0_STATE\SPEND_LEDGER.csv`, one ledger for R0 and R-EVAL. **Every** paid attempt (probe, agent attempt, judge vote request, retry, judge-2) is written `RESERVED` (with its cost ceiling) before it is sent and `SETTLED` after. Reconcile by `generation_id` via `/api/v1/generation`. The key `usage` before/after delta is only a reconciliation total; never use it to attribute cost to a run or a vote |
| Ledger writer | **R0 only.** R-EVAL requests every reservation through R0's `reserve()`. Check-and-reserve and settle are one transaction under a file lock; retries go through the same transaction (`23` §7.1) |
| Holds | Stage `HOLD` rows from `23` §7.2: E1 $8.2, PRE1-R $4.1, E2 agents $3.5, E2 judge $6.2, judge-2 $3.0. S = settled, F = ceilings of in-flight REQ rows, H = remaining holds |
| Admission | A REQ with ceiling r in stage X is admitted only if `S + F + H + max(0, r - h_X) <= $26.40` (h_X = remaining hold of X); min(r, h_X) moves from the hold to F (no double counting). E1b has no hold: admitted only if `S + F + H + r <= $26.40`. Settle returns (ceiling - actual) to the open hold of X, else to free headroom. Closing a stage releases its hold; the PRE1-R hold is released when G1(a)/(b) pass on PRE-1. Log every hold create/move/release |
| Item in progress | A request or run that already has a `RESERVED` row. The <= $3 completion allowance applies only to the remaining cost of reserved-but-unfinished requests. Never open a new reservation after the threshold; then go to S11 -> S12 |
| Soft caps | E1 $12.30 (includes the conditional PRE1-R; = 8.2 + 4.1) · E2 agents $5 · E2 judge $8 (k = 3) · judge-2 $3 · E1b = the remainder at the moment it opens (r1: $8). Reaching a soft cap stops that item; record it |
| Reserve order | E1 (the PRE1-R reserve is held until G1(a)/(b) pass) -> E2 agents + E2 judging -> **judge-2 reserved in full ($3) before E1b opens**. E1b uses only the remainder: DEV first, PILOT best-effort, cut by the all-or-nothing-per-model rule, coverage reported |
| If estimates stop fitting | Shrink the E1b soft cap first. Never cut E1, E2 or judge-2 |
| Before every paid batch | Read `/api/v1/key`. If `limit_remaining` < $1.50 -> do not start |
| Single agent run | Reserve $1.50 per attempt. Usage > $1.50 -> stop after that run and report |
| Provider errors | 401/402/403 or any other fatal HTTP error -> STOP the whole campaign (no further reservation). 429/5xx -> one retry layer, at most 2 HTTP attempts per vote position (`23` §2); agent: one whole-run retry of the **same slot**, only if no artifact |
| Forbidden | `--grade`; any model or provider not in the launch block; any FINAL agent run; any E1b replay **grading** of FINAL tasks; opening `SEALED_FINAL\` contents in any LLM context |

All dollar figures are INFERENCE (`23` §7.2). E1 measures real tokens and requests and updates the worksheet (`23` §7.3) before the next paid batch.

---

## 4. Steps

### S1. Working copies ($0)

**R0: FAB repo.**
1. Copy P02 (`REPO_ROOT\runs\FAB_GATE_M1_2026-10-05\repo\`) to `RUN\repo\`, excluding `.venv`, `jobs`, `artifacts`, `experiments`. Skip any `.env` **by name**, without opening it. Record the source `git rev-parse HEAD` (cwd = the source repo).
2. Run `uv sync` (cwd = `RUN\repo\`).
3. Apply E0's `repo_patch.diff` (P05) (cwd = `RUN\repo\`).
4. Re-apply the Harbor stdin patch `harbor_patch.diff` (P05, I-02) to the Harbor package installed in the new venv (cwd = `RUN\repo\`; record the resolved package path).
5. Record both diffs. If either differs from E0's, explain why in `DEVIATIONS.md`.

**R0: recorder (I-04, `23` §1.1).**
- Make a minimal change in the agent's model-call layer that appends `{call_index, generation_id, provider}` to a JSONL in the run's log folder. No change to prompts, parameters or behaviour.
- Save the diff + sha. If this is impossible without behaviour change, skip it and use `PROVIDER_BY_WINDOW` later.

**R0: dataset roots.** Copy byte-for-byte from P03 (`REPO_ROOT\runs\FAB_GATE_M1_2026-10-05\data\fab\`), keeping original folder names.

| Root | Contents | Changes |
|---|---|---|
| `RUN\root_review\` | the 23 DEV + PILOT **review** task folders + their `inputs\` binders | Dockerfile pin `deb13u6 → deb13u8` (I-01), diff per file |
| `RUN\root_fresh\` | the 23 DEV + PILOT **completion** task folders + their `inputs\` binders | the same pin change; plus append exactly one final line to `instruction.md`: `Reconstruct the workpaper independently from the evidence.` |

- Keep `tests\` byte-identical. R0 never opens it; the harness reads it itself (`build.py:prepare`).
- No FINAL task folders in `RUN\`.

**R-EVAL: judge toolchain.**
(cwd for every command in this block = `EVAL\`)
1. Copy P06 (`...\A3_JUDGE\scripts\`) to `EVAL\scripts\`.
2. **Replace `fab_env.load_env()`** with an env-only loader. It must never open any `.env`. The caller reads the key from the environment only. If KEY SOURCE is a FILE, only the launcher reads that one owner-designated file and passes the key through the environment.
3. Re-point every path into the OUTPUT DIR (absolute paths).
4. Add a `--no-gating` (symmetric) mode and a gated mode to the POST grader. Gated mode re-judges only changed fingerprints, with **k = 1**; unchanged fingerprints inherit.
5. Implement the vote rules of `23` §2: **k = 3 fixed independent POST votes** for E2 and B0-REJUDGE (no sequential stop, no comparison with PRE, no inheritance), consensus, OVERSIZE, and **exactly one retry layer** (at most 2 HTTP attempts per vote position).
6. Route every paid call through the **shared spend ledger** (reserve -> send -> settle, `23` §7.1). It also checks the key before and after as reconciliation only, and enforces §3.
7. Copy the W0 recalc cache (P07) into `EVAL\`.
8. **S1 preflight checklist** (S3-11). Record each result in `T0_STATE\RECEIPTS.csv`. All must pass before the offline tests:
   - (a) `python -m py_compile` (or `ast.parse`) on every copied script, **without importing or running data**. Known issue: `A3_JUDGE\scripts\run_step.py` line 50 has a SyntaxError (unterminated f-string). Fix it in the copy only; record the diff;
   - (b) provider order and fallback pinned on every judge call (`provider.order` + `allow_fallbacks = false`, plus `require_parameters`); the source `regrade.py` sets only `require_parameters`;
   - (c) the `generation_id` of every call is kept in the vote log;
   - (d) exactly one retry layer: the source has a 3-attempt loop in `regrade.py` and a further loop in `grade_post.py` (up to 6 HTTP attempts per vote). Remove the nesting; at most 2 attempts in total per vote position;
   - (e) a fatal HTTP error (401/402/403) propagates a STOP to the whole campaign and is not swallowed by any caller;
   - (f) usage is recorded as soon as a response is received, even if JSON parsing fails afterwards;
   - (g) the key comes from the environment only (step 2);
   - (h) (a)-(g) are verified with a **transport mock** (no network), injecting a parse failure, 429, 5xx and 402, before any live probe.
9. Run the offline tests (copies of `test_regrade_offline.py` and `test_offline_p0.py`, plus the mock tests of step 8h). **All must pass** before any paid judge call.
10. Record every diff.

**R-AUDIT: replay toolchain.**
1. Copy P08 (`...\A1_REPLAY\scripts\`) to `AUDIT\replay\scripts\`. The fidelity tiers of `23` §4.1 reuse the checks already in `04_tiers.py` (copy only; do not write into P08).
2. Re-point `common.py` and the scripts to the OUTPUT DIR and to read-only inputs.
3. Container prefix `d4t0-`, label `d4t0=1`, `--network none`.
4. **Never write into P0 folders.**

**R0: no-model harness check.** Run `uv run fab run --agent nop` (cwd = `RUN\repo\`) on one DEV review task and on one DEV completion task. Record the status.

### S2. Firewall audit ($0, R-AUDIT) → `AUDIT\FIREWALL.md`

Same procedure as E0 S3 (P12, `docs\prompts\10_PROMPT_LUNA_E0_SMOKE.md` §4 S3), on one DEV review environment and one DEV completion environment:
- mounts;
- `verifier.disable`;
- path search for `tests`, `rubric`, `template.xlsx`, `solution`, `gold`, `trajectory`;
- a network test, which **must fail**.

**Verdict:** `FIREWALL_OK` or `BLOCKED_FIREWALL`. Blocked → STOP before any paid call.

### S3. Route probes (paid, < $0.03 total)

Every probe is reserved and settled in `T0_STATE\SPEND_LEDGER.csv` (§3).

- **R0, agent:** as E0 S4. Three probes `Reply with the single word OK.` through the harness LiteLLM path, with `D4_EXTRA_MODEL_KWARGS = {"extra_body": {"provider": {"order": ["openai"], "allow_fallbacks": false}}}`.
- **R-EVAL, judge:** one probe through the judge caller (OpenAI pin).
- **R-EVAL, judge-2:** one probe (Anthropic pin).

For each probe:
- record the generation id;
- `GET /api/v1/generation` → provider, tokens, cost;
- the provider must be the pinned one, else STOP: `ROUTE_PIN_FAILED`. Never change silently;
- effort evidence: reasoning tokens > 0, otherwise record `EFFORT_NOT_VERIFIED` and continue.

### S4. E1 (R-EVAL; `23` §3)

1. **PRE-1 (45 W0, k = 3), run as script processes (`23` §8.1).**
   - First the DEV + PILOT part (23 W0), writing to `EVAL\`, with exactly the code that will later run on FINAL.
   - Then the FINAL part (22 W0) as a **script process** launched by R-EVAL. Every request, cache, report, stdout, stderr and error log goes under `SEALED_FINAL\`; redirect stdout/stderr to files there. R-EVAL's context receives only the exit code and `SEALED_FINAL\AGGREGATES.json`.
   - `AGGREGATES.json` contains exactly: strict-pass counts under /45 (je_risk UNDETERMINED = FAIL) and under /44; mean partial; pooled flip rates by class.
   - If the script fails, do not read FINAL logs in any LLM context; diagnose on DEV data. If the boundary cannot be enforced -> `BLOCKED_FIREWALL` before the first hidden read.
2. **PRE-2:** 23 DEV + PILOT W0, k = 3, independent cache / repeat offset.
3. **Compute:**
   - flip rate by class (descriptive; used to update the worksheet, **not** to choose k: k is fixed at 3 for decision contrasts);
   - δ_noise;
   - the symmetric cohort;
   - G1(a)/(b).

   **Downstream baseline (S3-13):** PRE-1 (DEV + PILOT part) with PRE-2. If (a) or (b) fails, run **one** fresh 45-W0 pass **PRE1-R** at k = 3 under the same boundary and recompute on the pair PRE1-R vs PRE-2 only, **never** pooled with PRE-1. PRE1-R then **replaces** PRE-1 and **every derivative** (cohort, δ_noise, CALIB key, packets) must be rebuilt. Keep both receipts. Never pick the better-scoring pass outside this rule. Still failing -> `BLOCKED_EVALUATOR`: stop all judging and continue only S5 runs and S7 replays.
4. **Worksheet update (`23` §7.3, S3-12):** from the PRE passes, record real tokens and requests per workbook, update the cost and ETA table, and report it in `T0_STATE\WORKSHEET.md` **before** opening the next paid batch.
5. **B0-REJUDGE:** 23 W0 at **k = 3 fixed**, cache namespace independent of PRE.
6. **SV2 snapshot gate (`23` §6.2).** The owner drops `SV2_PREGRADE_SNAPSHOT` into `HUMAN\IN\SV2_PREGRADE_SNAPSHOT\` (all method/baseline parameters and code SV2 wrote: decision rules, B3 baseline, fault-injector config, prompts). R0 computes its sha256 and logs a receipt in `T0_STATE\RECEIPTS.csv`. **Do not issue any packet to SV2 (including CALIB) until that receipt exists.**
7. **Human packets, wave 1 (CALIB only).** Write `HUMAN\OUT\CALIB\` (§5) with `MANIFEST_CALIB.csv` and the flag file `HUMAN\OUT\READY_CALIB.flag`.
   - **`CALIB_POOL` first (`23` §3.4, S4-01):** right after the downstream baseline is fixed and before any packet is drawn, draw once 20 DEV (task_id, criterion_id) pairs, seed 20261019, sorted order: first 10 = CALIB, next 10 = CALIB-R (locked even if unused). Remove `CALIB_POOL` by definition from the G1C population and the G2 frame, identically for judge, humans, N_s, numerators, denominators and CI.
   - CALIB = the **same** 10 DEV items for both graders. Key built by R-EVAL from rubric + evidence, labelled "AI-built key".
   - **G1C** (30 semantic items, stratified 15/15, seed 20261019, from the symmetric cohort minus `CALIB_POOL`; a short stratum takes all; total < 30 -> `BLOCKED_EVALUATOR`, never redraw) is built now but **released to a grader only after that grader's CALIB is scored and passed** (S9, S10).
   - G1C and G2 **may** overlap (re-labelled blind in G2; G1C labels never reused; report the overlap count). R-EVAL checks, by base pair (task_id, criterion_id), that `CALIB_POOL` ∩ (G1C ∪ G2) is empty before any release. Non-empty = execution bug -> STOP and report; never rebuild a packet.

### S5. E2 agent runs (R0; `23` §5.1). Starts right after S3, in parallel with S4

- **Schedule first.** Before the first dispatch, write and freeze `T0_STATE\SCHEDULE_E2.csv` with 69 slots (task × {B1-NEW, FRESH = seed_slot 1, FRESH-s2 = seed_slot 2}) in the order `random.Random(20261019).shuffle(sorted(slots))`. Each row's `condition` and `seed_slot` are **immutable** from then on.
- **Commands** (as E0; **never `--grade`**; cwd = `RUN\repo\`):
  - B1-NEW: `uv run fab run --model openrouter/openai/gpt-6-luna --reasoning-effort medium --review --task <task>_review --tasks-dir <RUN\root_review> --max-model-calls 200 --n-attempts 1 --num-workers 1`
  - FRESH / FRESH-s2: the same, without `--review`, with `--task <task> --tasks-dir <RUN\root_fresh>`.
- **Slot rule (S3-04).** "First valid" applies only across **at most 2 attempts of the same slot**. If both attempts fail, the slot stays W0 with `INFRA_FAIL`. **FRESH-s2 never substitutes FRESH and never enters G2** (it is used only for RQ1b). Log every attempt, including failed ones, with cost and order.
- Reserve $1.50 in the ledger before each attempt; settle after. After each run, write a ledger row (§6) and apply §3.
- **DEV export gate (S3-03).** When all 24 DEV slots are done (valid or `INFRA_FAIL`):
  1. R-AUDIT scans the candidate DEV artifacts (workbook outputs, trajectories, logs, T/D/P/W0 of DEV) for forbidden-access traces and for any score, verdict, rubric or verifier text; hits go to `AUDIT\QUARANTINE\` and are not exported. `tests\` and `rubric.json` are never candidates.
  2. R-AUDIT writes `AUDIT\EXPORT_ALLOWLIST_<n>.json` (file + sha256) and the receipt `AUDIT\EXPORT_RECEIPT_<n>.json` (time, list, scan result).
  3. R0 copies **only the allowlist** into `SHARE_TO_BUILD\DEV\` with a sha manifest. The package **contains no scores**; never add any. Write `SHARE_TO_BUILD\READY_DEV.flag`.
  4. Repeat steps 1-3 before every later export. The builder starts in a **fresh context**.
  5. Log every export in `ACCESS_LOG.csv`.

### S6. E2 judging (R-EVAL; `23` §5.3)

- Start after S4 step 3 has passed G1(a)/(b).
- Grade every request of all 69 outputs in **symmetric** mode with **k = 3 fixed** independent votes (no stopping, no comparison with PRE, no inheritance).
- Compute everything in `23` §5.4 and the CIs of §5.5.

### S7. E1b(a) (`23` §4.1)

**R-AUDIT** (replays cost $0 and may run in parallel with paid steps):
1. Replay the 80 DEV published review trajectories, then the 150 PILOT ones (<= 2 containers).
2. Apply the fidelity tiers of `23` §4.1 (all commands executed and not skipped, container completed, workbook readable, write detected by static `wpdetect` **and** hash change, stdout read-back after the last write if present): `REPLAY_OK_FULL`, `COMMAND_FIDELITY_ONLY`, `REPLAY_FAIL`. Label identical reproduced nonzero write failures `WRITE_FAIL_REPRODUCED`. Do not drop a valid no-op only because the workbook is unchanged.
3. Write `AUDIT\replay_fidelity.csv` (model, task, n_cmds, exit-code agreement, write-cmd status, tier, provenance, integrity flag) and the workbooks.

**R-EVAL** (paid grading opens only when the ledger shows E1 and E2 judging done or fully reserved **and judge-2 reserved in full**):
1. Grade the `REPLAY_OK_FULL` workbooks in **gated** mode (unchanged fingerprint inherits; changed request gets **k = 1**). DEV first, all 10 models. Label every gated table "descriptive, higher noise (k = 1)"; never mix with symmetric tables. Report inherited / changed / UNSCORED counts.
2. Then PILOT in the order `random.Random(20261019).shuffle(sorted(models))`, all-or-nothing per model, within the E1b remainder, until the report-and-stop mark. Report coverage if cut.
3. `COMMAND_FIDELITY_ONLY` workbooks: grade last, only if money remains; report separately as sensitivity.
4. Recompute luna B1-NEW offline under the gated rule ($0), using the single vote designated in `23` §4.1.
5. **Main RQ1a table** on the intersection of tasks/criteria eligible for all compared models, with luna on the same set; add coverage, exclusions, integrity-flag sensitivity and the missing-data bounds of `23` §4.1. If the intersection is below the threshold in `23` §4.1, publish per-model conditional tables only: no ranking, no range.

**Never replay-grade FINAL.**

### S8. G2 review items (R-EVAL; `23` §5.6)

1. Build the strata FB / BF / CTRL from the G2 frame (error cohort minus `CALIB_POOL`) and lock their sizes N_s. Sample per `23` §5.6: a direction stratum with N_s <= 30 is a census, otherwise 30 items with seed 20261019; CTRL = 20 agreement controls. Write `EVAL\G2_SAMPLING.json` (strata sizes, inclusion probabilities, weights).
2. Run judge-2 on all selected items (already reserved).
3. Write `HUMAN\OUT\G2\` (§5, with `MANIFEST_G2.csv`) and `HUMAN\OUT\READY_G2.flag`. G2 is released to a grader only after that grader's CALIB is passed.

### S9. Wait for human labels (per wave)

Waves: (1) CALIB; (2) after CALIB is scored, G1C + G2 for the graders who passed (and CALIB-R for one who failed).

When a wave's packets are written and every other step is done or capped:
- write `T0_STATE\WAITING_FOR_LABELS.md` (wave, counts per packet, expected minutes);
- end your turn with a <= 80-word chat message that says which packets are waiting.

The owner drops label CSVs into `HUMAN\IN\` and replies `LABELS READY`. Then R-EVAL checks schema and item_id coverage against the manifest. A missing or wrong-schema packet -> ask for **one** resubmission (update `WAITING_FOR_LABELS.md`); still failing -> `BLOCKED_EVALUATOR`, and that grader's labels cannot support GO. Then continue with S10.

### S10. Gates and RQ1 tables (R-EVAL)

1. **Calibration:** >= 8/10 per grader, κ. A grader who fails gets one CALIB-R packet (the second 10 of `CALIB_POOL`); failing again -> `BLOCKED_EVALUATOR` for that grader. Only labels from graders who passed are accepted. CALIB and CALIB-R items are excluded from G1C and G2.
2. **G1(c):** reconciled human label vs judge, >= 24/30, Clopper–Pearson. Unresolved items count as disagreement. The optional third opinion applies only to UNRESOLVED DEV/PILOT items and only if that person passed CALIB.
3. **G2:** apply `23` §5.6–§5.7 exactly (census vs sample route, the consistent per-task estimator, PRE rejected leaves the denominator, item states COMPLETE/PARTIAL/MISSING, R+ and R− completions found exactly by Dinkelbach with the **full** gate (point estimate + CI + §5.7 conditions) computed in each scenario, FSRM only with three reconciled human labels, the separate G_R rule, the judge-sensitivity flag). No discretion. Outcome per route: GO / INCONCLUSIVE / NO-GO / BLOCKED.
4. **RQ1a tables:** luna B1-NEW, both symmetric and gated; 10 models, gated, on the common intersection (`23` §4.1).
5. **RQ1b tables** (`23` §4.2).

### S11. Verification (R-VERIFY) → `VERIFY\`

1. From `VERIFY_IN\` and the human label CSVs only, recompute:
   - cohorts;
   - CR/KR of B1-NEW, FRESH and B0-REJUDGE;
   - H_CR, G_R, both LB80s (with the `23` §5.6 estimator);
   - G1(c);
   - the G2 outcomes.

   `VERIFY_IN\` (built by R-EVAL, `23` §8.3) holds raw votes with pass/request/rep/ID, deterministic and judge-skipped outcomes, run ledger/status, eligibility, cohort provenance, A/B mapping version and sampling weights. It never holds request text, judge reasons, rubric or raw FINAL. **Write the recompute files before opening R-EVAL's gate numbers.**
2. Then compare with R-EVAL. Every gate gets **VERIFIED** or **DISCREPANCY**.
3. **Costs:** reconcile `SPEND_LEDGER.csv` with `/api/v1/generation`. For <= 60 generation ids per condition, take all; otherwise a seeded sample of 60 (seed 20261010). The key-usage delta is only the reconciliation total.
4. **Forbidden-access scan** of all 69 agent trajectories (as E0 S8.3).
5. **Hashes:** re-hash all artifacts, diffs and export receipts. Hash `SEALED_FINAL\` (do not read it) and check that `AGGREGATES.json` holds only the permitted fields.

### S12. Report and package (R0)

- Write `T0_STATE\T0_REPORT.md` with the sections of `23` §9, plus `ISSUES` (`[ID] | BLOCKER/MAJOR/MINOR | where | issue | proposed fix`; you propose, Claude decides).
- **Copy into `PACKAGE\FAB_D4_T0\`:**
  - `T0_STATE\` (incl. `SPEND_LEDGER.csv`, the `SV2_PREGRADE_SNAPSHOT` receipt), `VERIFY\`, `AUDIT\FIREWALL.md`, `AUDIT\replay_fidelity.csv`, `AUDIT\EXPORT_RECEIPT_*.json`;
  - from `EVAL\`: cohorts, vote and label CSVs, metric tables (DEV/PILOT only);
  - `SEALED_FINAL\AGGREGATES.json` + the hash of `SEALED_FINAL\`;
  - all diffs.
- **Do not package:** workbooks, binders, repo copies, `SEALED_FINAL\` contents. List them as path + sha256 instead.
- Run `python D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\.agents\skills\d4-receipts-manifest\scripts\make_manifest.py <OUTPUT DIR>\PACKAGE\FAB_D4_T0 --zip <OUTPUT DIR>\_handoff\FAB_D4_T0_2026-10-29.zip` (cwd = `<OUTPUT DIR>`).

**Final chat reply (<= 200 words):**
- zip path + sha256;
- G1 verdict;
- G2 per route;
- luna B1-NEW CR/KR;
- the 10-model CR/KR range (only if the common intersection is large enough; otherwise say "per-model tables only");
- total spend;
- blockers.

Then **STOP**. The owner relays the zip to Claude.

---

## 5. Human packets (R-EVAL writes; graders never see condition names)

Graders are exactly SV1 and SV2 (plus the optional third opinion, UNRESOLVED DEV/PILOT items only, never FINAL).

**Each packet folder contains:**
- `CODEBOOK.md`: one page, from the FAB judge instructions — what PASS means for a criterion, how to use the evidence, UNSURE allowed;
- `ITEMS.html` + `ITEMS.csv`. Each item has:
  - item_id, task_id (DEV/PILOT only);
  - the criterion text;
  - the relevant cells, exported as small tables. For G2: W0, "Version 1" and "Version 2", in seed-20261019 random order;
  - the binder paths of the evidence to consult;
- `MANIFEST_<packet>.csv`: the list of item_ids (used for the empty-intersection check and the schema/coverage check);
- `LABELS_TEMPLATE_<grader>.csv`:
  - G1C / CALIB columns: `item_id, grader_id, label(PASS/FAIL/UNSURE), minutes, note`;
  - G2 columns: `item_id, grader_id, pre_label, v1_label, v2_label, minutes, note`.

**Release rules:** CALIB goes first. G1C and G2 are released to a grader only after that grader's CALIB is scored >= 8/10. Calibration items and retries (CALIB, CALIB-R) never appear in G1C or G2.

**Reconciliation:** after both graders have labelled independently, they fill `RECONCILED_<packet>.csv` together. Items they cannot agree on -> `UNRESOLVED`. A third opinion may resolve an UNRESOLVED DEV/PILOT item only if that person passed CALIB >= 8/10; otherwise the item stays UNRESOLVED.

**Label rules:**
- Labels are typed by the graders only. You never pre-fill a label.
- The key in `CALIB` stays sealed (`HUMAN\OUT\CALIB\_key\`, readable by R-EVAL only) until both CALIB files are in `HUMAN\IN\`.
- Graders pass no PILOT criteria, scores, packets or comments to any builder session (`23` §6.2).

## 6. Ledgers

**`T0_STATE\SPEND_LEDGER.csv`** (written by R0 only; R-EVAL requests via `reserve()`) has columns `ledger_id, ts, actor, requested_by, row_type(HOLD|REQ), stage, kind(probe|agent|judge|judge2|retry), ref, status(HELD|RESERVED|SETTLED|RELEASED|CANCELLED), reserved_usd, hold_remaining_usd, settled_usd, generation_id, provider, S_plus_F_plus_H`.

**`T0_STATE\COST_LEDGER.csv`** (agent runs) uses the E0 columns plus `split, condition, seed_slot, attempt_index, order_index, recorder_status, slot_status(VALID|INFRA_FAIL)`.

**`EVAL\JUDGE_LEDGER.csv`** has columns `pass, judge, split, k_votes, n_requests, n_votes, n_inherited, n_changed, n_oversize, n_unscored, prompt_tokens, cached_tokens, completion_tokens, reasoning_tokens, cost_usd, providers_seen`.
- FINAL appears as one aggregated row, `split = SEALED`.

## 7. Pause, checkpoint and resume (r4, 2026-10-29; operational only, no change to `23`)

The owner runs T0 at home but may lose the network (mobile data) or have to stop the PC. T0 must survive this as **one campaign**, never hand-split into batches. Nothing in this section changes a gate, threshold, seed, split, cap, vote rule or the slot rule of `23`.

### 7.1 Units of work

A unit is: one probe, one judge vote request, one agent attempt of one slot, one replay container, one FINAL script run, one export. Each unit is logged when it starts and when it ends. A unit is DONE (result on disk and settled) or not done. **A DONE unit is never redone.**

### 7.2 Checkpoint files (atomic write: temp file + rename, after every unit)

- `T0_STATE\CHECKPOINT.json` (R0): status of each step S0-S12 (`not_started|in_progress|done|capped|blocked`), per-slot status from `SCHEDULE_E2.csv`, export count, last `ledger_id`, S/F/H, timestamp, resume count. No hidden content.
- `EVAL\CHECKPOINT_EVAL.json` (R-EVAL only): per pass, the vote positions done, cache namespace, gate steps done. R0 never reads it; R-EVAL reports to R0 only `{stage, units_done, units_total, status}`.
- `AUDIT\CHECKPOINT_AUDIT.json` (R-AUDIT): replays and exports done.
- Every script that loops over units (judge passes, the FINAL script, replays) reads its own checkpoint/cache on start and skips DONE units. **The FINAL script must be resumable this way** (cache under `SEALED_FINAL\`); a relaunch is the same pass, never a new one, and its logs are still never read in any LLM context.

### 7.3 Network loss

- The `/api/v1/key` read required before every paid batch (§3) is also the connectivity check. A **connection-level** failure (DNS, connection refused, no route, connect timeout; no HTTP status received) → `NETWORK_WAIT`: dispatch nothing, retry every 2 min for up to 30 min; still down → `PAUSED_NETWORK` (§7.5).
- Connection-level failures are **not** fatal HTTP errors and never trigger the §3 campaign STOP. 401/402/403 still do.
- Judge vote: a request that failed **before it was sent** (no HTTP response, no generation id) is not an HTTP attempt under `23` §2; resend it when the network is back. Any failure **after** sending (read timeout, reset mid-response) counts as an attempt, as `23` §2 says.
- Agent attempt cut by network loss = a failed attempt of that slot (slot rule of `23` §5.1 unchanged; the slot keeps its second attempt). Record `cause=NETWORK` in `COST_LEDGER.csv`. Start the second attempt only after the network is back.
- If 3 or more agent attempts are lost to `cause=NETWORK`, go to `PAUSED_NETWORK` and tell the owner to fix the network before resuming.

### 7.4 Owner pause (planned)

The owner pauses by writing `PAUSE` in chat **or** by creating an empty file `HUMAN\IN\PAUSE.flag`. Check the flag before every dispatch. On pause:
1. start no new unit; let units in flight finish (an agent attempt may take up to about 30 min);
2. settle the ledger; write all checkpoints;
3. end the turn with `PAUSED_SAFE` + one line: step, slots done /69, spend so far.

An S9 label wait is also a safe pause.

### 7.5 Hard stop (unplanned) and `PAUSED_NETWORK`

PC off, sleep, lost thread or network: allowed at any time. Consequences are handled on resume (§7.6), never by redoing DONE units:
- **Ledger:** every `RESERVED` row without `SETTLED` → look up its generation id(s) via `/api/v1/generation` (agent runs: from the recorder JSONL). Found → settle the actual cost. No id or not found after a second check 10 min later → settle at the reservation ceiling, status `SETTLED_CEILING` (conservative).
- **Agent attempt in flight:** if the harness result exists and is valid, it is that attempt's result. Otherwise it is a failed attempt, `cause=INTERRUPTED`. Remove only leftover containers labelled `d4t0=1`.
- **Judge passes and the FINAL script:** relaunch the same pass with the same cache namespace; cached vote positions are kept.

### 7.6 Resume

- Same Codex thread still open → the owner writes `RESUME`.
- New thread (memory OFF, same executor model and effort) → the owner pastes the executor contract, then this prompt 25 unchanged, then one line: `RESUME T0 <OUTPUT DIR>`.
- **Codex usage limit reached** (the session stops answering): this is a hard stop (§7.5). The owner either waits for the limit to reset and resumes with the same model, or resumes with the §0 fallback `gpt-6-luna` (effort max). A model change is allowed **only at a resume** and for **every role at once** (R0 and all subagents), never mid-session; log it in `SESSION_RECEIPTS.json` as `EXECUTOR_SWITCH_<n>` with the step where it happened. The backbone, judges, key and caps never change.

On resume:
1. Redo Step 0 checks 1-8 and 10 (hashes, key limit, split, images, firewall capability). Do not recreate the OUTPUT DIR. Any mismatch, or a key `limit` different from the first run → STOP. Log `RESUME_<n>` in `RECEIPTS.csv` and `SESSION_RECEIPTS.json`.
2. Remove `HUMAN\IN\PAUSE.flag` only when the owner asked to resume (log it).
3. Spawn R-EVAL, R-AUDIT and R-VERIFY as **fresh** subagents (same model and effort); each reads only its own folder and checkpoint. The firewall of §0 is unchanged.
4. Reconcile per §7.5.
5. **Never** refreeze `SCHEDULE_E2.csv` or redraw `CALIB_POOL`, G1C, G2 or any seeded sample. If a frozen file exists, check its sha256 against `RECEIPTS.csv` (mismatch → STOP) and use it.
6. Continue from the first not-DONE unit, in the original order.
7. Write `DEVIATIONS.md` only when something was lost (attempt burned, `SETTLED_CEILING`), one line each.

### 7.7 Context compaction (re-anchor)

Your context may be compacted or summarized during T0; a summary can drop rules. The files on disk are the truth, not your memory.
- At Step 0, record the sha256 of this prompt file (`REPO_ROOT\docs\prompts\25_PROMPT_LUNA_T0.md`) in `RECEIPTS.csv` as `PROMPT25_SHA`.
- **Re-anchor** at the start of every step S1-S12, after any compaction or summary you notice, and at every resume: re-read this prompt from disk (at least §0, §1, §3 and the current step), check its sha256 equals `PROMPT25_SHA` (mismatch → STOP), then re-read your own checkpoint and ledger before the next unit. Log `REANCHOR` with time and step in `T0_STATE\ACCESS_LOG.csv`.
- Every subagent re-anchors the same way on its own role rows of §0 and its own checkpoint, and never relies on what R0 tells it about rules.
- If you are unsure whether a unit is DONE, the checkpoint and ledger decide; if they disagree, do not dispatch: STOP and report.

### 7.8 Network data

Image builds and `uv sync` (Step 0 and S1, about 1-3 GB, INFERENCE) should run on a home network. After S1 the traffic is mostly API text (well under 1 GB for all of T0, INFERENCE). Before S1 starts, write one line to chat: `S0 done; S1 downloads packages now`.
