# T0-R1: Resolution of the S1 stop (2026-10-29)

> **Written by:** Claude (plan owner), 2026-10-29. **Applies to:** the T0 run `runs\FAB_D4_T0_2026-10-29\` launched with prompt `25` r4.
> **Authority:** operational only. No change to PREREG `23`, prompt `25`, gates, thresholds, seeds, splits, caps or steps. Where prompt `25` was underspecified, `23` wins (prompt `25` line 4); this file states how.
> **Input:** `T0_STATE\DEVIATIONS.md` (items T0-S1-001, T0-S1-002, T0-S0-001, T0-S1-003).

## 1. T0-S1-001 (BLOCKER): P07 recalc cache contains 22 FINAL entries → split the copy

Prompt `25` S1 R-EVAL step 7 ("copy the W0 recalc cache into `EVAL\`") did not say that P07 also covers FINAL. `23` §8.1 requires every FINAL cache under `SEALED_FINAL\`. Ruling:

1. R-EVAL copies P07 **through a script process**, keyed by the split manifest (P01):
   - DEV + PILOT entries (23 workbooks) → `EVAL\recalc_cache\`;
   - FINAL entries (22 workbooks) → `SEALED_FINAL\recalc_cache\`.
2. The script writes its stdout/stderr under `SEALED_FINAL\` and returns to R-EVAL's context only: exit code, the two counts (expected 23 and 22), and whether every source entry was copied exactly once (boolean). No FINAL filename, key or content enters any LLM context.
3. The FINAL part of PRE-1 (S4 step 1) reads only `SEALED_FINAL\recalc_cache\`; the DEV + PILOT part reads only `EVAL\recalc_cache\`.
4. Record the split copy in `RECEIPTS.csv` (counts + sha256 of `EVAL\recalc_cache\` manifest; for the sealed part, only the hash computed by the script) and in `ACCESS_LOG.csv`.
5. Close T0-S1-001 as **RESOLVED by T0-R1 §1**, no gate effect (nothing was copied to `EVAL\` before the stop).

## 2. T0-S1-002 (MAJOR): uv cache outside OUTPUT DIR → authorized, no action

The global uv package cache (`C:\Users\ADMIN\AppData\Local\uv\cache`) holds public Python packages only, like Docker's image store. **Owner-authorized override:** `uv` may keep using its default global cache for the rest of T0 (this avoids re-downloading packages on a metered network). Nothing else may be written outside OUTPUT DIR. Close as **ACCEPTED**.

## 3. T0-S0-001 (MINOR): R0 checked existence of two synthetic files in `SEALED_FINAL\` → accepted

The files were dummy firewall-test files; no content, FINAL data, rubric or verdict was read. Close as **ACCEPTED, no effect**. From now on R0 never lists or stats `SEALED_FINAL\`; only R-EVAL (by script) and R-VERIFY (hash only) touch it.

## 4. T0-S1-003 (FINDING): P08 `common.py` reads `tests\rubric.json` for the output filename → read it from `instruction.md`

`common.py` line 44 (`task_out_name`) reads only the `"output"` field of `rubric.json`. The same filename is stated in the **visible** task prompt: `instruction.md` contains `Save to \`/workspace/<name>.xlsx\``. Ruling:

1. In R-AUDIT's **copy** (`AUDIT\replay\scripts\common.py`), replace `task_out_name` with a parser that takes `<name>.xlsx` from the `Save to \`/workspace/...\`` line of `instruction.md`. Exactly one match per task, else STOP for that task and report. Record the diff.
2. R-AUDIT never opens `tests\` or `rubric.json`.
3. **Equivalence check by R-EVAL** (allowed to read rubric), DEV + PILOT only, by script: compare the instruction-derived name with `rubric.json["output"]` for the 23 tasks and return only `n_match / 23` to R-AUDIT. Expected 23/23; any mismatch → STOP and report the count only.
4. Replay stays DEV + PILOT only (never FINAL), as in `23` §4.1.

## 5. Resume

Resume per prompt `25` §7.6 in the same thread (`RESUME`) with this file attached. Step 0 re-checks run as usual. Log `T0-R1` in `SESSION_RECEIPTS.json` and reference it in `DEVIATIONS.md` for each closed item.
