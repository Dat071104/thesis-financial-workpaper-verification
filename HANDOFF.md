# HANDOFF: entry point for the next session (Claude / advisor)

**Updated:** 2026-10-28, Claude (plan owner). This file replaces `docs/handoffs/11_ADVISOR_HANDOFF_CLAUDE_2026-10-10.md` and is always the current version: each session edits it in place instead of creating a new numbered file.

## 1. Reading order

1. This file.
2. `STATE.md`: status, next steps, session history.
3. `docs/plan/31_ROADMAP_2026-10-23.md` (r3): the plan from here to the thesis, phase by phase, including what must be true before paying (§3b).
4. `PIPELINE.md`: roles, rules, folder conventions (§6).
5. The frozen T0 plan and its run prompt: `docs/plan/23_PREREG_V2_T0_2026-10-19.md` (**FROZEN r3**, sha256 in the external `.sha256` file) and `docs/prompts/25_PROMPT_LUNA_T0.md`.
6. The latest rulings: `docs/rulings/33_RULING_PARTNER_P2_AND_DAY_D_2026-10-28.md` (partner P2, backbone/executor, day-D sequence), `docs/rulings/30_RULING_B0_READY_FOR_API_2026-10-23.md` (build accepted, receipt template) and `docs/rulings/26_PHAN_QUYET_SOL_T0_2026-10-22.md` (Sol T0 review).
7. Only when needed: `docs/plan/01` + `02` (plan v3 + A2), rulings `14` (A3), `18` (A4), `22` (A5), `.agents/skills/d4-*`.
8. Claude's memory snapshot: `memory/claude/MEMORY.md`. The live copy lives in the Claude Code project memory folder.

Old paths in older files or receipts: see `PATH_MAP.md`. Older numbered files may be in Vietnamese; `README.md` gives an English title for each.

## 2. Where we are (10/28)

- **Engineering core: DONE (mock).** The Sol builder delivered B0 `READY_FOR_API` (commit `199f7e6`, branch `build/sol-dev`, worktree `D:\GRADUATION_THESIS\d4-build`). Accepted in ruling `30`: PASS WITH ISSUES, no blockers.
- **Independent verification: ACCEPTED WITH OPEN ITEMS** (ruling `33`). Pai's work is on branch `test/Pai_baseline` @ `737ab15` (never merge it into `main` before `V2C_INPUT_PACKAGE`). Receipt `docs/receipts/SV2_PREGRADE_SNAPSHOT_2026-10-28.md` SIGNED 10/28; P2 closed. Team runbook: `deliverables/team/34_RUNBOOK_P3_P5_2026-10-28.pdf`.
- **Paid scientific evaluation: NEXT.** T0 starts on day D, when the owner funds the keys. No data cleaning is needed first (`31` §3b).
- **No scientific result exists yet.**

## 3. Owner decisions

| # | Item | Status |
|---|---|---|
| OD-T0-1 | Add `gemini-4-argon` as judge-3? | **Settled 10/22: not in T0.** Deferred to v2-C as a candidate sensitivity check (budget: fixed k = 3 and the reserve order squeeze the $33 cap). |
| OD-T0-2 | Fund ≈ $60; two keys (`D4-T0` $33, `D4-BUILD` $20) | **Open, done last**, after the partner package is sent and the `31` §3b checklist is ticked. |
| OD-T0-3 | Send `24` to Sol | **Done:** Sol review 10/22, ruling `26`. |
| OD-T0-4 | Grader roles | **Settled 10/22: (a-strict).** Exactly two graders, SV1 and SV2; SV2 snapshot before the first grading packet; afterwards only deterministic infrastructure, demo shell, and bug fixes that change no parameter. |
| OD-T0-6 | Backbone after `gpt-6.1-terra` release | **Settled 10/28:** backbone stays `gpt-6-luna`; T0 executor = `gpt-6.1-terra` (prompt `25` r3); terra backbone = X2 candidate in v2-C. Fund `D4-BUILD` only after G2 ≠ NO-GO. |
| OD-T0-5 | Timeline message to the professor | Owner said not needed (10/22). Relative timeline: Report #1 ≈ D+6. |

**Main judge stays `gpt-5.6-luna`.** The paper's numbers (13/45, 87.34%) were produced by this judge, so G1 is comparable to the paper only with the same judge. `claude-sonnet-5.5` is judge-2, from a different family, against same-family bias. OpenRouter prices read 10/19 (REPORTED), $ per 1M tokens in / out: luna judge $0.20 / $1.20, sonnet-5.5 $2 / $10, gemini-4-argon $2 / $10.

## 4. Claude's next tasks

1. On a STOP report from the T0 executor: diagnose only, no improvised re-runs. Next numbered files: `35` (G1/G2 ruling), `36` (B1 ruling).
2. At day D: check the T0 launch block of `25` is complete.
3. When Luna returns the T0 package: verify hashes; rule G1/G2; write Report #1 for the professor in `deliverables/advisor/`.
4. If G2 ≠ NO-GO: B1 needs no new prompt. The owner tells the builder "Continue with Phase B1 per prompt 28 §3 and ruling 30 §3–§4."
5. After every step: update `STATE.md` and this file, rebuild `MANIFEST.sha256`, commit and push.

## 5. Repository facts

- Local: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\`. Remote: `https://github.com/Dat071104/thesis-financial-workpaper-verification` (private).
- Branches: `main` (plans, rulings, prompts, deliverables) and `build/sol-dev` (method code, `199f7e6`, unmerged until `V2C_INPUT_PACKAGE`).
- `runs/` (≈ 1.8 GB: FAB data, run outputs, an env copy) and `_handoff/` (zips) are git-ignored. Old paths such as `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05` still work through junctions.
- The 10/22 consolidation was QA-checked (file counts, 163 hashes, secret scan); details in `STATE.md` history.

## 6. Known traps

- `D:\GRADUATION_THESIS\AGENTS.md` is the Groq directive of another project. D4 prompts waive it: **no Groq, no key rotation**.
- Never read, print or commit `.env` or keys. The P0 A3 grader reads a `.env`, so T0 uses an env-only loader (written into `25`).
- The FAB release has no scores and no output workbooks of the 450 review runs. E1b = replay, then grade.
- Docker is fragile. The harness does not call the judge without `--grade`.
- Claude is the advisor: no experiments, API calls or Docker unless the owner says so explicitly in that session. Default output = ruling or checkpoint + a prompt for Luna or Sol.
- Language: every repository file in English; chat reports to the owner in Vietnamese.
