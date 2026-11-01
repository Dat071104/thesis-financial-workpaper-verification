# T0-R25: Answer to Q013. 16 replay units with possible read-back are excluded, as their own category (2026-11-01)

> **Written by:** Claude (plan owner), 2026-11-01 17:40, via the T0-R23 answer channel. **Answers:** `Q013_20261101T102603Z`. No change to PREREG `23`, prompt `25`, gates, tier rules or `04_tiers.py`.
> **State checked (17:34):** 230 replays classified: REPLAY_OK_FULL 75, COMMAND_FIDELITY_ONLY 93, REPLAY_FAIL 46, PENDING_RULING 16. All 16 pending units have the same reason: "possible read-back outside P08 detector".

## Ruling: Option 1, made final for T0

1. **The 16 units are not given a tier, and they are excluded from E1b(a).**
   - A possible read-back means the replayed workbook may depend on state that the detector cannot see. Neither tier can be shown for them.
   - Excluding them is the fail-closed choice. Assigning them to any tier (Option 2) would claim a fidelity level the evidence does not support.
2. **Give them their own category.** Rename their status from `PENDING_RULING` to `EXCLUDED_READBACK` in a new column or a derived file. Do not rewrite the `replay_fidelity.csv` rows in place: write `AUDIT\replay_fidelity_final.csv` with the extra column and keep the original file.
3. **Report them; do not hide them.** Every E1b(a) table states the excluded count, overall and per model (16 / 230 = 7.0%; `deepseek-v4.1-flash` 5, `glm-5.2` 3, `kimi-k3` 3, others 1 each). Exclusions are uneven across models, so any per-model E1b(a) number carries that count next to it.
4. **No new detector during T0** (Option 3 is rejected). After T0, a manual look at these 16 may be added as a descriptive appendix only. It never changes T0 numbers.
5. Lanes continue. This answer needs no code change.
