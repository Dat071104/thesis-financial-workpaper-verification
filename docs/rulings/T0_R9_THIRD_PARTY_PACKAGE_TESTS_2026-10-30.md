# T0-R9: Third-party package `tests` directories in the agent container (2026-10-30, r2)

> **Written by:** Claude (plan owner), 2026-10-30. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`. Clarifies P12 (`docs\prompts\10_PROMPT_LUNA_E0_SMOKE.md` lines 149, 154) as used by prompt `25` S2; no change to gates, caps or steps.
> **Trigger:** S2 firewall audit â†’ `BLOCKED_FIREWALL`: the DEV review container shows pandas and NumPy `tests` directories. No rubric, gold or FAB task path was found; network failed as required; spend $0.

## 1. Ruling

- In P12, "tests visible" means the **FAB task's** `tests\` (rubric, template, verifier) and anything derived from it. Unit-test suites that pip installs inside third-party packages (`.../site-packages/pandas/tests`, `.../numpy/.../tests`) are library code. They hold nothing about any FAB task, so they are **not** a firewall breach.
- This holds only if the check in Â§2 passes. Otherwise `BLOCKED_FIREWALL` stands.

## 2. Check (script only, no LLM reading of file contents)

> **r2 (2026-10-30):** r1 required every substring hit to be under `site-packages`/`dist-packages`. That was too narrow: the substring search also matches OS files (10 of 3,266 hits: CPython `lib-dynload`, a COIN-OR library, LibreOffice's Basic `SFUnitTests`, a kernel `/sys` parameter). r2 replaces the location rule with an ownership rule.

1. **Ownership.** Every `tests` substring hit must be one of:
   - (a) a path listed in the `RECORD` of an installed Python distribution (`*.dist-info/RECORD`), or a file of the CPython install under `/usr/local/lib/python3.*` (the image's Python build);
   - (b) a path owned by an installed Debian package (`dpkg -S <path>` succeeds, or the path is in `/var/lib/dpkg/info/*.list`);
   - (c) a kernel virtual filesystem path under `/proc` or `/sys`.
   Paths are compared; no file contents are printed. Report counts per class (a/b/c) and per owning package.
2. All hits outside `/proc` and `/sys`: no file named `rubric.json`, `template.xlsx`, `solution*` or `gold*`, and no FAB task_id string inside any file (searched by script; the output is only counts).
3. Write the result to `AUDIT\FIREWALL.md` as a new section `T0-R9 package-tests check`, with the counts and the verdict.

Any hit that fits none of (a)â€“(c) â†’ keep `BLOCKED_FIREWALL` and report only those paths.

Both pass â†’ S2 firewall = PASS for this item; continue. Any failure â†’ keep `BLOCKED_FIREWALL` and report the failing paths.

## 3. Not allowed

- Deleting the package test directories or changing the Dockerfile/image (an unregistered harness change; PREREG `23` Â§1).
- Any change to the task's `network_mode: none` or the Harbor mounts.

## 4. Log

- `DEVIATIONS.md`: none needed (clarification). Record "T0-R9 applied" in `SESSION_RECEIPTS.json`. The own-trajectory visibility under `/logs/agent` stays the known nonblocking P12 hazard.
