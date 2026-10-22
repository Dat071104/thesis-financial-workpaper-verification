---
name: thesis-d4-repo-location
description: Since 2026-10-22 ALL D4 material lives in one repo D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification (git → private GitHub Dat071104/thesis-financial-workpaper-verification); entry = HANDOFF.md
metadata:
  node_type: memory
  type: project
  originSessionId: 1e7807cc-57b0-48d5-8a0c-8e196bc5d257
  modified: 2026-10-22T07:57:44.432Z
---

On 2026-10-22 the owner had me consolidate everything D4 into `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\`. It is the old `FAB_D4_PLAN_CORE_2026-10-08` git repo, moved with its history, and the remote is the private GitHub repo `Dat071104/thesis-financial-workpaper-verification` (branch `main`).

Layout:
- `HANDOFF.md` is the session entry point, then `STATE.md` (was `FAB_D4_PIPELINE\01_STATE_D4.md`), `PIPELINE.md`, `PATH_MAP.md` (old → new path) and `README.md`.
- `docs\{plan,rulings,prompts,handoffs,reviews}`; numbered files 00–25 keep their names.
- `deliverables\{advisor,partner,expert,slides}`; `evidence\{PREP1,PREP1B,REDTEAM_2026-10-11}`; `history\` holds the old 10/05–10/07 packages; `memory\` holds a snapshot of my memory.
- `runs\{FAB_GATE_M1_2026-10-05,FAB_P0_2026-10-06,FAB_D4_E0_2026-10-11}` is git-ignored, about 1.8 GB. The old `D:\GRADUATION_THESIS\<name>` paths are **junctions** to it, so receipts still resolve. `FAB_D4_PLAN_CORE_2026-10-08` is a junction to the repo root.

**Why:** the owner wanted one tidy place with full authority, and the repo is what Sol, Luna and the partner share.

**How to apply:**
- Write new D4 files into this repo.
- T0 output goes to `runs\FAB_D4_T0_<date>\`.
- The next number is `26` (`26_PROMPT_LUNA_BUILD_DEV`).
- Commit and push after each step.
- Never commit `runs\` (it has FAB data and an `env_copy`).

See [[thesis-meta-auditor-role]].
