# T0-R27: Owner decision on the E2 agent budget. Stay within the $33 cap and fund S5 from unused E1 money (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 18:15, recording the owner's decision. Follows T0-R26 §2. No top-up and no change to the $33 hard cap or the $26.40 admission threshold. No change to PREREG `23` science (69 slots, k, gates, schedule).

## 1. The owner's decision

1. **All 69 S5 slots run, as PREREG `23` registers them.** No reduction to DEV-only.
2. **No top-up and no higher key limit.** The $33 hard cap and the $26.40 admission rule are unchanged.
3. **Order:** finish the phase that is running (PRE-2) first. Then fund S5.

## 2. Where the money comes from

The E1 hold ($8.2) is far larger than what E1 is spending. PRE-1 and PRE-2 together cost about $1.6 so far. When PRE-2 ends:

1. R0 closes the E1 hold with `close_hold("E1")`. That releases the unused E1 money.
2. R0 recomputes S, F and H, and writes to `HUMAN\OUT\E2_BUDGET_FACTS.md`:
   - **headroom** = $26.40 − (S + F + H) after the release;
   - **E2 agent need** = (remaining slots × measured mean cost per slot) + $1.50 for one reservation in flight + a 25% margin for second attempts.
3. **If headroom ≥ need:** R0 writes a question (AGENT lane) that names the exact amount and **the mechanism**. The current `spend_ledger.py` has no function to raise a stage hold, so the mechanism will need a ruling. The plan owner rules on it then. No ledger edit before that ruling.
4. **If headroom < need:** report the gap in the same question. The owner decides again.

## 3. Until then

S5 stays paused (T0-R26 §2.5). PRE-2 and the other lanes continue. The L00003407 lookup window of T0-R26 §1 is unchanged.
