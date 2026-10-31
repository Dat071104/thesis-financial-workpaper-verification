# T0-R18: Answer to Q007 (PRE-2 launcher paths), start S5 and S7 now, lane-scoped STOPs (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01. **Answers:** `T0_STATE\QUESTIONS\Q007_20261031T182432Z.md`. No change to PREREG `23`, prompt `25`, gates, caps, pins, seeds, schedules or vote logic. §3 amends the operating rules of T0-R11 §2.2 item 3 only.
> **State checked:** `campaign_status` = `BLOCKED_SCOPE`; S4 PRE-1 done (45/45); PRE-2 not started, no vote sent; slots 0/69; S = 1.29799732, F = 0, H = 23.71136718; ledger service pid 2204 running; last key read limit 33, remaining 31.73842438.

## 1. Q007: Option 2

1. **Authorize** the two extra arguments already in `EVAL\s4_pre2_launch.py` (sha256 `794b5bb46251a0d376590d68060ffae0f165e2695ac9594ad0f2ee508555a7f1`):
   - `--out EVAL\pre1\PRE1\output_pre2`;
   - `--calls-log EVAL\pre1\PRE1\output_pre2\calls.jsonl`.

   Reason: they are output locations only. They keep PRE-2 reports and the calls log apart from PRE-1, which is what an "independent cache / repeat offset" pass (`25` §S4 item 2) needs. They change no vote, prompt, pin, retry or selection.
2. **No other change.** If the file's sha256 differs from the value above, STOP and ask.
3. **Log:**
   - `DEVIATIONS.md` (MINOR): "PRE-2 offset 3, cache dir `judge_cache_pre2`, launcher `s4_pre2_launch.py` with separate `--out` and `--calls-log`, named by T0-R17 and T0-R18".
   - `RECEIPTS.csv` row `T0R17_PRE2_PARAMS`, holding the launcher sha256 and the four argument values.
4. **Run:** read `/api/v1/key`, then run PRE-2 as in T0-R17 §2. When it is done, continue with S4 item 3 (flip rates, δ_noise, symmetric cohort, G1(a)/(b)) and the registered steps after it, without asking, unless a T0-R11 trigger fires.

## 2. Start S5 and S7 now (prompt `25` as written)

1. **S5 precondition is met.**
   - T0-R14 §2 required the cause of the lost probe id L00000006 before the first agent run.
   - `DEVIATIONS.md` (2026-10-30T21:20) and `AUDIT\L00000006_ID_LOSS.md` place the cause in `RUN\s3_launcher.py`, not in the agent recorder or the harness. So S5 may start.
2. **R0 starts S5 now, in parallel with S4,** as prompt `25` §S5 already states ("Starts right after S3, in parallel with S4"):
   - First write and freeze `T0_STATE\SCHEDULE_E2.csv` (69 slots, order `random.Random(20261019).shuffle(sorted(slots))`).
   - Then dispatch with the registered commands, never `--grade`, and **at most 2 agent containers** (`23` §5.1; down to 1 on a resource-caused infrastructure failure).
   - Reserve, settle and retry exactly as in prompt `25` §S5, T0-R8 and T0-R14.
   - The DEV export gate (S3-03) applies when the 24 DEV slots are done.
3. **The run controller.** R0 may write **one new controller script** in `RUN\`.
   - It may only:
     - read `SCHEDULE_E2.csv`;
     - reserve through the ledger service;
     - launch the registered `uv run fab run …` command per slot;
     - read the recorder JSONL and the harness log for settlement (T0-R8 §2);
     - write the ledger row and the checkpoint.
   - It must not import from, or edit, the harness, the FAB repo copy, `regrade.py`, `t0_vote.py`, `spend_ledger.py` or `judge_reconciliation.py`.
   - Before the first paid slot: save the script, its sha256 and a no-paid-call dry run (schedule parsed, first 3 commands printed, no reservation) to `AUDIT\S5_CONTROLLER.md`. R-AUDIT reviews it against this item.
   - Anything beyond this item → STOP and ask.
4. **R-AUDIT starts the S7 replays now** ($0; prompt `25` §S7 "may run in parallel with paid steps"):
   - DEV first, then PILOT;
   - at most 2 replay/recalc containers;
   - fidelity tiers as `23` §4.1.
   - Paid E1b grading still waits for the ledger condition in `25` §S7 (E1 and E2 judging done or fully reserved, judge-2 reserved).
   - The open S7 no-op fidelity question (`ISSUES.md`) stays fail-closed: classify such cases `PENDING_RULING`, keep their files, and continue with the others.
5. **Machine limits for parallel work:**
   - at most 2 agent containers + 2 replay containers at the same time;
   - never stop, restart, reset or prune Docker (prompt `25` §1 Docker row);
   - the owner keeps the PC awake and on AC power, with Windows Update paused, for the duration of T0.

## 3. Lane-scoped STOPs (amends T0-R11 §2.2 item 3)

From now on T0 runs in three **lanes**:

| Lane | Owner | Steps | Docker |
|---|---|---|---|
| EVAL | R-EVAL | S4, S6, S8, S10, E1b grading | no |
| AGENT | R0 | S5 (69 slots) | ≤ 2 agent containers |
| REPLAY | R-AUDIT | S7 replays | ≤ 2 replay containers |

1. **A STOP in one lane pauses only that lane** when its trigger is one of T0-R11 §2.1 items 1–6 or 11, and the cause is local to that lane's own code, data or step.
   - The other lanes continue to their next unit boundary and go on.
   - The question file must state this in a section **"Lanes unaffected"**, naming the lanes and saying why the cause cannot reach them.
2. **Campaign-wide STOP** (all lanes stop at once, as before) when any of these holds:
   - T0-R11 §2.1 item 7 (401/402/403, wrong model or provider, spend not matching the ledger), 8 (forbidden path), 9 (policy) or 10 (re-anchor failure);
   - the cause involves a shared component: the key, the ledger service or admission rule, the firewall, the Docker engine, `CHECKPOINT.json` integrity, or the checkpoint/resume code;
   - the cause is unclear.
3. **Only one writer per file.** `CHECKPOINT.json` stays single-writer (R0). Lanes report their unit status to R0, and R0 writes it. Each open question stays a separate `Q<nnn>` file. `open_question` in the checkpoint lists every open id.
4. **Report each lane in every heartbeat line:** lane, step, unit, slots done of 69, and S/F/H.

## 4. Next report

After PRE-2 and the first 3 settled S5 slots, write one short report (T0-R11 §5). It covers:
- PRE-2 totals, positions with no valid vote, and reasoning tokens per judge;
- per S5 slot: condition, cost, `generation_id` count, and valid or `INFRA_FAIL`;
- S7 replays done so far and their tier counts;
- S/F/H and the key usage.
