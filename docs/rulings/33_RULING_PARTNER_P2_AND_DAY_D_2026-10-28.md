# RULING 33: Partner P2 work, branch hygiene, backbone question, day-D sequence

**Date:** 2026-10-28 | **By:** Claude (plan owner) | **For:** the owner (SV1) and the partner Pai (SV2)
**Inputs read (all):** branch `origin/test/Pai_baseline` at `737ab15` (= `199f7e6` + 4 partner commits); `reviews/Pai_TEST_REPORT_B0_2026-10-28.md`, `reviews/Pai_REVIEW_M0.md` … `M5.md`, `reviews/Pai_DEMO_EXAMPLE.md`; `src/d4/demo/*`; the 12 files in `tests/independent/`; `Pai_demo.zip` (4 demo run folders + recalc cache); local `main` at `39903c6`.

## 1. Verdict

**P2 ACCEPTED WITH OPEN ITEMS. Nothing here blocks T0.** The only item on the T0 critical path is the signed `SV2_PREGRADE_SNAPSHOT` receipt (draft: `docs/receipts/SV2_PREGRADE_SNAPSHOT_2026-10-28.md`, hashes pre-filled).

The partner's work is good: the tests are written from the spec, the milestone reviews separate "verified" from "builder-reported", and the demo makes no claim beyond what a mock can show.

## 2. What Claude checked (VERIFIED 2026-10-28)

| Check | Result |
|---|---|
| Partner changed method code? | **No.** `git diff 199f7e6 737ab15 -- src ':(exclude)src/d4/demo'` is empty. `partner_method_files = NONE` holds |
| Method snapshot | `build/PARAMS_SNAPSHOT_B0.json` re-hashed: `9444703e…a772`, equal to ruling `30` §5 |
| Independent tests | 12 files, 49 test functions (parametrised). Pai reports 288 passed = 140 builder + 148 independent, plus 2 demo tests later (REPORTED; log is in git-ignored `runs/`) |
| Black-box quality (spot check, Stages 3 and 7) | Hand-made records and workbooks; each defect from `22d` is its own case (wrong file / sheet / cell / quote / value / label / period, no citation, forged number; bad JSON, missing `forced_choice`); only public entry points are called |
| Demo (`src/d4/demo/`) | `ask` returns addressed excerpts only, never an invented answer; `verify` runs EIR on synthetic fixtures with a mock, hashes W0 before and after, writes a new workbook; `review` logs approve / reject / escalate after re-checking hashes and refuses to approve ESCALATE or failed runs; "mock" is printed on every output |
| `Pai_demo.zip` | 4 runs. Supported mock → REPAIR with two cited cells; abstain mock → `ACCEPT_SCOPED` with `NO_CITATIONS` (correct fail-closed path). W0 unchanged in all 4 |
| T0 source paths P01–P12 | All exist; PREREG `23` sha256 = `f00c12e9…02f5` (matches the external `.sha256`); 232 GB free on D: |

## 3. Findings

| ID | Severity | Finding | Ruling |
|---|---|---|---|
| F33-01 | MAJOR (process) | Local `main` merged `test/Pai_baseline` (`39903c6`). Because Pai's branch is built on `build/sol-dev`, the merge brings all method code into `main` before `V2C_INPUT_PACKAGE`, against ruling `30` §6.1 and roadmap `31` §2. It is **not pushed**. Separately, `3750dc1` (roadmap `31` r3, handbook `32`) is **not on GitHub**: `git ls-remote` shows `origin/main = db0fb08` | Undo the merge locally (`main` back to `3750dc1`), then push `main`. Pai's work stays on `test/Pai_baseline`; only rulings and receipts go to `main`. Both branches meet at `V2C_INPUT_PACKAGE` |
| F33-02 | MINOR | M2 is marked FAIL because the 50-block alignment audit does not exist | Reclassify as **DEFERRED (by design)**. The audit needs E2 contrast blocks; it is P5c in roadmap `31`. Not a build defect |
| F33-03 | MINOR | M5 is UNCLEAR because `B0_PROOF_RUN1/SUITE_REPORT.json` is not in the checkout | Closable. The file exists on the owner's PC (`D:\GRADUATION_THESIS\d4-build\build\B0_PROOF_RUN1\SUITE_REPORT.json`, 824 KB, 10/22). Better proof: Pai reruns the 8-task mock suite per `build/RUNBOOK_B0.md` with the DEV folder and compares |
| F33-04 | MINOR | Evidence links point into `runs/`, which is git-ignored, so nobody else can open them | Copy the pytest logs to `reviews/logs/` and the small synthetic demo outputs to `reviews/demo_example/` |
| F33-05 | MINOR | No `reviews/SV2_REVIEW_B0.md`, which `HANDOFF.md` and `31` expect | Add a one-page index: M0–M5 status, list of failing independent tests (none), open items |
| F33-06 | MINOR | The demo task id `manufacturing_v1_01_pai_demo` borrows a real DEV task name for synthetic data | Rename (e.g. `synthetic_demo_01`) before any screenshot goes into Chapter 6 |
| F33-07 | INFO | VERIFY has not yet run on one real DEV task (P2d) | Do it once the DEV folder arrives |
| F33-08 | INFO | The exit code is not in the saved log | Append `EXIT=$LASTEXITCODE` to the log next time |

## 4. Partner (Pai): next steps, in order

1. **Snapshot receipt (≈ 15 min, critical path).** Check that the hashes in `docs/receipts/SV2_PREGRADE_SNAPSHOT_2026-10-28.md` match your files at commit `737ab15` (method in the file), then sign with the owner. After this, never edit `src/d4/` outside `src/d4/demo/`.
2. **Close the review (≈ 2 h).** Add `reviews/SV2_REVIEW_B0.md` (F33-05); mark M2 DEFERRED (F33-02); copy logs and demo outputs (F33-04); rename the demo task id (F33-06).
3. **When the owner sends the DEV folder:** rerun the 8-task mock suite (`build/RUNBOOK_B0.md`) and close M5 (F33-03); recount M1 from `extract_coverage`; run demo VERIFY on one DEV task (F33-07).
4. **Get ready to grade (P3).** Read roadmap `31` §4 P3 "Checklist for both graders". Keep about 8–10 hours free between D+1 and D+5. CALIB comes first (10 items, need ≥ 8/10). Label alone; never discuss an item before both of you have labelled it; never open rubric, FAB `tests/`, PILOT or FINAL files.
5. **At B1 exit (P5):** rerun your independent suite on the new builder commit as a regression check and report any failure.
6. Keep working on `test/Pai_baseline`. Do not merge into `main`; the owner handles merges.

## 5. Backbone question after the `gpt-6.1-terra` release (OD-T0-6, owner decides)

**Two different "Luna"s.** (a) The **backbone**: the model that reviews and redoes workpapers inside the experiment (`gpt-6-luna`, effort medium). It appears in every result. (b) The **executor**: the Codex agent that runs prompt `25`. It appears in no result.

**Facts.**
- Backbone `gpt-6-luna` is frozen in PREREG `23` §1 and was in the plan the professor approved (`21`: "một model (gpt-6-luna)"; `19` §scope). Chosen by the owner on 10/07 for cost; claim scoped to a low-cost backbone (plan `01` §1.2, §1.5: no automatic switch to terra; any switch = owner decision + its own prereg).
- E0 measured luna at $0.027 (B1-NEW) and $0.038 (FRESH) per run (VERIFIED, ruling `12`). E2 needs 69 runs ≈ $2.4.
- OpenRouter pages read 10/28 (REPORTED, EU-routing prices, which run ≈ 10% above base for luna, judge and judge-2): `gpt-6-luna` $0.11 / $0.55; `gpt-6.1-terra` $1.20 / $6.00 per 1M tokens. So terra 6.1 costs ≈ 11× luna per token. A listing date of 2026-10-26 was seen once (unverified).
- T0 already measures frontier reviewers: E1b replays the published review runs of 10 FAB models (Claude Opus 5.5, GPT-5.6 Sol, GPT-5.6 Terra, GPT-6 Astra, Grok 4.6, Gemini 3.8 Flash, DeepSeek V4.1 Flash, GLM 5.2, Kimi K3, Muse Spark 1.3; VERIFIED from the trajectory folders) at $0 agent cost.

**If the backbone switched to `gpt-6.1-terra` now (INFERENCE):** E2 agents ≈ $25–30 instead of ≈ $2.4, so the T0 cap must rise to ≈ $55–60; later agent-heavy phases (B1, E3, E4) grow several-fold; `23` needs a versioned amendment, a fresh Sol review and a new E0 smoke (no cost measurement exists for terra 6.1); 3–5 days of delay against the professor's "ASAP".

**Recommendation: keep `gpt-6-luna` as the backbone for T0 and the core study.** Answer the "weak model" question with evidence instead of a switch:
1. RQ1a in Report #1 shows what frontier reviewers fix and break on the same tasks, so the problem is shown not to be a weak-model artefact.
2. Register a **transfer check X2 with `gpt-6.1-terra`** as a candidate in PREREG v2-C: M* vs B1-NEW on a PILOT subset, only after G3 passes. Rough cost ≈ $15–30 (INFERENCE, re-estimated from B1 real costs).
3. Frame the claim honestly: EIR is a verification layer; its value is measured at low cost, where verifying many workpapers is realistic.

**Executor.** Prompt `25` §0 fixes `gpt-6-luna` (max) for R0 and every subagent. Switching the executor changes no result and no PREREG; it costs Codex quota, not OpenRouter credit. Claude's view: if the owner's Codex plan can run a stronger model (e.g. `gpt-6.1-terra`) for several hours, using it is a cheap safety gain, because the sealed-FINAL boundary in S4 is the one mistake that cannot be undone. If switched, change the §0 line for **all** roles (same model and effort everywhere) and record it in the launch receipt.

**Owner decision (2026-10-28):** backbone stays `gpt-6-luna`; executor = `gpt-6.1-terra` (fallback `gpt-6-luna` max, never mixed). Applied in prompt `25` r3: launch block pre-filled (executor, key file `D:\GRADUATION_THESIS\_keys\D4_T0.key` outside the repo, graders SV1 = Dat, SV2 = Pai, third opinion none). The owner still fills the output-dir date and creates the key file on day D.

## 6. Day-D sequence (owner)

**Before paying ($0, ≈ 1 hour):**
1. ~~Fix F33-01 and push `main`.~~ Done 10/28: `main` reset to `3750dc1` (merge kept on branch `backup/merge-39903c6`, local only), this ruling committed and pushed.
2. Sign the snapshot receipt with Pai; commit it on `main`.
3. `docker info` works; Docker Desktop is running.
4. Fill the launch block of `25`: `GRADERS` initials (SV1 = owner, SV2 = Pai); `KEY SOURCE` (recommended: `FILE:` with a path **outside** the repo); `T0 OUTPUT DIR` with the date; `THIRD OPINION = none`.

**Paying (refines ruling `30` §6.3 under roadmap `31` §5 rule 7):** buy credit for T0 only and create key `D4-T0` with a hard limit of exactly **$33**. Create `D4-BUILD` ($20) **only when G2 ≠ NO-GO**. Nothing in B1 is needed before that, and a NO-GO then costs nothing extra.

**Launch:** a new Codex thread, memory off; prepend the executor contract (P10); paste `25` with the filled launch block. Luna's Step 0, S1 and S2 cost $0 and stop on any mismatch.

**During T0:** answer only `LABELS READY` when both graders' CSVs are in `HUMAN\IN\`. Do not open `EVAL\` or `SEALED_FINAL\`.

**After T0:** relay the zip to Claude → verification, G1/G2 ruling, Report #1 for the professor (English, `deliverables/advisor/`), ≈ D+6 if both graders label within D+1…D+5.

## 7. Plan changes

None to PREREG `23`, gates, thresholds, seeds, splits or caps. Added: receipt contents (§4.1), the M2/M5 reclassification (F33-02, F33-03), the regression rerun at B1 exit (§4.5), funding `D4-BUILD` only after G2 (§6), X2 terra transfer as a v2-C candidate (§5), the optional executor upgrade (§5).
