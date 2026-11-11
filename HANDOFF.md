# HANDOFF: entry point for the next session (Claude / advisor)

**Updated:** 2026-10-28, Claude (plan owner). This file replaces `docs/handoffs/11_ADVISOR_HANDOFF_CLAUDE_2026-10-10.md` and is always the current version: each session edits it in place instead of creating a new numbered file.

## 0a. Current state, 2026-11-10 evening (read this first; it supersedes §0 where they differ)

**Position:** plan v4.2, Step 2 (T0 human grading), stage 2.4 done → stage 2.5 (round 2) waits for the packet audit (step E). Step 3 (generator spike, prompt `37`) is not launched yet.

**What happened on 10 Nov (governing ruling: `docs/rulings/T0_R34_GROK_UNEXECUTED_REPORTS_AND_CALIB_SCORING_2026-11-10.md` §1–§7, uncommitted):**
- **Grok invented results** in five sessions (fake resume, fake CALIB scores, fake tool calls). Nothing was written, and its numbers are void. **The executor switched to `gpt-6-luna` max in Codex** (`EXECUTOR_SWITCH_2`). Codex `config.toml` was set with memories off and the MCPs `claude_code_consult` and `antigravity_worker` disabled. The backup `config.toml.pre-T0-20261110` must be **restored after T0**.
- **State changes went through deterministic scripts**, run by the executor or the owner and checked on disk by Claude:
  - `T0_STATE/resume25_calib.py` (`check` done: receipt `RESUME_25`; `score` done: receipt `CALIB_WAVE1_SCORED`);
  - `T0_STATE/calib_diag.py` (read-only, counts only).
- **CALIB wave 1:** both graders scored 7/10 under the T0-R34 §2.5 rule ("UNSURE = not matched"). All misses fell on the same 3 items. The R-EVAL audit (`EVAL/calib/CALIB_AUDIT.md`; graders must not read it) found 2 items with evidence missing from the packet and 1 with an unsupported key. **Ruling §6: those 3 items are void; rescore on the 7 valid items; SV1 7/7 and SV2 7/7; both pass. CALIB-R is not used.** The original 7/10 record is kept, and the thesis reports both as a disclosed deviation.
- **§7:** the graders' post-scoring cross-check (notes kept by them, never shown to AI) is an attestation, not a score. The graders can now infer the CALIB key, which is harmless because CALIB is closed and excluded from G1C/G2.
- **The owner asked to rewrite the record as "CALIB had 7 items" and drop the defect.** Claude declined: that would contradict the frozen PREREG (10 items) and the hashed receipts. The allowed presentation is the 7/7 headline plus a one-line footnote on the 3 voided items.
- `deliverables/team/grading_tool/SUBMIT_LABELS.ps1`: knows the `CALIBR` packet, never re-raises the flag for a round that is already scored, and no longer mentions Grok. Tested.

**Checklist, in order:**
- [x] §6 rescore recorded (`HUMAN/OUT/CALIB_RESULT_R34S6.json`, receipt `CALIB_WAVE1_RESCORED_R34S6`, 10 Nov 21:30).
- [x] Step F stopped (Codex `calibr_packet.py`: whole-sheet design plus a missing COUNTIF; nothing released; kept as a record). Claude found the root cause and wrote builder v2, `EVAL/packet_v2.py` (T0-R34 §9).
  - The **v1 G packets are defective**: 9/30 G1C and 9/30 G2 items show non-empty evidence as blank.
  - v2 was dry-run on CALIBR, G1C and G2: the evaluator matches every stored formula value, and all acceptance checks pass.
- [x] **Step G done** (10 Nov, 22:57), and Claude re-verified it.
  - CALIB-R released: 9 items, 1 voided before release (DISAGREEMENT). Receipt `CALIBR_BUILT`.
  - G1C and G2 v2 released, with v1 kept in `HUMAN/OUT/_superseded_v1/`. Receipts `G1C_V2_RELEASED` and `G2_V2_RELEASED`.
  - All acceptance checks pass (22 per packet), and the protected files are unchanged.
- [x] Pai's zips built:
  - `_handoff/PAI_GRADING/ROUND1B_SEND_NOW/PAI_ROUND1B_CALIBRATION_RETAKE.zip`
  - `_handoff/PAI_GRADING/ROUND2_SEND_AFTER_ROUND1B/PAI_ROUND2_PACKETS_A_B_V2.zip`

  The v1 round-2 zip was moved to `_SUPERSEDED_V1_DO_NOT_SEND/`.
- [x] CALIB-R scored 11 Nov: SV1 9/9, SV2 8/9 (1 UNSURE), both pass; raw agreement 8/9. κ is degenerate (null/0.0) because the key is single-class, so report raw agreement. Receipt `CALIBR_SCORED`.
- [x] **11 Nov: T0-R35** (`docs/rulings/T0_R35_ROUND2_PROTOCOL_AND_RECONCILIATION_2026-11-11.md`, uncommitted). It fills the reconciliation gap.
  - Two-wave hand-in: wave 2a = independent labels → `T0_STATE/round2_reconcile.py lock` (receipt `ROUND2_INDEPENDENT_LOCKED`, worksheets in `HUMAN/RECONCILE/`); then the graders reconcile together; wave 2b = `finalize` (receipt `ROUND2_RECONCILED`, writes `HUMAN/IN/RECONCILED_G1C/G2.csv`, raises the flag).
  - Note codes for UNSURE and FAIL.
  - Reporting: κ, AC1, PABAK, `changed_by`, minutes.
  - Disclosures: G2 ids reveal the stratum; post-CALIB discussion.
  - The script was sandbox-tested on 9 cases.
  - `SUBMIT_LABELS.ps1` now holds round-2 files until the addendum sidecar matches, and never raises the round-2 flag itself.
- [x] Pai's final round-2 zip: `_handoff/PAI_GRADING/ROUND2_SEND_NOW/PAI_ROUND2_FINAL.zip` (sha256 `ee1bab96…b68a`). It contains the v2 packets with codebooks, GRADER, and `README_FIRST` = `deliverables/team/ROUND2_INSTRUCTIONS_2026-11-11.txt`. The older round-2 zips, never sent, were moved to `_SUPERSEDED_V1_DO_NOT_SEND/ROUND2_PRE_R35/`.
- [x] 11 Nov: addendum `docs/plan/38_STUDY1_ADDENDUM.md` drafted by a fresh Opus subagent under a file allowlist (it opened no forbidden file), then reviewed and edited by Claude.
  - Claude's own exposure is disclosed: Claude saw the G2 per-stratum counts via the item ids on 11 Nov.
  - The T0-R35 §8 wording was corrected: whether the judge saw the v2 values is open until parity check P1. FAB `workbook.py` keeps unrecalculated formula cells as `None` and judge-skips when no answer cell has a value.
  - Open item for later: human-confirmed breaks are not estimable from round 2 (G2 frame = error cohort). A break-confirmation packet would need its own prior registration.
- [x] **Addendum FROZEN 11 Nov 16:45** (owner approved): `docs/plan/38_STUDY1_ADDENDUM.md` + `38_STUDY1_ADDENDUM.sha256`, committed with T0-R34/R35, the grading tool and the round-2 instructions (no PDFs, no push). The tool hashes are in the addendum §6.
- [ ] **Pai's written confirmation of the addendum §1 row:** collect it before wave 2a and record the date and form here and in ruling 35. **Owner exposure statement (11 Nov): "none"**, meaning no judge verdict, replay result, review output or T0 aggregate seen beyond cost and progress. Step 3 (spike) is confirmed to run in parallel; Pai runs it. Planned contents: error-type table from the note codes; a count-only evidence-parity check between judge input and the human packet (the FAB harness recalculates with LibreOffice, so the v1 defect is not shown to be a judge defect); agreement robustness measures.
- [ ] Round 2: each grader labels G1C 30 + G2 30 × 3, blind and alone → `SUBMIT_LABELS.bat` → `lock` → reconcile → `finalize` → Claude gives the executor command (S9 schema check reads `RECONCILED_*`, then S10–S12, `T0_DONE`).
- [ ] After `T0_DONE`: write ruling `35` (G1/G2), the professor report, and restore the Codex config.
- [ ] Midterm report (due 12 Nov): T0 machine done; CALIB passed (7/7 on valid items, footnote on the 3 voided); round 2 pending. Round 2 is not rushed for the midterm.
- [ ] Commit only when the owner asks: T0-R34, the grading tool, deliverables (no PDFs without permission), REDTEAM.

## 0. State on 2026-11-08 (history; §2–§4 below are history from 10/28)

The next phase is critical. It may be run by Claude or by GPT-6.1 Sol, whichever performs better. Both must start here.

**Phase: Step 2 of plan v4.2, human grading of T0.**
- T0 machine and paid work is DONE (6 Nov 20:59, about $16.07 of $33, no paid call open). Checkpoint: `runs/FAB_D4_T0_2026-10-29/T0_STATE/CHECKPOINT.json` (S0–S7 done, S8 in progress, S9 = label wait, S10–S12 not started).
- The executor (Grok, `--no-memory`) is NOT running. Its label watcher logged its last check at 23:59 on 6 Nov. At each hand-in the owner must create `HUMAN/IN/LABELS_READY.flag`, open Grok and type `LABELS READY`.
- Grading: SV1 (owner) and SV2 (Pai) each grade **every** item, blind and independent. Items cannot be split (PREREG 23 §3.4, §6.2). Per grader: CALIB 10 → (≥ 8/10) → G1C 30 + G2 30 × 3 labels = 130 labels. No AI grading, ever.
- On 8 Nov the owner is sending Pai round 1. Round 2 is held until Pai passes CALIB.
- Round 2 input file names (`LABELS_G1C_SV*.csv`, `LABELS_G2_SV*.csv`) are **not confirmed** by the executor yet.

**Files made 7–8 Nov (NOT committed; the owner said: do not commit the PDFs yet):**
| File | What |
|---|---|
| `deliverables/team/THESIS_ROADMAP_2026-11-08.pdf` (+ `.html` source) | Plain-English summary of master plan v4.2: final picture, RQ1–RQ5, Steps 1–7, current position |
| `deliverables/team/GRADING_GUIDE_FOR_PAI_2026-11-08.pdf` (+ `.html`) | Standalone grading guide for Pai |
| `deliverables/team/T0_HUMAN_GRADING_GUIDE_2026-11-07.md` | Owner's full guide, Steps 1–9, with commands and a format checker |
| `deliverables/team/grading_tool/` | `GRADER.html`: offline click-to-grade page that exports the exact template CSV, tested on all 3 packets; hides file paths for blinding. `SUBMIT_LABELS.bat`/`.ps1`: owner hand-in (format check, copy from Downloads to HUMAN/IN, flag) |
| `_handoff/PAI_GRADING/ROUND1_SEND_NOW/PAI_ROUND1_CALIBRATION.zip` | Send now: guide, roadmap, CALIB (CODEBOOK, ITEMS.html, SV2 template) |
| `_handoff/PAI_GRADING/ROUND2_HOLD_SEND_ONLY_AFTER_PAI_PASSES/PAI_ROUND2_PACKETS_A_B.zip` | Send only after Pai's CALIB ≥ 8/10 |
| `evidence/REDTEAM_2026-11-01/` | Master plan v4.2 (frozen 1 Nov, PC-1..PC-3), red-team plans; untracked |

**Plan v4.2 (`evidence/REDTEAM_2026-11-01/D4_MASTER_PLAN_v4.2.pdf`):**
- Astra's 3 review points are already covered by PC-1 (judge-free scope), PC-2 (EIR claim limited to cell level) and PC-3 (Study 3 overfitting). No v4.3 is needed.
- Steps: 1 adoption record + supervisor (owner to confirm whether done); 2 T0 grading (NOW); 3 generator spike P-GEN-1 (report 22 Nov); 4 RQ4-VN; 5 Studies 2/2b (GO/STOP 15 Dec); 6 Study 3; 7 writing and defence.

**Update 2026-11-10 (Claude; nothing committed):**
- `evidence/REDTEAM_2026-11-01/plans/06_PROTOCOL_CLARIFICATIONS_PC4-PC7_2026-11-10.md`: PC-4 (spike in parallel, fixed outcomes and fallback, seed registry), PC-5 (Study 2 DEV headroom rule, selection on hidden-condition accuracy only), PC-6 (Study 2b joint fix/break, always-ACCEPT arm, U(π) at two anchors), PC-7 (Study 1 addendum exposure statement). It also records the decisions on an external agent's review. Thresholds in it are proposals until PREREG-G.
- `evidence/REDTEAM_2026-11-01/plans/07_STUDY3_DESIGN_NOTE_2026-11-10.md`: Study 3 refined. Tier A = BASE + GOLD-SFT (required); Tier B = NAIVE-KD + VERIFIED-KD (only if the supervisor requires teacher–student); tests T1–T4; shortcut controls; "close to frontier" criterion (proposal); no Vietnamese fine-tuning, VN-TRAIN not built. Not a registration yet.
- `docs/prompts/37_PROMPT_OPUS_SPIKE_P_GEN_1.md`: the spike prompt for a fresh Opus session in a new worktree `D:\GRADUATION_THESIS\d4-spike` (branch `spike/p-gen-1` from `199f7e6`; the owner creates it). Not launched as of this update. The preparer error rate needs a separate paid pilot (owner GO, about $1–3).
- `deliverables/team/THESIS_ROADMAP_2026-11-08.{html,pdf}` updated in place to match (new Part 5 on Study 3).
- **Open, owner to answer:** (1) the supervisor's exact wording on a trained model and teacher–student (OD-S3-1; it changes the cut order); (2) whether Step 1 is done and the defence month; (3) whether the owner has seen any T0 result (needed for the PC-7 exposure statement).

**Next tasks for whoever takes over:**
1. Before the round-2 labels are handed in: draft and freeze the Study 1 addendum (follow-up analysis plan), with a hash, a commit and the PC-7 exposure statement.
2. When the spike report arrives (`d4-spike/build/spike/SPIKE_P_GEN_1_REPORT.md`): rule on it against prompt 37 §5, then prepare the preparer pilot GO and the Study 3 registration.
3. After `T0_DONE`: verify, then write ruling `35` (G1/G2 gates) and the professor progress report.
4. Housekeeping, only when the owner asks: commit REDTEAM and the guides; refresh `STATE.md`; push local rulings R31–R33.

**Never:**
- open `HUMAN/OUT/CALIB/_key/`;
- let any AI grade;
- read or commit `.env` or keys;
- run paid calls without the owner's explicit GO.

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
