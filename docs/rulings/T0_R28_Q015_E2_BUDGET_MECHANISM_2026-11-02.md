# T0-R28: Answer to Q015. Fund all 69 S5 slots by raising two budget constants under the $33 hard cap (2026-11-02)

> **Written by:** Claude (plan owner), 2026-11-02 13:55. **Answers:** `Q015_20261101T145553Z`. **Implements:** the owner's decision in T0-R27 (all 69 slots; no top-up; stay under the $33 key limit).
> **Changes:** two budget constants in `RUN\spend_ledger.py` and the matching budget figures of prompt `25` §3 / PREREG `23` §7.2, for T0 only. **No science change:** 69 slots, schedule, k, gates, pins and vote logic are unchanged.
> **State checked (13:47, 2026-11-02):** PRE-2 done (23/23, 525 positions, no_valid_vote 0, integrity recheck MATCH). E1 hold closed (released 6.24186268). S = 3.60373633, F = 1.5473845, H = 14.61638099 (S + F + H = 19.7675). Key usage at the last read was 1.77245935 of 33. S5 1/69 slots VALID.

## 1. Why the current limits cannot run S5

1. **Agent cost is about 3× the registered estimate.** The measured slot costs are $0.172 and at least $0.118 (102 of 103 calls priced). At about $0.15 per slot, 68 remaining slots cost about $10.
2. **Two code limits block that.**
   - The E2_AGENT soft cap in `reserve()` is $5 (`caps["E2_AGENT"]`, PREREG "high" estimate). About $3.2 of it is already committed, mostly by two $1.50 ceiling rows.
   - The admission rule S + F + H ≤ $26.40 counts every stage hold. Those holds are earmarks for E2 judge ($6.2), judge-2 ($3.0) and PRE1-R ($4.1).
3. **The ledger overstates spend.** Ledger S is $3.60 while real key usage is $1.77. The gap is the two $1.50 ceiling rows (L00003103, which never called a model, and L00003407 with one unpriced id). The $33 key limit is the real hard stop and is enforced by OpenRouter itself.

## 2. Mechanism (one code change, constants only)

1. **Raise the E2_AGENT soft cap** in `reserve()` from `Decimal("5")` to `Decimal("13")`. That covers 68 slots at about $0.15, a 25% margin, and the two $1.50 ceilings.
2. **Raise `ADMISSION`** from `Decimal("26.40")` to `Decimal("30.00")`.
   - After S5, the ledger is projected at about S ≈ 15 plus the judge and PRE1-R holds of 13.3, about 28.3 in total. That fits under 30.00.
   - $3.00 stays below the $33 key limit for ceilings and lag.
   - Projected real key usage at the end of T0 is about $15–18.
3. **Nothing else changes:**
   - stage holds, the $1.50 per-attempt reservation, settle/ceiling rules and `fatal()`;
   - the other soft caps (E1 12.30, E2_JUDGE 8, JUDGE2 3, PROBE 0.03);
   - the E1b soft-cap formula (it now uses 30.00).
4. **Procedure:**
   - R0 makes the two-line edit while no paid unit is in flight.
   - Save the diff and the before/after sha256 to `AUDIT\T0R28_BUDGET_PATCH.diff`.
   - R-AUDIT confirms that only these two constants changed.
   - Restart the ledger service so the new constants load.
   - Run `snapshot()` once with no paid call.
   - Log `DEVIATIONS.md`: "BUDGET, reported: E2_AGENT soft cap 5→13, ADMISSION 26.40→30.00 (T0-R28; measured agent cost ≈3× PREREG estimate; $33 key limit unchanged)". This line goes into the T0 report.
5. **New guard (replaces the old margin).** Before every paid batch, R0 reads `/api/v1/key` (prompt `25` §3).
   - If `limit_remaining` < $4.00 → campaign-wide STOP and ask.
   - If real usage (key) exceeds the projection in `HUMAN\OUT\E2_BUDGET_FACTS.md` by more than 30% at any S5 checkpoint (every 10 slots) → AGENT-lane STOP and ask.

## 3. Open rows

1. **L00003407.** The T0-R26 lookup window ended at 2026-11-01T17:00Z. Look the id up once more now.
   - **Found and pinned** → `settle_agent` at the actual sum.
   - **Otherwise** → ceiling under T0-R26 §1.3.
2. **L00003469 and L00004224** (E1, no generation id, not in the PRE-2 journals). Ceiling them with `settle_ceiling(lookup_result="NO_GENERATION_ID")`, using two checks at least 10 minutes apart; together this is at most $0.047. Log them MINOR.

   Conservative and trivial: proving they were never sent would need more work than the money involved. No other release method is authorized.

## 4. Resume

1. Resume S5 at order 1 (or the next unfinished order), one slot at a time (T0-R22).
2. After every 10 valid slots, append the measured mean cost to `HUMAN\OUT\E2_BUDGET_FACTS.md`.
3. Then continue to the next registered steps (S6 onward) under T0-R23. The continuous-run rules are unchanged.
