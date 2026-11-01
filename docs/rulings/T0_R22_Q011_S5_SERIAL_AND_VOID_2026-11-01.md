# T0-R22: Answer to Q011. S5 runs one slot at a time; the three collision attempts are void (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 16:20. **Answers:** `Q011_20261101T080830Z`. No change to PREREG `23`, prompt `25`, gates, caps, pins, seeds or the frozen schedule (`SCHEDULE_E2.csv` sha256 `ddaebf56…cd8b`).
> **State checked (16:12):** S = 2.86123148, F = 0.0266825, H = 23.12145052; key usage 1.31649361 at 15:23. E2_AGENT hold remaining 2.98832395. PRE-2 running (2/23, 0 no-valid-vote, 0 late 404). S7 running (143 replays). Slots 0/69.

## 1. Option 2: one `fab run` at a time

1. `prepare()` deletes and rebuilds the shared `RUN\repo\artifacts\harbor` tree (`build.py` line 74). Two concurrent runs therefore corrupt each other, before the agent starts and during the run (order 1's trial directory was built for the other task).
2. R0 narrows `RUN\s5_controller.py` so that at most **one** `fab run` is in progress at any time. Its next prepare starts only after the previous process has exited.
   - This is a narrowing fix under T0-R21 §3: R-AUDIT re-reviews it, and if it is IN_SCOPE, dispatch continues. Log it MINOR.
   - Do not patch `build.py` (Option 3 is a harness change).
3. While S5 runs, the T0-R19 §5.1 container cap becomes: **1 agent container**, at most 1 replay or recalc container. Every slot now runs under the same load, which is better for the FRESH vs B1-NEW comparison. Keep the concurrency fields in `SLOTS.jsonl`.

## 2. The three collision attempts are void, not slot attempts

1. Attempts L00003103, L00003105 and L00003107 failed because of a defect in the T0 controller (parallel prepares on one shared tree), or were interrupted by the executor. The agent and the provider did not cause them. No artifact was accepted, and no output was looked at.
2. Mark them `VOID_CONTROLLER` in `SLOTS.jsonl`. Add an end event with that cause; existing lines are never rewritten. They **do not count** toward the 2-attempt limit of `23` §5.1.
3. Orders 0 and 1 restart from attempt 1 with both attempts available.
4. Their costs stay in the ledger as spent.
5. Delete nothing from those attempts' job directories. Move them, unread, to `RUN\void\` so a later step cannot pick them up as outputs.
6. Log `DEVIATIONS.md`: "MINOR, reported: 3 attempts voided for a controller collision (T0-R22); slot attempt counts reset for orders 0 and 1". This line must also appear in the T0 report.
7. This is not outcome-based selection: the void is decided by cause (controller collision or executor interrupt) before any output exists, and applies to every attempt with that cause.

## 3. L00003103 ($1.50 at ceiling, almost certainly $0 spent)

1. **Evidence it made no model call:**
   - the process died in `prepare()` (traceback `T0_STATE\s5_logs\0_1.log`) after about 14 seconds, with no recorder file;
   - key usage (1.31649361) matches S minus $1.50 to within about $0.001.

   R0 writes this to `AUDIT\L00003103_ZERO_CALL.md`. Do not edit the ledger or `spend_ledger.py`. The row stays `SETTLED_CEILING`.
2. **Why this matters:** the E2 agent hold is $3.5 for 69 runs. After this row, $2.99 is left, and each run reserves $1.50. If the hold cannot cover the next slot's reservation, that is an **AGENT-lane STOP** and a question that cites the AUDIT note. The plan owner will then decide on a correction. Do not borrow from other holds without a ruling.
3. **Prevention:** with §1 in place, a prepare collision cannot recur. If a future attempt dies **before the agent starts**, R0 records the stage reached in `SLOTS.jsonl` (`failed_stage = prepare`) so the same evidence exists.

## 4. Continue

1. Run the T0-R21 §3 narrowing review for §1, then resume S5 at order 0 attempt 1, one slot at a time.
2. EVAL (PRE-2) and REPLAY (S7) continue unchanged.
3. Report per T0-R19 §6 after the first 3 settled S5 slots. Include each slot's cost, `generation_id` count and wall time, and the E2_AGENT hold remaining.
