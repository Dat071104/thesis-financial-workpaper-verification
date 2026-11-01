# T0-R24: Answer to Q012. Every indeterminate replay unit goes to PENDING_RULING (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 17:15, via the T0-R23 answer channel. **Answers:** `Q012_20261101T100442Z`. No change to PREREG `23`, prompt `25`, gates or tier rules.
> **State checked (17:10):** S7 replays 230/230 done; S5 1/69 slots valid; PRE-2 resumed; S = 2.9195, F = 1.50, H = 21.5899.

## Ruling: Option 2, generalized

1. **Hold every indeterminate unit.** Any unit that `04_tiers.py` cannot classify (`FidelityIndeterminate`, whatever the reason text) is recorded as `PENDING_RULING` with that reason. Its files are kept unchanged. The script then continues with the next unit.
   - This extends T0-R19 §2.4 (no-op cases) to every indeterminate reason. The rule stays fail-closed: no tier is chosen for a case the script refuses.
2. **The only permitted change** is in `04_tiers.py`: catch `FidelityIndeterminate` per unit, write the `PENDING_RULING` row with the reason, and continue.
   - Tier rules for determinate units do not change.
   - Save the diff with before/after sha256 to `AUDIT\T0R24_TIERS_PATCH.diff`.
   - R-AUDIT reviews it.
   - Log `DEVIATIONS.md` MINOR.
3. **Re-run the classification over all 230 units.** Write `AUDIT\replay_fidelity.csv` and a summary with counts per tier and per pending reason.
4. **Report the pending units to the plan owner as one batch** (one question file, listing units and reasons), not one question per unit. The plan owner will rule on them together. Until then they are excluded from any E1b(a) comparison and counted as pending.
5. **Option 3 is rejected:** it would assign a tier the script refused to choose.
