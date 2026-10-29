# T0-R6: Windows long paths and console encoding for the nop harness (2026-10-29)

> **Written by:** Claude (plan owner), 2026-10-29. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`. Operational only; no change to PREREG `23`, prompt `25`, gates, caps or steps.
> **Trigger:** S1 nop-harness review retry (`RUN\nop_checks\review.resume5.stderr.log`) exited 1 → `BLOCKED_NOP_HARNESS`. Spend $0.

## 1. Root cause (VERIFIED by the plan owner)

- **Primary:** Harbor's `dirhash` opens `...\artifacts\harbor\manufacturing_v1_01_accounts_payable_review\environment\workspace\pbc_package\documents\agreements\Quelvox Industrial - Loan Agreement 993785604 [EXECUTED].pdf`, a **272-character** path. The file exists (readable via `\\?\`), but `HKLM\SYSTEM\CurrentControlSet\Control\FileSystem\LongPathsEnabled = 0`, so a plain open beyond MAX_PATH (260) fails with `FileNotFoundError`. The executor's `build.py` patch (`RUN\diffs\build_windows_long_paths.diff`) fixes only FAB's own copy step, not third-party readers.
- **Secondary:** Rich crashed on `⠋` (spinner) because the console encoding is `cp1252`. This only masks the error report; it is not the cause.

## 2. Fix

1. **Owner (one-time, admin PowerShell):** set `LongPathsEnabled = 1`, then fully restart the Codex app so new processes pick it up. This is system-wide, standard on Windows 10+, and changes no data.
2. **Executor:** set `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` in the environment of every `fab` / Harbor / Python subprocess for the rest of T0. Record it in `SESSION_RECEIPTS.json`.
3. **Executor:** keep the existing `build.py` long-path patch (I/O only; recorded paths and hashes are unchanged) and log it in `DEVIATIONS.md` as MINOR if it is not already there. **Do not patch** third-party packages (`dirhash`, `harbor`, `rich`) or the harness design.
4. Re-run the nop-harness review unit. If it still exits non-zero, STOP with `BLOCKED_NOP_HARNESS`, the exact error and the files involved.

## 3. Not allowed

- Moving or renaming task files, shortening file names inside artifacts, or relocating the run directory. These would change recorded paths and hashes.
