# T0-R19: Start S5 and S7 now, lane-scoped STOPs, shared-resource rules (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 (r2, 06:50). No change to PREREG `23`, prompt `25`, gates, caps, pins, seeds, schedules or vote logic. §3 amends T0-R11 §2.2 item 3; §4 clarifies T0-R11 §2.1 item 7.
> **Relation to T0-R18.** Q007 is answered by **T0-R18** (`T0_R18_Q007_PRE2_OUTPUT_PATHS_2026-11-01.md`, commit `9e96d38`): Option 2 plus the standing rule for new-pass output paths. Apply T0-R18 first. Commit `52128b2` held an earlier draft of this file under the same number T0-R18. It is superseded and renumbered to T0-R19, and it was never relayed to the executor.
> **r2 changes:** adds a single ledger writer, a slot log with a single checkpoint writer, serialized recalc, container caps while S5 runs, concurrency logging, a spend-match tolerance, and PRE-1 output protection. These come from a methodology review of r1.
> **State checked (06:40):** `campaign_status` = `BLOCKED_SCOPE` (Q007); executor stopped by the owner because of OpenRouter maintenance; S4 PRE-1 done (45/45); PRE-2 not started; slots 0/69; S = 1.29799732, F = 0, H = 23.71136718.

## 1. PRE-2 (after T0-R18): protect PRE-1 outputs

1. Before the first PRE-2 send, write the sha256 of every file under `EVAL\pre1\PRE1\` that is **not** inside `output_pre2\` or `judge_cache_pre2\` to `AUDIT\PRE1_OUTPUT_HASHES_BEFORE_PRE2.json`. After PRE-2 ends, re-hash the same list. Any difference → STOP and ask.
2. Every later step that reads PRE-1 outputs uses an **explicit file list**, never a recursive glob over `EVAL\pre1\PRE1\`, because `output_pre2\` lives inside that folder. The same applies to PRE-2.

## 2. Start S5 and S7 now (prompt `25` as written)

1. **The S5 precondition is met.**
   - T0-R14 §2 required the cause of the lost probe id L00000006 before the first agent run.
   - `DEVIATIONS.md` (2026-10-30T21:20) and `AUDIT\L00000006_ID_LOSS.md` place the cause in `RUN\s3_launcher.py`, not in the agent recorder or the harness.
2. **R0 starts S5 in parallel with S4**, as prompt `25` §S5 states ("Starts right after S3, in parallel with S4").
   - First write and freeze `T0_STATE\SCHEDULE_E2.csv` (69 slots; `random.Random(20261019).shuffle(sorted(slots))`).
   - Then dispatch with the registered commands. Never use `--grade`.
   - Reserve, settle and retry exactly as in prompt `25` §S5, T0-R8 and T0-R14.
   - The DEV export gate (S3-03) applies when the 24 DEV slots are done.
3. **Run controller.** R0 may write **one new controller script** in `RUN\`.
   - The script may only:
     - read `SCHEDULE_E2.csv`;
     - reserve and settle **only through the ledger service's own interface** (the service stays the single writer of `SPEND_LEDGER.csv`; the controller never writes any ledger file);
     - launch the registered `uv run fab run …` command per slot;
     - read the recorder JSONL and the harness log to supply settlement metadata (T0-R8 §2);
     - append one JSON line per attempt event to `T0_STATE\SLOTS.jsonl` (start, end, slot, attempt, condition, generation ids, status, cost, concurrency fields of §5.4).
   - It **never writes `CHECKPOINT.json`**. R0 is its only writer: it derives the per-slot status from `SLOTS.jsonl` at each unit boundary (prompt `25` §7.2).
   - It must not import from or edit the harness, the FAB repo copy, `regrade.py`, `t0_vote.py`, `spend_ledger.py` or `judge_reconciliation.py`.
   - Before the first paid slot, save to `AUDIT\S5_CONTROLLER.md`:
     - the script and its sha256;
     - a dry run with no paid call: schedule parsed, first 3 commands printed, no reservation.
   - R-AUDIT reviews it against this item. Anything beyond this item → STOP and ask.
4. **R-AUDIT starts the S7 replays now** ($0; prompt `25` §S7 "may run in parallel with paid steps"):
   - DEV first, then PILOT;
   - fidelity tiers as in `23` §4.1;
   - container caps as in §5 below.
   - Paid E1b grading still waits for the ledger condition in `25` §S7.
   - The open S7 no-op fidelity question (`ISSUES.md`) stays fail-closed: classify such cases `PENDING_RULING`, keep their files, and continue with the others.

## 3. Lane-scoped STOPs (amends T0-R11 §2.2 item 3)

| Lane | Steps | Reports through | Docker use |
|---|---|---|---|
| EVAL | S4, S6, S8, S10, E1b grading | R-EVAL → R0 | recalc only (§5.2) |
| AGENT | S5 | R0 (the controller is R0's tool) | agent containers |
| REPLAY | S7 replays | R-AUDIT → R0 | replay containers |

1. **A STOP in one lane pauses only that lane** when:
   - its trigger is one of T0-R11 §2.1 items 1–6 or 11; and
   - the cause is local to that lane's own code, data or step.

   The other lanes continue. The question file must contain a section **"Lanes unaffected"** that names them and says why the cause cannot reach them.
2. **Campaign-wide STOP** (all lanes, as before) when:
   - the trigger is T0-R11 §2.1 item 7 (401/402/403, wrong model or provider, or a spend mismatch as defined in §4), 8, 9 or 10;
   - the cause involves a shared component: the key, the ledger service or admission rule, the firewall, the Docker engine, `CHECKPOINT.json`, `SLOTS.jsonl`, or the checkpoint/resume code; or
   - the cause is unclear.
3. Each open question is a separate `Q<nnn>` file. `open_question` in the checkpoint lists every open id.
4. Every heartbeat line reports, per lane: step, unit, slots done of 69, S/F/H, and the count of HTTP 429 responses since the last heartbeat.

## 4. Spend match with parallel lanes (clarifies T0-R11 §2.1 item 7)

With several lanes, reservations are always in flight and the key's `usage` lags behind settlement. "Spend does not match the ledger" therefore means:
- (a) key usage > S + F + $0.05; or
- (b) at quiescence (F = 0, nothing in flight), |key usage − S| > $0.05.

Either one must be **confirmed by a second key read at least 10 minutes later** before it counts as a STOP. A single read is logged, not stopped on. The $33 hard cap, the $26.40 admission threshold and the stage holds are unchanged.

## 5. Shared machine resources

1. **Container caps** (prompt `25` §1: at most 2 agent and 2 replay/recalc containers):
   - while any S5 slot is not done: **at most 2 agent containers and at most 1 replay container**;
   - after S5: at most 2 replay/recalc containers in total.
2. **Recalc is serialized.**
   - The recalc script creates a shared `recalc_stage` folder and deletes it on entry and exit (verified in the P0 A3 source of `recalc_docker.py`, lines 42–57). Two concurrent invocations would therefore destroy each other's files.
   - So at most **one** recalc invocation runs at any time in the whole campaign. A lane that needs recalc waits for the running one to finish.
   - While S5 runs, recalc counts as the 1 replay/recalc slot.
   - Recalc belongs to the EVAL lane. A recalc failure is an EVAL-lane STOP unless its cause is the Docker engine, which makes it campaign-wide.
3. **No code change** is authorized by §5.2. If serialization cannot be enforced by scheduling alone, STOP and ask.
4. **Concurrency log.** For every S5 attempt, `SLOTS.jsonl` records:
   - start and end wall time;
   - the number of T0 containers running at start and the maximum during the attempt;
   - whether the attempt hit the agent time limit.

   This is a descriptive check that FRESH and B1-NEW slots ran under comparable load; nothing is decided from it here.

## 6. Next report

After PRE-2 and the first 3 settled S5 slots, write one short report (T0-R11 §5) covering:
- PRE-2 totals, positions with no valid vote, and reasoning tokens per judge;
- the result of the PRE-1 hash re-check;
- per S5 slot: condition, cost, `generation_id` count, valid or `INFRA_FAIL`, wall time and concurrency;
- S7 replays done and tier counts;
- S/F/H, key usage and 429 counts.
