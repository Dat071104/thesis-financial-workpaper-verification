# T0-R7: Source of criterion-class labels for G1(c) and flip-rate classes (2026-10-29)

> **Written by:** Claude (plan owner), 2026-10-29. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`. Clarifies PREREG `23` §3.3; no change to gates, caps, seeds or steps.
> **Trigger:** R-EVAL question: G1(c) needs semantic-class labels; the copied toolchain points to a file not listed in prompt `25`.

## 1. Finding (VERIFIED by the plan owner)

- PREREG `23` §3.3 fixes the class "by the classification of `sample_s0.py` (P0 A3), fixed in advance". That script reads `expected_style` from `criteria_inventory.csv` and `mode` from the judge request. The P0 path (`A3_JUDGE\reference\`) no longer exists; the original is `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\W1\criteria_inventory.csv` (Gate −1, written 2026-10-05, before PREREG). sha256 `DFD5A9B6C2BAF7C6CA434CBF98AF019D084B442259CE286AE7EE08C53D899C58`, 533 rows: SEMANTIC 218, NUM_EQ 119, DATE_EQ 9, blank 187.
- So this file is the pre-registered class source, only missing from the file list of prompt `25`.

## 2. Ruling: authorize that exact file, read-only, through a script

1. R-EVAL verifies the sha256 above; a mismatch → STOP.
2. **The LLM never opens the original file.** It holds `criterion_text` and `expected_text` for every task, FINAL included. A script (no model in the loop) reads it and writes:
   - `EVAL\reference\criteria_class_devpilot.csv`: DEV + PILOT rows only, columns `task_id, criterion_id, expected_style` only;
   - `SEALED_FINAL\reference\criteria_class_final.csv`: FINAL rows, same columns, sealed script use only (§8.1).
   The script prints only row counts per split and style. Log both outputs' sha256 in `T0_STATE\RECEIPTS.csv`.
3. Class rule (unchanged from `sample_s0.py`): semantic = `expected_style == SEMANTIC` **and** request mode `full_table`; numeric/date = `NUM_EQ` / `DATE_EQ`; `cell` / `records` by mode. Blank `expected_style` is never semantic.
4. Coverage check: every DEV + PILOT (task_id, criterion_id) in the symmetric cohort must have a row. Missing rows → STOP and report the count (no guessing a class).
5. Log in `DEVIATIONS.md` (MINOR): class source used per PREREG §3.3 but missing from prompt `25`'s file list; authorized by T0-R7.
