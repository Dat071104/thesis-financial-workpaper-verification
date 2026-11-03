# T0-R32: Answer to Q018. S5 SOFT_CAP at order 64 cleared itself when lookups settled (2026-11-04)

> **Written by:** Claude (plan owner), 2026-11-04 04:47. **Answers:** `T0_STATE\QUESTIONS\Q018_20261103T213043Z.md`. No change to caps, admission, holds, ledger rows, PREREG `23` or prompt `25`.
> **State checked (04:45):**
> - Order 64 was refused with SOFT_CAP at 04:29: committed 18.84 against the cap of 20, leaving 1.16 against the 1.50 reservation.
> - Two `LOOKUP_PENDING` rows each held 1.50 at the time: L00006837 (order 54) and L00007219 (order 63).
> - Both were settled at their priced sums at 04:36 (0.0602 and 0.0634). Order 64 started at 04:38 (L00007235).
> - Key remaining is 23.61.

## Ruling

1. **R0's decision of 04:36 is confirmed.**
   - SOFT_CAP from too many open $1.50 reservations is a bookkeeping wait, not a T0-R29 §2 money stop. The cap is not changed.
   - R0 settles open lookups at their priced sums and reserves the next slot only when headroom is at least 1.50.
2. **Standing rule.** A future SOFT_CAP refusal is handled by R0 as above, without a question, as long as both of these hold:
   - it is caused by open `LOOKUP_PENDING` reservations;
   - settling them restores headroom.

   If headroom stays below 1.50 after every open row is settled, that is a hard stop: write a Q file, and the plan owner decides any cap change.
3. **Remaining S5 orders 64–68** run one at a time as before. The expected cost is well under the cap: about $0.1 each, plus $1.50 in flight.
