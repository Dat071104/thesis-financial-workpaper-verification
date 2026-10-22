# PROMPT: Codex Luna, D4 T0 (E1 evaluator + E1b early measurement + E2 headroom), hard cap $33

> **Written by:** Claude (plan owner), 2026-10-19. **Sent by:** the owner, only after Claude has frozen `23_PREREG_V2_T0_2026-10-19.md` and filled its sha256 into the launch block.
> **Authority:** the frozen PREREG-T0 (`23`) decides; this prompt only operationalizes it. If they conflict, `23` wins → record the conflict in `DEVIATIONS.md` and STOP if the conflict affects a gate.
> **Why:** the professor approved the direction and asked for results ASAP (`22`). T0 measures (i) evaluator reliability (G1), (ii) what review fixes, misses and breaks, on luna and on 10 published reviewer models (RQ1a), (iii) shared errors between preparer and re-deriver (RQ1b), and (iv) headroom for EIR (G2).

---

## OWNER LAUNCH BLOCK (the owner fills this in; any blank line → STOP before Step 1)

```
D4_ROUTE              = openrouter
AGENT MODEL           = openrouter/openai/gpt-6-luna   (effort medium; provider pinned OpenAI)
JUDGE MODEL           = openai/gpt-5.6-luna            (official FAB judge; effort medium; provider pinned OpenAI)
JUDGE-2 MODEL         = anthropic/claude-sonnet-5.5    (sensitivity judge; provider pinned Anthropic)
KEY SOURCE            = ENV  |  FILE:<absolute path of a one-line file containing only OPENROUTER_API_KEY=...>
KEY                   = D4-T0, HARD credit limit $33.00
T0 HARD CAP           = $33.00   (report-and-stop at $26.40 cumulative)
T0 OUTPUT DIR         = D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\runs\FAB_D4_T0_<YYYY-MM-DD>\
PREREG                = D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\docs\plan\23_PREREG_V2_T0_2026-10-19.md
PREREG SHA256         = <filled by Claude at freeze>
GRADERS (A5-05)       = option (a) | (b);  grader IDs: G-A = <initials>, G-B = <initials>
OWNER WAIVER          = "Waive only AGENTS neutral-V2 contract check (owner, T0)"
```

---

## 0. Model policy, session and roles

**Model policy:**
- You run as `gpt-6-luna`, reasoning effort **max**.
- Every subagent MUST also be `gpt-6-luna`, effort **max**. If the platform cannot guarantee this, do that role yourself, sequentially.
- No recursive spawning. At most 3 subagents at once.

**Session:**
- New Codex thread; persistent memory OFF.
- Prepend `D:\GRADUATION_THESIS\AUTO_69_R417_CODEX\ADVISOR_DIRECTIVES_2026-09-23\06_PROMPT_LUNA_EXECUTOR_CONTRACT.md` (sha256 `97c5438d3c61ca34960a79512730a36f4632127be55a2d55e30c676c2df94b8a`).
- Its rules apply, except for the overrides in §1. Any other conflict → STOP and report.

**Roles.** Each folder has exactly one writer.

| Role | Folder (sole writer) | Job | Spends money? |
|---|---|---|---|
| **R0 COORDINATOR** (you) | `T0_STATE\`, `RUN\`, `SHARE_TO_BUILD\`, `PACKAGE\` | Step 0; working copies; route probes; **all agent runs**; cost ledger; report; packaging | Yes: agent runs and route probes only |
| **R-EVAL** (subagent) | `EVAL\`, `SEALED_FINAL\`, `HUMAN\OUT\` | Judge toolchain; every judge call (both judges); cohorts; metrics; human packets; gate computation | Yes: judge calls only, through one spend wrapper |
| **R-AUDIT** (subagent) | `AUDIT\` | Firewall audit; E1b replays and replay fidelity; forbidden-access scan of trajectories | No |
| **R-VERIFY** (subagent) | `VERIFY\` | Independent recompute of costs, cohorts, CR/KR, H_CR, G_R, LB80 and gate outcomes from raw files | No. Free metadata endpoints only (`/api/v1/key`, `/api/v1/generation`) |
| **Owner / students** | `HUMAN\IN\` | Human labels | — |

**Firewall between roles:**
- **Only R-EVAL** may open `tests\`, `rubric.json`, or judge outputs.
- R0, R-AUDIT and R-VERIFY never open rubric or tests. R-VERIFY reads only vote files and label files.
- Nobody except R-EVAL opens `SEALED_FINAL\`. R-VERIFY may hash it and read only `SEALED_FINAL\AGGREGATES.json`.
- Nothing in `SHARE_TO_BUILD\` may contain a score, verdict, rubric excerpt, or any file derived from them.

**Independence:** R-VERIFY writes its own recompute files **before** reading R-EVAL's gate numbers.

---

## 1. Owner-authorized overrides of the executor contract (exhaustive list)

| Contract clause | Override for T0 only |
|---|---|
| 1. Step 0 "auto-loaded AGENTS.md is neutral V2" | **Waived.** `D:\GRADUATION_THESIS\AGENTS.md` belongs to another project. Ignore it entirely: **no Groq, no key rotation**. Record the waiver string verbatim in `T0_STATE\SESSION_RECEIPTS.json` |
| 3. Authority | `23` (frozen) + this prompt + the D4 repo skills in `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\.agents\skills\` |
| 4. Write scope | Only inside the T0 OUTPUT DIR. Read-only: `FAB_GATE_M1_2026-10-05\`, `FAB_P0_2026-10-06\`, `FAB_D4_E0_2026-10-11\` (in the repo's `runs\`; also reachable at `D:\GRADUATION_THESIS\<name>` through junctions), the rest of the D4 repo. **Copy** scripts out; never write into those folders |
| 7. Providers and spend | Paid calls only to the three models in the launch block, only via OpenRouter, provider pinned, `allow_fallbacks = false`. **No other model. No fallback model** |
| Secrets | The key comes **only** from the launch-block KEY SOURCE. Never read any other `.env` (`shared_runtime\.env`, `AUTO_69_R417_CODEX\.env`, …). Never print, log, echo or put the key on a command line. Child processes get it through their environment only |
| Docker | Allowed. At most **2** agent containers and **2** replay/recalc containers at a time. Never stop, restart, reset or prune Docker. Never remove images or containers that T0 did not create. Label every T0 container `d4t0=1`. If Docker is down, start Docker Desktop once and poll ≤ 5 min; still down → `BLOCKED_INFRASTRUCTURE` |
| `pip`/`uv` | `uv sync` inside the working copies is allowed |

---

## 2. Step 0 (must pass before anything else)

1. Confirm there is no `memory_summary` or inherited memory. Record the waiver.
2. The launch block is complete.
3. The key is **present**: test existence only.
4. **Verify sha256.** Any mismatch → STOP.

   | File | sha256 |
   |---|---|
   | Executor contract | as in §0 |
   | PREREG `23` | launch block |
   | `PREP1\SPLIT\SPLIT_MANIFEST_DRAFT.json` | `a0357c8c93aab8e19f40b990f984b7d02f977003e100da636e61318e76817f97` |
   | `FAB_D4_E0_2026-10-11\RUN\repo_patch.diff` | `e863e5e9c0b6cdd79c1c391144f4733e6388f782308d64657ac5f161ffca161f` |
   | `FAB_D4_E0_2026-10-11\RUN\harbor_patch.diff` | `11e04e0c30fb17f8ba8fd60b42cbc3745c399154cd4f46d1487321697acfc554` |
   | `FAB_D4_E0_2026-10-11\RUN\fix_dockerfiles.py` | `27fa7ea523352eb0311b563b4e038f6ad2bad68a3dcf33156df72e47fcc57fc7` |

5. **Tools:** `docker info`, `uv --version`, `git --version`.
6. **Images.** Check that `fabp0-replay:1` and `ofthemachine/libreoffice@sha256:cae768c2894b62c9de030b6f91b704408b7a9d9b1d20a64c2de4ba05acd4e0cc` exist.
   - If `fabp0-replay:1` is missing, build it from `FAB_P0_2026-10-06\A1_REPLAY\docker\` as `d4t0-replay:1`.
   - Record image ids.
7. **Key check.** `GET https://openrouter.ai/api/v1/key` → record `limit`, `limit_remaining` and `usage` (numbers only).
   - **If `limit` is null or > 33.00 → STOP.**
8. **Split.** From the manifest, count the review tasks: DEV = 8, PILOT = 15, FINAL = 22. Any mismatch → STOP.
9. **Create the OUTPUT DIR.**
   - Folders: `T0_STATE\`, `RUN\`, `EVAL\`, `SEALED_FINAL\`, `HUMAN\OUT\`, `HUMAN\IN\`, `AUDIT\`, `VERIFY\`, `SHARE_TO_BUILD\`, `PACKAGE\`, `_handoff\`.
   - Files: `T0_STATE\RECEIPTS.csv`, `T0_STATE\DEVIATIONS.md`, `T0_STATE\ACCESS_LOG.csv`.

---

## 3. Caps and stop rules (= `23` §7)

| Rule | Value |
|---|---|
| Hard cap | $33.00 (key limit **and** you) |
| Report-and-stop | Key `usage` delta ≥ **$26.40** → start nothing new; finish an item already running only if ≤ $3 remains; then go to S11 → S12 |
| Soft caps | E1 $10 · E2 agents $5 · E2 judge $8 · judge-2 $3 · E1b $8. Reaching a soft cap stops that item; record it |
| Priority when money is short | E1 → E2 runs → E2 judging → judge-2 for G2 → E1b DEV → E1b PILOT |
| Before every paid batch | Read `/api/v1/key`. If `limit_remaining` < $1.50 → do not start |
| Single agent run | Usage delta > $1.50 → stop after that run and report |
| Provider errors | 401/402/403 → STOP immediately. 429/5xx → retry per `23` §2 (judge) or one whole-run retry (agent, only if no artifact) |
| Forbidden | `--grade`; any model or provider not in the launch block; any FINAL agent run; any E1b replay **grading** of FINAL tasks; opening `SEALED_FINAL\` except by R-EVAL |

---

## 4. Steps

### S1. Working copies ($0)

**R0: FAB repo.**
1. Copy `FAB_GATE_M1_2026-10-05\repo\` to `RUN\repo\`, excluding `.venv`, `jobs`, `artifacts`, `experiments`. Skip any `.env` **by name**, without opening it. Record the source `git rev-parse HEAD`.
2. Run `uv sync`.
3. Apply E0's `repo_patch.diff`.
4. Re-apply the Harbor stdin patch (I-02) to the Harbor package installed in the new venv.
5. Record both diffs. If either differs from E0's, explain why in `DEVIATIONS.md`.

**R0: recorder (I-04, `23` §1.1).**
- Make a minimal change in the agent's model-call layer that appends `{call_index, generation_id, provider}` to a JSONL in the run's log folder. No change to prompts, parameters or behaviour.
- Save the diff + sha. If this is impossible without behaviour change, skip it and use `PROVIDER_BY_WINDOW` later.

**R0: dataset roots.** Copy byte-for-byte from `FAB_GATE_M1_2026-10-05\data\fab\`, keeping original folder names.

| Root | Contents | Changes |
|---|---|---|
| `RUN\root_review\` | the 23 DEV + PILOT **review** task folders + their `inputs\` binders | Dockerfile pin `deb13u6 → deb13u8` (I-01), diff per file |
| `RUN\root_fresh\` | the 23 DEV + PILOT **completion** task folders + their `inputs\` binders | the same pin change; plus append exactly one final line to `instruction.md`: `Reconstruct the workpaper independently from the evidence.` |

- Keep `tests\` byte-identical. R0 never opens it; the harness reads it itself (`build.py:prepare`).
- No FINAL task folders in `RUN\`.

**R-EVAL: judge toolchain.**
1. Copy `FAB_P0_2026-10-06\A3_JUDGE\scripts\` to `EVAL\scripts\`.
2. **Replace `fab_env.load_env()`** with an env-only loader (launch-block KEY SOURCE). It must never open any `.env`.
3. Re-point every path into the OUTPUT DIR.
4. Add a `--no-gating` (symmetric) mode to the POST grader.
5. Implement the vote rules of `23` §2: k = 3 consensus, **k1-seq**, OVERSIZE, retries.
6. Route every paid call through one spend wrapper (in the style of `run_step.py`) that checks the key before and after, and enforces §3.
7. Copy the LibreOffice recalc cache for W0 from `FAB_P0_2026-10-06\A3_JUDGE\work\recalc_cache\` into `EVAL\`.
8. Run the offline tests. **All must pass** before any paid judge call.
9. Record every diff.

**R-AUDIT: replay toolchain.**
1. Copy `FAB_P0_2026-10-06\A1_REPLAY\scripts\` to `AUDIT\replay\scripts\`.
2. Re-point `common.py` and the scripts to the OUTPUT DIR and to read-only inputs.
3. Container prefix `d4t0-`, label `d4t0=1`, `--network none`.
4. **Never write into P0 folders.**

**R0: no-model harness check.** Run `uv run fab run --agent nop` on one DEV review task and on one DEV completion task. Record the status.

### S2. Firewall audit ($0, R-AUDIT) → `AUDIT\FIREWALL.md`

Same procedure as E0 S3 (`10_PROMPT_LUNA_E0_SMOKE.md` §4 S3), on one DEV review environment and one DEV completion environment:
- mounts;
- `verifier.disable`;
- path search for `tests`, `rubric`, `template.xlsx`, `solution`, `gold`, `trajectory`;
- a network test, which **must fail**.

**Verdict:** `FIREWALL_OK` or `BLOCKED_FIREWALL`. Blocked → STOP before any paid call.

### S3. Route probes (paid, < $0.03 total)

- **R0, agent:** as E0 S4. Three probes `Reply with the single word OK.` through the harness LiteLLM path, with `D4_EXTRA_MODEL_KWARGS = {"extra_body": {"provider": {"order": ["openai"], "allow_fallbacks": false}}}`.
- **R-EVAL, judge:** one probe through the judge caller (OpenAI pin).
- **R-EVAL, judge-2:** one probe (Anthropic pin).

For each probe:
- record the generation id;
- `GET /api/v1/generation` → provider, tokens, cost;
- the provider must be the pinned one, else STOP: `ROUTE_PIN_FAILED`. Never change silently;
- effort evidence: reasoning tokens > 0, otherwise record `EFFORT_NOT_VERIFIED` and continue.

### S4. E1 (R-EVAL; `23` §3)

1. **PRE-1:** 45 W0, k = 3. Write FINAL task-level outputs **only** into `SEALED_FINAL\`, then write `SEALED_FINAL\AGGREGATES.json` containing exactly:
   - strict-pass counts under /45 (je_risk UNDETERMINED = FAIL) and under /44;
   - mean partial;
   - pooled flip rates by class.
2. **PRE-2:** 23 DEV + PILOT W0, k = 3, independent cache / repeat offset.
3. **Compute:**
   - flip rate by class;
   - **POST rule** (semantic flip > 10% → k = 3, else k1-seq);
   - δ_noise;
   - the symmetric cohort;
   - G1(a)/(b).

   If (a) or (b) fails → run one fresh 45-W0 PRE pass at k = 3 and recompute; still failing → `BLOCKED_EVALUATOR`: stop all judging and continue only S5 runs and S7 replays.
4. **B0-REJUDGE:** 23 W0 under the POST rule.
5. **Human packets.** Write `HUMAN\OUT\CALIB\` and `HUMAN\OUT\G1C\` (§5), then the flag file `HUMAN\OUT\READY_CALIB_G1C.flag`.
   - CALIB = the **same** 10 DEV items for both graders. Key built by R-EVAL from rubric + evidence, labelled "AI-built key".
   - G1C = 30 semantic items, stratified 15/15, seed 20261019, from the symmetric cohort.

### S5. E2 agent runs (R0; `23` §5.1). Starts right after S3, in parallel with S4

- **69 runs:** B1-NEW, FRESH and FRESH-s2 × 23 tasks, in the order `random.Random(20261019).shuffle(sorted((task, cond) pairs))`.
- **Commands** (as E0; **never `--grade`**):
  - B1-NEW: `uv run fab run --model openrouter/openai/gpt-6-luna --reasoning-effort medium --review --task <task>_review --tasks-dir <RUN\root_review> --max-model-calls 200 --n-attempts 1 --num-workers 1`
  - FRESH / FRESH-s2: the same, without `--review`, with `--task <task> --tasks-dir <RUN\root_fresh>`.
- **FRESH vs FRESH-s2:** for a task, the first FRESH-type run in the shuffled order that yields a valid workbook is FRESH (seed 1); the next is FRESH-s2.
- **INFRA_FAIL rule:** `23` §5.1.
- After each run, write a ledger row (§6) and apply §3.
- When all 24 DEV runs are done, copy their output workbooks + trajectories to `SHARE_TO_BUILD\DEV\` with a sha manifest. **No grades exist for these runs; never add any.** Write `SHARE_TO_BUILD\READY_DEV.flag`.

### S6. E2 judging (R-EVAL; `23` §5.3)

- Start after S4 step 3 has passed G1(a)/(b).
- Grade every request of all 69 outputs in **symmetric** mode under the POST rule. No inheritance.
- Compute everything in `23` §5.4 and the CIs of §5.5.

### S7. E1b(a) (`23` §4.1)

**R-AUDIT:**
1. Replay the 80 DEV published review trajectories, then the 150 PILOT ones (≤ 2 containers).
2. Apply the fidelity rule.
3. Write `AUDIT\replay_fidelity.csv` (model, task, n_cmds, exit-code agreement, write-cmd status, `REPLAY_OK`/`FAIL`, integrity flag) and the workbooks.

**R-EVAL:**
1. Grade the `REPLAY_OK` workbooks in **gated** mode. DEV first, all 10 models.
2. Then PILOT in the order `random.Random(20261019).shuffle(sorted(models))`, all-or-nothing per model, until the E1b soft cap or the report-and-stop mark.
3. Recompute luna B1-NEW offline under the gated rule ($0).

**Never replay-grade FINAL.**

### S8. G2 review items (R-EVAL; `23` §5.6)

1. Build the disagreement set: error cohort, FRESH vs B1-NEW POST differ. Census if ≤ 60, else 30 + 30 stratified. Add 20 agreement controls.
2. Run judge-2 on all items.
3. Write `HUMAN\OUT\G2\` (§5) and `HUMAN\OUT\READY_G2.flag`.

### S9. Wait for human labels

When every packet is written and every other step is done or capped:
- write `T0_STATE\WAITING_FOR_LABELS.md` (counts per packet, expected minutes);
- end your turn with a ≤ 80-word chat message that says which packets are waiting.

The owner drops label CSVs into `HUMAN\IN\` and replies `LABELS READY`. Then continue with S10.

### S10. Gates and RQ1 tables (R-EVAL)

1. **Calibration:** ≥ 8/10 per grader, κ. A grader who fails → one retry packet with 10 new DEV items, then stop.
2. **G1(c):** reconciled human label vs judge, ≥ 24/30, Clopper–Pearson. Unresolved items count as disagreement.
3. **G2 (`23` §5.6–§5.7):**
   - Δ_hc;
   - judge-sensitivity flag;
   - (3): human-confirmed FSRM ≥ 5 on ≥ 3 tasks;
   - (4).
   - Outcome per route: GO / INCONCLUSIVE / NO-GO / BLOCKED.
4. **RQ1a tables:** luna B1-NEW, both symmetric and gated; 10 models, gated.
5. **RQ1b tables** (`23` §4.2).

### S11. Verification (R-VERIFY) → `VERIFY\`

1. From the raw vote files and the human label CSVs only, recompute:
   - cohorts;
   - CR/KR of B1-NEW, FRESH and B0-REJUDGE;
   - H_CR, G_R, both LB80s;
   - G1(c);
   - the G2 outcomes.
2. Then compare with R-EVAL. Every gate gets **VERIFIED** or **DISCREPANCY**.
3. **Costs:** reconcile the ledger with key-usage deltas and `/api/v1/generation`. For ≤ 60 generation ids per condition, take all; otherwise a seeded sample of 60 (seed 20261010).
4. **Forbidden-access scan** of all 69 agent trajectories (as E0 S8.3).
5. **Hashes:** re-hash all artifacts and diffs. Hash `SEALED_FINAL\` (do not read it) and check that `AGGREGATES.json` holds only the permitted fields.

### S12. Report and package (R0)

- Write `T0_STATE\T0_REPORT.md` with the sections of `23` §9, plus `ISSUES` (`[ID] | BLOCKER/MAJOR/MINOR | where | issue | proposed fix`; you propose, Claude decides).
- **Copy into `PACKAGE\FAB_D4_T0\`:**
  - `T0_STATE\`, `VERIFY\`, `AUDIT\FIREWALL.md`, `AUDIT\replay_fidelity.csv`;
  - from `EVAL\`: cohorts, vote and label CSVs, metric tables (DEV/PILOT only);
  - `SEALED_FINAL\AGGREGATES.json` + the hash of `SEALED_FINAL\`;
  - all diffs.
- **Do not package:** workbooks, binders, repo copies, `SEALED_FINAL\` contents. List them as path + sha256 instead.
- Run `python D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\.agents\skills\d4-receipts-manifest\scripts\make_manifest.py <OUTPUT DIR>\PACKAGE\FAB_D4_T0 --zip <OUTPUT DIR>\_handoff\FAB_D4_T0_<YYYY-MM-DD>.zip`.

**Final chat reply (≤ 200 words):**
- zip path + sha256;
- G1 verdict;
- G2 per route;
- luna B1-NEW CR/KR;
- the 10-model CR/KR range;
- total spend;
- blockers.

Then **STOP**. The owner relays the zip to Claude.

---

## 5. Human packets (R-EVAL writes; graders never see condition names)

**Each packet folder contains:**
- `CODEBOOK.md`: one page, from the FAB judge instructions — what PASS means for a criterion, how to use the evidence, UNSURE allowed;
- `ITEMS.html` + `ITEMS.csv`. Each item has:
  - item_id, task_id (DEV/PILOT only);
  - the criterion text;
  - the relevant cells, exported as small tables. For G2: W0, "Version 1" and "Version 2", in seed-20261019 random order;
  - the binder paths of the evidence to consult;
- `LABELS_TEMPLATE_<grader>.csv`:
  - G1C / CALIB columns: `item_id, grader_id, label(PASS/FAIL/UNSURE), minutes, note`;
  - G2 columns: `item_id, grader_id, pre_label, v1_label, v2_label, minutes, note`.

**Reconciliation:** after both graders have labelled independently, they fill `RECONCILED_<packet>.csv` together. Items they cannot agree on → `UNRESOLVED`.

**Label rules:**
- Labels are typed by the students only. You never pre-fill a label.
- The key in `CALIB` stays sealed (`HUMAN\OUT\CALIB\_key\`, readable by R-EVAL only) until both CALIB files are in `HUMAN\IN\`.

## 6. Ledgers

**`T0_STATE\COST_LEDGER.csv`** (agent runs) uses the E0 columns plus `split, condition, seed_slot, order_index, recorder_status`.

**`EVAL\JUDGE_LEDGER.csv`** has columns `pass, judge, split, n_requests, n_votes, n_oversize, n_unscored, prompt_tokens, cached_tokens, completion_tokens, reasoning_tokens, cost_usd, providers_seen`.
- FINAL appears as one aggregated row, `split = SEALED`.
