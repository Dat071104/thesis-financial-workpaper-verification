# STATE D4: current status (Claude updates this after every step)

**Last update:** 2026-10-28, Claude (partner P2 ruling `33`, snapshot receipt draft, prompt `25` r3). Entry point: `HANDOFF.md`.

## Status in three layers (2026-10-28)

| Layer | Status | Evidence |
|---|---|---|
| 1. Engineering core | **DONE** (mock only) | B0 `READY_FOR_API`, ruling `30` |
| 2. Independent verification | **ACCEPTED WITH OPEN ITEMS** (ruling `33`) | Pai: 148 independent tests + 140 builder = 288 pass; M0–M5 reviews; mock demo. Open: receipt signatures, M5 rerun, review index |
| 3. Paid scientific evaluation | **NEXT** | T0 (prompt `25`) starts on day D, when the owner funds the keys |

**No scientific result exists yet.**

## Latest (10/28): partner P2 accepted; receipt draft; prompt 25 r3

- Pai's branch `test/Pai_baseline` @ `737ab15` (= `199f7e6` + tests, demo, reviews). No method code changed (VERIFIED). Ruling `33`: P2 ACCEPTED WITH OPEN ITEMS; M2 → DEFERRED to P5c; M5 closable by rerunning the 8-task mock suite.
- Receipt `docs/receipts/SV2_PREGRADE_SNAPSHOT_2026-10-28.md` (17 partner files hashed) **SIGNED 10/28** (Dat; Pai's consent relayed by Dat, Pai to confirm). **P2 closed.**
- Runbook for the team: `deliverables/team/34_RUNBOOK_P3_P5_2026-10-28.{html,pdf}` (P3 sub-steps, money, grading, P4 outcomes, Report #1, P5).
- F33-01: the owner's local merge of Pai's branch into `main` was undone (`main` reset to `3750dc1`; merge kept on local branch `backup/merge-39903c6`). `3750dc1` had never reached GitHub; pushed now.
- OD-T0-6 settled: backbone stays `gpt-6-luna`; executor = `gpt-6.1-terra` (fallback luna max, never mixed). Prompt `25` r3 pre-fills the launch block (key file `D:\GRADUATION_THESIS\_keys\D4_T0.key`, graders Dat/Pai). `gpt-6.1-terra` as backbone = candidate X2 transfer check in v2-C. Fund `D4-BUILD` only when G2 ≠ NO-GO.

## (10/23, afternoon): repo cleanup, roadmap 31 r3, handbook 32

- The owner and Codex asked whether data cleaning is needed before paying. Answer, now written in `31` §3b: **no**. FAB stays as published, the split is frozen, and all preparation (working copies, two Dockerfile pin fixes, E0 patches, env-only judge loader, preflight checks, firewall audit) is done by Luna at $0 inside T0 (`25` Step 0, S1, S2). Grader *agreement with humans* cannot be confirmed before paying: that is G1, measured inside T0.
- `31` r3 adds: the three-layer status, repository and branch facts, the pre-payment readiness checklist (§3b), the "money follows evidence" rule (§5 rule 7), four FAQ entries. No phase, gate, threshold or budget changed.
- `29` r2.1: access note (repo URL, collaborator invite, branch, handbook `32`).
- `deliverables/partner/32_PARTNER_HANDBOOK_PAI_EN_2026-10-23.{html,pdf}`: the partner handbook, corrected from the owner's first version (now kept in `history/`). Fixes: verified repo URL and branch, three-layer status, readiness box, concrete clone commands.
- Live top-level files (`README.md`, `HANDOFF.md`, `STATE.md`, `PIPELINE.md`) are now in English. Older numbered files keep their original language and bytes (several are frozen or hashed); `README.md` gives an English title for each.
- Remote verified with `git ls-remote`: `main` and `build/sol-dev` (`199f7e63eb49…265e`) are on origin.

## (10/23, morning): B0 READY_FOR_API accepted; roadmap 31

- The Sol builder finished Phase B0: commit `199f7e6` on `build/sol-dev` (worktree `D:\GRADUATION_THESIS\d4-build`). 140 tests pass; all 8 DEV tasks run on mocks for every arm and baseline; 415 artifacts byte-identical over 2 runs; B3 repaired 460/460 planted errors; aggregate CI coverage 0.955; $0 spent. The builder stopped once (threshold mismatch between plan `01` §7.2 and `23` §5.7), resolved by `28a`; re-exported per `28b` (both recorded in `30` appendix A).
- Ruling `docs/rulings/30_RULING_B0_READY_FOR_API_2026-10-23.md`: **ACCEPTED, PASS WITH ISSUES**, no blockers. Claude's own checks (VERIFIED): pytest re-run 140 pass; no secrets, no file > 5 MB, no forbidden paths; network and env access only in `llm/client.py`.
- Answers to the builder (`30` §4): token pin from the T0 receipt; no harness adapter in B1 (use E2 outputs); add a stratum of 20 gate-rejected blocks to measure false rejects; power assumptions set by Claude in v2-C.
- **Critical path:** the `SV2_PREGRADE_SNAPSHOT` receipt (template `30` §5) must exist before CALIB. The partner wrote no method code, so the receipt = sha of `PARAMS_SNAPSHOT_B0` (`9444703e…a772`) + the partner's file list (may be empty) + two signatures.
- `build/sol-dev` is pushed and **not merged into main** (waits for `V2C_INPUT_PACKAGE`). Proof folders (`d4-build/build/B0_PROOF_RUN*`, …) exist only on this machine; do not delete them.

## Next steps

1. **Owner:** send Pai the DEV folder privately; Pai closes ruling `33` §4 items (non-blocking). Follow runbook `34`.
2. **Owner:** `docker info`; fund key `D4-T0` ($33 hard limit) and write it to `D:\GRADUATION_THESIS\_keys\D4_T0.key`; fill the output-dir date in `25`. That day is **D**. `D4-BUILD` ($20) only after G2 ≠ NO-GO.
3. **Luna:** T0 (prompt `25`), output to `runs\FAB_D4_T0_<date>\`.
4. **Claude:** check the T0 package, rule G1/G2, write Report #1 for the professor (≈ D+6).
5. If G2 ≠ NO-GO: the owner tells the builder "Continue with Phase B1 per prompt 28 §3 and ruling 30 §3–§4."
6. In parallel: the partner's P2b/P2c/P2d; Claude reviews `SV2_REVIEW_B0.md`.

## Settled decisions

| Item | Status |
|---|---|
| Direction #4 | PRIMARY. Topic search stopped. FinchAudit kept as backup only. |
| Method | EIR (Evidence-First Independent Reperformance), two arms: **M** (on W0) and **M_R** (on the reviewed workbook W_B1). Built on mocks (B0); real-LLM tuning only in B1, after G2. |
| PREREG-T0 | `23` r3 **FROZEN 2026-10-22**, sha256 `f00c12e987b6bfde96ccd4cf426ce8f9ac4a0613aff3ec62720d2c85371d02f5` (external file `docs/plan/23_PREREG_V2_T0_2026-10-19.sha256`). Changes only by versioned amendment. |
| Split | DEV 8 / PILOT 15 / FINAL 22, signed 10/10 (manifest sha `a0357c8c…7f97`). FINAL is the only independent confirmatory set. |
| Graders | Exactly two: SV1 (owner) and SV2 (partner), option **(a-strict)**: snapshot before any grading packet (`23` §6.2). |
| Judges | Main judge `gpt-5.6-luna` (same judge as the FAB paper, so G1 is comparable); judge-2 `claude-sonnet-5.5` (different family). Judge-3 `gemini-4-argon` deferred to v2-C. |
| Backbone | `gpt-6-luna`, effort medium (owner, 10/07; reconfirmed 10/28, OD-T0-6). Executor for T0: `gpt-6.1-terra` (ruling `33`). |
| Roles | Claude = plan owner; Sol = reviewer (and, in a separate session, builder per `28`); Luna = executor; partner = independent tests, review, demo, grader; owner decides (`PIPELINE.md` §1). |
| Earlier gates | P0 CLOSED (infrastructure only). PREP-1, PREP-1b, E0 smoke: ACCEPTED, PASS WITH ISSUES (rulings `04`, `07`, `12`). |

## Verified facts (still relevant)

| Fact | Consequence |
|---|---|
| Split DEV = mfg_01 (8), PILOT = mfg_03 + stf_01 (15), FINAL = mfg_02 + stf_02 + stf_03 (22) | Signed by Claude |
| FAB release has **no** scores and **no** output workbooks for the 450 review runs; only trajectories | E1b = replay, then grade |
| Paper: 28.89% = 13/45; the denominator 44 / je_risk is not confirmed | G1(a) uses both conventions |
| Harness: without `--grade` the judge is not called; containers run with `network_mode: none` | T0 never uses `--grade` |
| One judge pass on 45 W0 ≈ 346 requests, 6.08M tokens ≈ $2.18 (P0 A3 dry run) | j ≈ $0.03–0.10 per workbook |
| E0 smoke cost $0.17; median $/run: B1-NEW $0.027, FRESH $0.038, MERGE $0.019 | Basis for the T0 budget |
| The P0 A3 grader loader reads a `.env` | T0 replaces it with an env-only loader (`25` S1) |

## Budget (INFERENCE; re-estimated after P5)

| Block | Cap or estimate |
|---|---|
| P2 (now) | $0 |
| T0 (P3) | ≤ $33 hard key cap |
| B1 (P5) | ≤ $20 hard key cap; stop at $16 |
| E3 PILOT (P7) | ≈ $30–50 |
| Augmentation (P8) | $0–85, only if power requires it |
| E4 FINAL (P9) | ≈ $40–70 |
| **Total** | **≈ $125–260** |

## Session history

- **10/05:** Gate −1 (direction #4 on FinancialAuditBench).
- **10/06:** P0 closeout; D4 proposal package.
- **10/07:** Sol compiled reply; Claude's answer; owner made Claude plan owner; handoff package v2 + pipeline; owner chose the Luna backbone.
- **10/08:** merged core plan (repo); PREP-1 ran (Sol controller): PASS WITH ISSUES.
- **10/09:** ruling on PREP-1; Sol 6.1 review → Amendment A1 (plan v3); PREP-1b prompt and run.
- **10/10:** ruling on PREP-1b → A2; split signed; power illustration; three-tier budget inventory, brief for the professor, E0 smoke prompt.
- **10/11:** E0 smoke PASS WITH ISSUES ($0.17, ruling `12`); summary report `13` for the professor; red team RT1–RT5 → ruling `14` (A3), report v2 `15`, expert packet `16`; Sol review v2 (20 findings, all accepted) → A4 (`18`), report v3 `19`, expert packet v2 `20`.
- **10/12–10/18:** short plan `21` sent to the professor; team built the 40-slide deck.
- **10/19:** professor GO ("implement… results ASAP"); FAB release checked (E1b must replay); `22` (A5), `23` (PREREG-T0 draft), `24` (Sol prompt), `25` (Luna T0). Evening: partner package `22b` and corrected architecture diagram `22c`.
- **10/22:** everything D4 consolidated into this repo (`PATH_MAP.md`); QA: 163 plan files hash-checked, run folders counted before/after, 0 secrets, `MANIFEST.sha256` rebuilt. Sol T0 review (0 FATAL / 10 MAJOR / 4 MINOR) → ruling `26`, all accepted; Sol closure check `27` → six more findings accepted; **`23` r3 frozen**. Prompt `28` (Sol builder, DEV only) and partner roadmap `29`.
- **10/28:** Pai's P2 work reviewed → ruling `33`, receipt draft, prompt `25` r3; local merge undone; `main` pushed.
- **10/23:** B0 accepted (ruling `30`), roadmap `31`; both branches pushed. Afternoon: roadmap `31` r3 (pre-payment readiness), handbook `32`, live files translated to English.
