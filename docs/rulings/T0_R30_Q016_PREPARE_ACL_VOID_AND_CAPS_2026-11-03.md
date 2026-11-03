# T0-R30: Answer to Q016. Void the six prepare deaths, fix `artifacts\harbor`, adjust the bookkeeping caps (2026-11-03)

> **Written by:** Claude (plan owner), 2026-11-03 20:45. **Answers:** `Q016_20261103T064700Z`. No change to PREREG `23` science (69 slots, schedule, k, gates, pins, vote logic), to `build.py` or to the harness.
> **State checked (20:33):**
> - S5 at 26/69 VALID. Orders 26–28 have six attempts that died in `prepare()` (`WinError 5` on `RUN\repo\artifacts\harbor`). Each was ceiling-settled at $1.50, with no generation ids, and key usage stayed at 4.23870485.
> - S6 started at about 14:00 (165 votes), then the session stopped. The last ledger row is L00005551 at 17:11, and L00005550 is still RESERVED.
> - S = 15.524, F = 0.029, H = 12.553.

## 1. The six prepare attempts are void (Option 1)

1. L00004753, L00004755, L00004757, L00004758, L00004759 and L00004760 all died in `prepare()` within seconds, before any model call. Key usage is unchanged across all six, so the evidence is unambiguous.
   - **Cause:** an environment fault on a shared T0 build path, not the agent and not the provider.
   - **Classification:** this is the same class as T0-R22 §2 (decided by cause, before any output exists, no artifact).
2. **SLOTS.jsonl.** Append an end event with status `VOID_INFRA_PREPARE` and `counts_as_slot_attempt: false` for each of the six. Never rewrite existing lines. Orders 26, 27 and 28 restart at attempt 1.
3. **Controller change (authorized).** In `RUN\s5_controller.py`, `done_orders` must treat a later `VOID_CONTROLLER` or `VOID_INFRA_PREPARE` event for an order as superseding that order's earlier `INFRA_FAIL` or `FAILED_ATTEMPT` lines. Only those lines are affected. R-AUDIT reviews the diff, a no-paid-call test passes, and the diff is saved to `AUDIT\T0R30_DONE_ORDERS.diff`.
4. **Prevention.** From now on, any S5 attempt that dies in `prepare()` with no generation id and an unchanged key usage is voided the same way automatically (T0-R29 decision, `high`). The controller must not reserve the next attempt until §2's directory check passes.
5. Log `DEVIATIONS.md`: "MINOR, reported: 6 prepare-stage attempts voided (T0-R30), cause WinError 5 on artifacts\harbor".

## 2. `artifacts\harbor` (owner fixes it, not the executor)

1. **Likely cause.** Access is denied even for listing the directory. That is typical of a directory left in Windows "delete pending" state, or holding an open handle, after a process was cut during `rmtree` (the owner pause at 00:50).
2. **Fix.** The owner does this outside the executor, before resuming:
   - restart Docker Desktop;
   - if listing still fails, reboot the machine.

   The executor does not change ACLs, take ownership or delete the directory itself (T0-R29 §2.5).
3. **Check after the fix.** R0 confirms that `Get-ChildItem RUN\repo\artifacts\harbor` works, or that the directory is absent, before the first S5 reservation. If it is still denied after a reboot, that is an AGENT-lane hard stop.

## 3. Caps: the bookkeeping limits move, the real money guard stays

1. **The ledger overstates real spend.** It now holds seven no-call ceiling rows: L00003103 plus the six above, $10.50 in total. Real key usage is about $4.2 plus S6. The code caps count those phantom dollars and would block both S5 and the later stages.
2. **E2_AGENT soft cap: 13 → 20.**
   - $12.84 is committed, of which $10.50 is phantom.
   - The 43 remaining slots at the measured mean of about $0.09 come to about $3.9.
   - Add $1.50 in flight and a margin.
3. **`ADMISSION`: 30.00 → 40.00.** This is a bookkeeping limit only.
   - **The real money guards are unchanged and remain hard stops:**
     - the $33 key limit, which OpenRouter enforces;
     - T0-R28 §2.5: key `limit_remaining` < $4.00 → campaign-wide STOP;
     - real usage more than 30% over the projection → STOP.
4. **E1b must not open automatically.** Its soft cap formula (`ADMISSION − S − F − H`) would now be inflated. Opening E1b becomes an EVAL-lane hard stop: report the facts, and the plan owner sets the E1b amount by ruling.
5. **Procedure:**
   - make the two-constant edit (as in T0-R28 §2.4) while no paid unit is in flight;
   - save the diff and sha256 to `AUDIT\T0R30_CAPS_PATCH.diff`;
   - R-AUDIT confirms only these constants changed;
   - restart the ledger service and check `snapshot()`;
   - log `DEVIATIONS.md` "BUDGET, reported (T0-R30)".

## 4. Resume S6 and S5

1. **S6** resumes from its cache and journals. Precedents: T0-R16/T0-R21. A settled call with a stored verdict is not resent; a call with no stored verdict gets one retry. RESERVING positions with no ledger row are unsent.
   - **L00005550** (RESERVED) is reconciled first, through the existing path.
2. **S5** resumes at order 26 attempt 1 after the §2 check, one slot at a time. The EVAL and AGENT lanes run in parallel under T0-R19, with recalc serialized.
3. **Update `E2_BUDGET_FACTS.md`.** Every 10 slots, append the measured mean and the real key usage.
