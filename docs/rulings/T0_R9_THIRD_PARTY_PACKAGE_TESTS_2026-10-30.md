# T0-R9: Third-party package `tests` directories in the agent container (2026-10-30)

> **Written by:** Claude (plan owner), 2026-10-30. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`. Clarifies P12 (`docs\prompts\10_PROMPT_LUNA_E0_SMOKE.md` lines 149, 154) as used by prompt `25` S2; no change to gates, caps or steps.
> **Trigger:** S2 firewall audit → `BLOCKED_FIREWALL`: the DEV review container shows pandas and NumPy `tests` directories. No rubric, gold or FAB task path was found; network failed as required; spend $0.

## 1. Ruling

- In P12, "tests visible" means the **FAB task's** `tests\` (rubric, template, verifier) and anything derived from it. Unit-test suites that pip installs inside third-party packages (`.../site-packages/pandas/tests`, `.../numpy/.../tests`) are library code. They hold nothing about any FAB task, so they are **not** a firewall breach.
- This holds only if the check in §2 passes. Otherwise `BLOCKED_FIREWALL` stands.

## 2. Check (script only, no LLM reading of file contents)

1. Every `tests` hit lies under a `site-packages` or `dist-packages` directory, and each file path is listed in the `RECORD` file of an installed distribution (`*.dist-info/RECORD`). Paths are compared; no file contents are printed.
2. None of the hits contains a file named `rubric.json`, `template.xlsx`, `solution*` or `gold*`, or any FAB task_id string (searched by script; the output is only counts).
3. Write the result to `AUDIT\FIREWALL.md` as a new section `T0-R9 package-tests check`, with counts per package and the verdict.

Both pass → S2 firewall = PASS for this item; continue. Any failure → keep `BLOCKED_FIREWALL` and report the failing paths.

## 3. Not allowed

- Deleting the package test directories or changing the Dockerfile/image (an unregistered harness change; PREREG `23` §1).
- Any change to the task's `network_mode: none` or the Harbor mounts.

## 4. Log

- `DEVIATIONS.md`: none needed (clarification). Record "T0-R9 applied" in `SESSION_RECEIPTS.json`. The own-trajectory visibility under `/logs/agent` stays the known nonblocking P12 hazard.
