# HANDOFF: entry point for the next session (Claude / advisor)

**Updated:** 2026-12-07 late, Claude (plan-owner session). This file replaces `docs/handoffs/11_ADVISOR_HANDOFF_CLAUDE_2026-10-10.md` and is always the current version: each session edits it in place instead of creating a new numbered file.

## 0b. Current state, 2026-11-13 (read this first; it supersedes §0a where they differ)

### CHECKPOINT, 7 Dec late: Step 3 CLOSED (pushed); Part B fixed; PREREG-G draft r1 (newest)

- **Step 3 closed.** Both repositories were pushed on 7 Dec (normal push, fast-forward): spike `b325a23`, `main` `0f0ce37`. The closure is recorded in spike `cd0edba` (`GATES.md` "After R4", the checklist, and the report status).
- **R4 conditions, done by Claude on Dat's instruction:**
  - Condition 1: push.
  - Condition 5: report status line.
  - Condition 2: off-machine copies. The three zips are in a private Google Drive folder, `THESIS_STEP3_HANDOFF_BACKUP_2026-12-07`, owner-only. The Part D zip is split into two parts; the restore command is in `GATES.md`.
- **R4 conditions still open (Dat):**
  - send Pai the Part D zip;
  - download the backup once and check the sha256;
  - save the 22 Nov supervisor message (it is not in Gmail; probably in Zalo or Messenger);
  - re-read the key usage (A3). Claude may not read keys.
- **Codex prompt 43 Part B: fixed 7 Dec** in plan 08 (a new §1a, the corrections, and the change log in §10), `PLAN_ROADMAP_OFFICIAL.md`, and `THESIS_ROADMAP_2026-12-05.html`, with the PDF re-exported (5 pages).
  - The literature was rechecked against the arXiv full texts.
  - **2602.02416 was mis-cited.** It reports that self-correction "fixes more than it breaks" (10.8% vs 3.9%). The citation is corrected everywhere.
  - Changed numbers:
    - PC-16 is now 1,080 calls;
    - the upper cost estimate is now $28, with the $32 stop shown;
    - the PC-9 wording rule now covers all three cases.
- **PREREG-G draft r1:** `docs/plan/40_PREREG_G_STUDY2_2B_2W_DRAFT_2026-12-07.md`.
  - Student sections: §1 (Dat) and §16 (Pai).
  - **[OPEN] §4.2:** which six cells per binder are prepared. No earlier file defined this. The proposal is stratified by family.
  - **[FILL AT FREEZE] items:** these need the implementation built and tested on DEV or mock data first, with no reviewer call.
  - Then prompt 45 (a fresh Claude R5 review), then prompt 46 (Codex), then the freeze.
- **Step 3 prose:** a fact-sheet outline only, `deliverables/team/STEP3_REPORT_OUTLINE_FOR_DAT_PAI_2026-12-07.md`. The prose is the students' own (G-d).
- **Still open, other:**
  - plan-08 acceptance lines (Dat, Pai);
  - the defence date with the supervisor;
  - 38b Part C (Dat types `PART C` to Codex with T0-R40);
  - RQ4 freeze on 12 Dec;
  - `HOURS_LOG.md` (uncommitted, Dat's).

### CHECKPOINT, 7 Dec night: gate R4 PASSED; Step 3 closes on push

- **R4 passed, 7 Dec.**
  - Reviewed by a fresh Claude session (prompt 44), after the Codex cross-check (prompt 43).
  - Record: `d4-spike/build/spike/GATES.md`, "R4 reply, 7 Dec 2026". It is committed as `28ba912` ("R4 review: PASSED") on `spike/p-gen-1-r2`, on top of `12a3429`.
  - Checks:
    - `manifest-check`: 536 files;
    - `verify` on a scratch copy: PASS, with a byte-identical receipt (`af48dcb3…`);
    - `c2_lock` index: the three review files only;
    - history: no `c2_lock/*.csv`, `private/` or `.env` path;
    - `src/d4`: unchanged;
    - eleven rows of the final report's audit table confirmed against their files.
  - Codex Part A: every disposition is accepted. D-42 with both statements is enough for C2 and for G-a, because the C2 pass rule does not use agreement. Cite D-42 wherever C2 agreement is cited.
  - Codex ran before the review. Only text changed after its head, so no second Codex pass is needed. For R5, keep the order Claude review, then Codex.
- **After R4** (plan-owner session, 7 Dec): R4 condition 5 is done in `b325a23`, which updates the report status line and regenerates the manifest (536 files).
  - The push is ready:
    - both branches are fast-forward against origin;
    - the 83 paths to publish contain no `.env`, `private/`, `_sealed`, `c2_lock/*.csv` or key path.
  - Command, from this repository: `git push origin main spike/p-gen-1-r2`.
- **Nothing is pushed.** Step 3 is closed once Dat pushes both repositories.
  - Spike: `1e893dd`, `3bb02aa`, `12a3429`, `28ba912` and `b325a23`.
  - `main`: the earlier 7 Dec commits and this checkpoint.
- **Next steps** (`PLAN_ROADMAP_OFFICIAL.md` §2.4):
  - **A. Close Step 3 (before R5).**
    - A1 (Dat): push both repositories, with a normal push.
    - A2 (Dat): copy the three `_handoff` zips off this machine to private storage and check their sha256 there; send Pai the Part D zip.
    - A3 (Dat): re-read the key usage ($0) and close the "NOT VERIFIED" line in `trial/PILOT_RESULT.md`.
    - A4 (Dat or Pai): write the binder-timing protocol; take the measurements during TEST generation.
    - A5 (Dat): save the supervisor's 22 Nov message.
    - A6: done (R4).
    - A7 (Dat and Pai): write the Step 3 report prose, one part each. Also update the status line of `SPIKE_P_GEN_1_REPORT.md` and regenerate the manifest.
  - **B. Accept the 5 Dec revision.**
    - Fix Codex Part B (B1–B7) first.
    - B1: Dat and Pai each add one dated line to §6.
    - B2: Claude drafts the PC-10 line for PREREG-G.
    - B3: Dat agrees the defence date with the supervisor.
  - **C. PREREG-G.**
    1. Claude drafts it.
    2. Dat and Pai edit it, and each writes a part.
    3. Claude reviews it, then Codex cross-checks it.
    4. Freeze: SHA-256 in `GATES.md`, then the R5 pass line.

    No TEST seed is generated before R5.
  - **D. In parallel:**
    - 38b Part C: type `PART C` to Codex, together with T0-R40;
    - RQ4-VN question freeze on 12 Dec;
    - G-d hours and pages.
  - **E. Gate on 15 Dec.** G-a is met (C2 PASS, R4 passed). G-b, G-c and G-d are still to be checked.

### CHECKPOINT, 7 Dec evening: C2 PASS, 38b reconciled, Q11 done, R4 requested

- **Committed locally, not pushed (owner's instruction, 7 Dec):**
  - `d4-spike` `spike/p-gen-1-r2`: `1e893dd` (Step 3 close evidence) and `3bb02aa` (R4 request names the evidence commit; manifest 536 files);
  - `main`: this checkpoint, ruling T0-R40, prompt 43, the 5 Dec roadmap files and plan 08.
  - Not committed on purpose:
    - `d4-spike/build/spike/c2_lock/*.csv`: the reconciled answers equal the sealed C2 key, so they are git-ignored, zipped in `_handoff/` and hashed in `GATES.md`;
    - `Submit/`;
    - `deliverables/team/HOURS_LOG.md`, which the owner commits himself.
- **38b Part C ruling written:** `docs/rulings/T0_R40_38B_PART_C_DISCLOSURES_AND_LABEL_RECORDS_2026-12-07.md`. It adds two count-only disclosures (the 13 one-version terms; `COMMENT_NOT_SHOWN` parity with the P1 functions unchanged) and records the hand-in path and the display page. The graders' statements in its §6 are still blank. Next: the owner types `PART C` to Codex together with this ruling.
- **Codex cross-check prompt:** `docs/prompts/43_PROMPT_CODEX_CROSSCHECK_STEP3_CLOSE_AND_ROADMAP_2026-12-07.md`. Part A covers the Step 3 close; Part B covers the 5 Dec roadmap revision.
- **Step 3.5 steps:** `PLAN_ROADMAP_OFFICIAL.md` §2.4.

- **C2 (spike branch, `d4-spike`): DONE.**
  - Lock at 07:29Z (`c2_lock/C2_LOCK_RECEIPT.json` `8015bc90…`). Dat and Pai reconciled the 34 differing rows together in `c2_lock/C2_RECONCILE.html` (all ANSWERED).
  - `merge` → `reconcile` → `score`: **30/30 confirmed in all five strata, PASS** (rule ≥ 27/30); 0 wrong, 0 UNSURE, 0 UNRESOLVED. `build/spike/C2_REPORT.md` (D-42 note appended).
  - D-42 (hand-in order not followed): both statements written (`DEVIATIONS.md`, `CONFIRMATIONS_PAI.md`).
- **38b (this repo): reconciled.**
  - Lock: `HUMAN\RECONCILE_38B\LOCK.json`, agreement 44/48 (κ 0.631, AC1 0.906).
  - The 4 rows were decided in `HUMAN\RECONCILE_38B\RECONCILE_38B.html`. `b38_reconcile.py finalize`: 24/24 items complete, 44 agreed + 4 resolved, 0 unresolved (`RECONCILED_B38.csv` `106b210a…`, receipt `B38_RECONCILED`).
  - **Next: Part C (prompt 42 §4 / 42R).** First Claude writes the short Part C ruling of the 17 Nov checkpoint: count-only disclosures in REPORT_38B, namely the cue count of 13 and the COMMENT_NOT_SHOWN parity count computed after the lock with the P1 functions unchanged. T0-R39 does not cover it. Then the owner types `PART C` to Codex.
- **Q11 (spike): done.**
  - Two isolated replays matched 1,183 hashes; `verify` PASS.
  - Full suite 320 passed, 0 skipped. LibreOffice 7.4.7.2 is reached from `d4-build` through a git-ignored junction `d4-spike\build\tooling\lo747`. Spike suite rerun 7 Dec.
  - Pilot rechecked by Claude: rescoring is byte-identical; forecast and spend recompute exactly.
  - `SPIKE_P_GEN_1_REPORT.md` (run 2) written; `MANIFEST_SPIKE.sha256` generated last.
- **R4 requested** in `GATES.md` (7 Dec). Not passed. The review should be done by a fresh Claude session plus the Codex cross-check, after the owner commits.
- **Owner:** commit and push both checkouts when ready; send the Part D zip to Pai and keep an off-machine copy; save the supervisor's 22 Nov message.
- `Submit/` in this checkout holds the four original label files. Keep them; do not edit them.

### CHECKPOINT, 25 Nov: Part D DONE (R1 PASSED, held-out run 2 executed once); R2 PASSED; records written (newest; read first)

**The live tracker is `build/spike/STEP3_CHECKLIST.md` on `spike/p-gen-1-r2`.** Start there. Its "Start here" section is written for executors without memory. Spike branch head: `41740d9`.

**Working rules from 25 Nov (Dat):**
- Dat and Pai split work freely, and an AI session may write, review, run and commit any task (DEVIATIONS D-40). This overrides the earlier Pai/Dat/Claude split.
- Unchanged: C2 labels are produced independently by each labeler without AI; `GATE Rn PASSED` is written only for a full pass; once-only steps are never rerun.

**Done on 25 Nov (spike branch):**
- **Q1 / Part D run 2.**
  - Held-out script `case_heldout_r2.py`, committed in `00c3825`.
  - DEV rehearsal byte-identical (3 tables, 3,707 case IDs, 39 shard receipts).
  - GATE R1 PASSED (`fc6286d`), freeze (`9b83d06`).
  - Held-out run executed once on seeds 7,100,230–241: 10 binders, 1,780 cases (`45c5176`). The per-family headline matrix equals DEV in all 384 cells.
  - Report `CHECKER_PART_D_REPORT_R2.md`; zip `_handoff/PART_D_HELDOUT_R2_2026-11-25.zip` (`fcede254…`).
  - **Never rerun.**
- **Q5 $0 work** (`96490ae`).
  - Config: DeepSeek v4.1 flash on `deepseek` and GLM-5.3 flash on `z-ai`. Prices are unchanged from 16 Nov.
  - `PILOT_ESTIMATE.md`: expected $0.17, worst case $0.48, cap $3.00.
  - `CAPACITY_CR06.md`, with the capped view equal to the DEV funnel.
  - Old tests fixed; spike suite 180/180.
  - GATE R2 PASSED (`0c95fdc`). Dat's GO line was written on Dat's instruction.
  - Executor prompt for the paid run: `trial/Q5_PILOT_RUN_PROMPT.md`.
- **Q7 records** (`41740d9`): D-32 to D-36 and D-40, `CONFIRMATIONS_PAI.md`, `ACCESS_LOG.csv` brought to 25 Nov. `src/d4` is identical to `199f7e6`.
- **Q8/Q10 on `main`** (`40e2b74`): the cross-check scripts, JSON and manifest are committed. Inputs and worker folders stay untracked.
- **38b grader: hidden timer removed (owner decision, 25 Nov).**
  - `GRADER.html` no longer counts time at all. Before, it kept a per-item seconds counter in browser storage that was neither shown nor exported for B38.
  - Grader sha `42549eb5…` → `b048e86e…`. It is copied to `HUMAN\OUT\B38\`; the old/new GRADER and zip hashes are in the receipt `38B_GRADER_TIMER_REMOVED` (`T0_STATE\RECEIPTS.csv`).
  - The zips were rebuilt; only GRADER.html changed, and the other 4 files are byte-identical:
    - `SV1_38B.zip` `6cd1066a…` → `52790285…`;
    - `PAI_38B.zip` `62afb59c…` → `d6868bab…`.
  - The old zips (never sent) are in `_handoff\SUPERSEDED_HIDDEN_TIMER_2026-11-25\`.
  - The GRADER test was rerun: `EVAL\addendum\38B\GRADER_B38_TEST_R3.log`, all PASS.
  - The C2 grader never had a timer.

**Next:**
1. Dat sends Pai the two zips (Part D and C2 packet) and backs up the Part D zip.
2. Dat creates a dedicated $5 OpenRouter key and runs Codex with `Q5_PILOT_RUN_PROMPT.md`. Claude double-checks `PILOT_RESULT.md`, including the gate (b) forecast (≥ 40 usable targets).
3. C2 labelling: SV1 first, with the hand-in line; then SV2, lock and reconcile.
4. Q11: rebuild twice, full suite, `SPIKE_P_GEN_1_REPORT.md` for run 2, `MANIFEST_SPIKE.sha256`. Then R4 (target about 6 Dec), then PREREG-G.
5. Dat files the supervisor's 22 Nov "students decide" message (E-3).

### CHECKPOINT, 24 Nov: R3 PASSED; R2 Pai's part ACCEPTED; R1 still NOT PASSED

**Pai pushed 2 commits to `spike/p-gen-1-r2`:**
- `2cb2efd`: the R2 runner fixes.
- `5b8d7b4`: the R1 lock and provenance revision.

Pai confirmed that the R1 held-out script and DEV rehearsal are still Pai's to do, and that no held-out seed has been run. Pai asked for the corrected C2 packet after R3.

**Branch state.**
- The local Codex R3 commits `e690109`/`b7c367c` had never been pushed, and neither had the R3 pass reply drafted in `GATES.md`.
- Claude re-verified everything on 24 Nov and merged (not rebased, so the cited hashes stay valid) in `dfbde09`.
- The reply was pushed in `a7a9092`, confirmed with `ls-remote`.

**Results (full record in the branch's `GATES.md`):**
- **GATE R3 PASSED, 24 Nov.** The zip `_handoff/C2_PACKET_2026-11-22.zip` (`d00255f2…`) may be sent to Pai.
  - The binding hand-in procedure is in `GATES.md`.
  - SV1 hands in first, and Dat commits and pushes a hashes-only line `C2 SV1 hand-in: …`. Only after that does Pai send SV2.
  - Claude checks the lock receipt's SV1 sha against that public line.
- **R2, Pai's part ACCEPTED** (R2-1 to R2-3 fixed).
  - Checked at $0 in a snapshot:
    - the rebuilt `TRIAL_MANIFEST.json` is byte-identical;
    - the Part E suites give 27 passed, including the 200-call fake run plus the scorer;
    - no pilot ledger was created.
  - 1 known failure: the old run-1 capacity test, which is Dat's Q5.
  - The gate stays open for Dat's Q5. Notes Q5-a to Q5-c cover a mid-pilot non-retryable stop, INVALID after HTTP retries, and a mixed-error pair.
- **R1 NOT PASSED.**
  - R1-2 to R1-6 are accepted in the lock text. The new lock sha is `33a189f1…`, and all 8 listed file hashes verify.
  - R1-1 is still the blocker. One addition: the rehearsal must also emit the revised headline tables from DEV, with their hashes.
  - R1-7: Pai's 2 new commits still have no trailer.

**Next:**
- Dat sends Pai the zip and the reply.
- Dat labels SV1 alone, then follows the hand-in procedure.
- Dat does Q5: config, `PILOT_ESTIMATE.md`, capacity. No file exists yet, and `spike_out/part_e/` has not been built on Dat's machine.
- Pai does R1-1 and then re-requests R1.

### CHECKPOINT, 22 Nov: Pai's Q1–Q4 reviewed; R1 NOT PASSED; R2 Pai's part accepted with fixes

**Pai pushed Q3, Q4, Q2 and Q1 (DEV + lock) to `spike/p-gen-1-r2` @ `e97f192`.** These are 7 commits by ezraPai. AI use is declared in the files, but the commits carry no `Co-Authored-By` trailer.

**Claude reviewed on 22 Nov** from a `git archive` snapshot in the scratchpad and replied in the branch's `build/spike/GATES.md`, section "Claude's reply, 22 Nov 2026". That section is the full record; read it there.

**Verified at $0 on Dat's machine:**
- `case_dev_r2` reproduces all 6 report files and all 39 shard hashes byte for byte.
- The Q3 trial selection matches its manifest exactly (100 items, `public_packs_sha256`, 5 × 20).
- The A1 fallback blob, the frozen checkers and solver, and `src/d4` (= `199f7e6`) are all byte-identical to their references.
- The lock hashes are LF bytes.
- 61 offline tests pass.

**GATE R1 NOT PASSED.** The DEV work is sound; the reasons are in the reply:
- **R1-1 (BLOCKER):** the held-out run-2 script does not exist. It must be committed and rehearsed on the 20 DEV binders, with byte-identical tables, before R1.
- **R1-2:** `sibling_account` uses session A's `header_fields`/`account_label` extension, so it is not independent. Keep it as interface conformance and leave it out of the headline rows.
- **R1-3:** one "not supported" rule for v1.5 × COMPUTED, v2 × ARITHMETIC and v2.1 × VALUE-in-ARITHMETIC.
- **R1-4:** every DEV cell is 0% or 100%, so the per-case-type matrix is the primary table and aggregate rates depend on the decoy mix.
- **R1-5 to R1-7 (minor):** seed order, LF freeze bytes plus `.gitattributes`, and the AI trailer.

**R2, Pai's part:** Q3 accepted; Q4 accepted with 3 fixes. The gate stays open until Dat's Q5.
- **R2-1:** no way to run the 2-call smoke test.
- **R2-2:** non-retryable 4xx errors use up all 200 pairs.
- **R2-3:** two tests write to the pilot's ledger.
- **Careful:** the runner unlocks paid mode on any line of `GATES.md` that begins with `GATE R2 PASSED`. Write that line only for the full pass.

**Erratum E-2** (R1 scope now covers the held-out script) was decided by Dat and pushed in `0ad6129`, together with the `GATES.md` reply and `R1_R2_REVIEW_EXPLAINED_2026-11-22.md` (an evidence-first explainer for Pai's agent). On the spike branch, reviews are signed "Dat's reply" or "Dat's review" (owner's rule).

**Later on 22 Nov:**
- **C2 prompt:** `build/spike/C2_BUILD_PROMPT.md` was pushed in `544f22d`, before any C2 seed. Codex built the packet (local commits `ba34a3c`, `300e619`, `2bff56a`; not pushed):
  - 20/20 binders (seeds 7,100,040–049);
  - 150 items;
  - key sealed, sha `628d415c…`; zip `2fb9c2d5…`.
- **Gate R3 NOT PASSED:**
  - R3-1: hand-in order. Dat is a labeler, so SV1 is handed in before Pai sends SV2, and `lock` enforces this.
  - R3-2: the executor's model name appears in `C2_BUILD_REPORT.md`.
  - R3-3 and R3-4: recorded as `C2_PLAN` amendments A-1 (leak test) and A-2 (the tag follows the family), with deviation D-39.
- **E-3, CR-06 final:** the supervisor said "decide yourselves" and meets after Step 3. CR-06 is now final and the A1 fallback is retired, so no S6 stratum is added. PREREG-G replaces the tagged original-rule subset with an AGGREGATE-only robustness view, because CR-06 and the original rule share no COPY cell.
- **Pushed:** the R3 reply, E-3, A-1/A-2 and D-39, together with Codex's 3 build commits, in `spike/p-gen-1-r2` @ `138aef6`.
- **Long-run check (owner question, 22 Nov).** The design still matches the red-teamed v4.2: core, gated and upside tiers are unchanged. 38b and CR-06 make the thesis stronger. Three drifts to manage:
  1. **Study 3 scope.** v4.2 has training as optional (first cut; master's proposal if the defence is not in May). The 10 Nov design note raised it to "possibly required", which is still unconfirmed. Ask the supervisor in writing at the post-Step-3 meeting, together with the defence month. Default is v4.2.
  2. **Schedule.** Step 3 slips from 22 Nov to about 6 Dec (R4), which leaves about 4 days before PREREG-G (10 Dec). Claude drafts PREREG-G in parallel, without waiting for R4.
  3. **Hours rule.** This is the largest risk to Study 2/2b: ≥ 11 h/week each and ≥ 25 own pages by 13 Dec. `HOURS_LOG.md` now has pre-filled task rows for 17 and 22 Nov; the students fill in their own hours.
- **PREREG-G must state:**
  - CR-06 with 5 strata;
  - results per family × industry first;
  - a robustness view without ARITHMETIC;
  - an AGGREGATE-only rule-invariant view (E-3), replacing the tagged original-rule subset;
  - the EIR arm of Study 2b uses checker v2.1, if held-out run 2 supports it (v2 rejects every ARITHMETIC formula);
  - ARITHMETIC claims are COMPUTED (R1-3).

**Next:**
- Pai fixes R1-1 to R1-7 and R2-1 to R2-3 (R2 first), then re-requests R1.
- Codex fixes R3-1 and R3-2 and adds the report label, then re-requests R3. Send the zip to Pai only after R3 passes.
- Dat: Q5 (the pilot runs `TRIAL_MANIFEST.json`, CR-06), Q7, the hours log (fill in hours; add 18–21 Nov if worked), and a dated record of the supervisor's "decide yourselves" answer.
- Claude: start the PREREG-G draft; review R1, R2 and R3 re-requests within 24 h.
- Prompt 42 is still waiting for the Part C ruling.

### CHECKPOINT, 17 Nov evening: prompt 42, P1 done and 38b packet released

**Prompt 42 in Codex Desktop.** Gates `P1-CODE` and `38B-PACKET` are PASSED by Claude. The run is now at receipt `38B_RELEASED`. Parts C, D and E have not started.
- **First session:** it ran out of context after `P1-CODE`. The new session resumed with `docs/prompts/42R_RESUME_AFTER_P1_CODE.md`.
- **Ruling T0-R39** (`docs/rulings/T0_R39_…_2026-11-17.md`) answers Q42_2 and fixes:
  - the P1 fingerprint: rebuild with the builder defaults (`gpt-5.6-luna`, medium, no api_base), not the provider-prefixed id;
  - the 38b frame source: the KR records of record in `VERIFY_IN\RESUME27`, all criterion kinds included;
  - the scope of the forbidden-word scan: builder text only; evidence is shown verbatim;
  - the GRADER test, which must actually be run.
- **P1 R2 (count tables only, `EVAL\addendum\P1_COUNTS.md`):**
  - all 174 JUDGE_SENT components were verified (0 D_UNVERIFIED);
  - parity held on 168/174;
  - the 6 PARITY_FALSE are all COMMENT_NOT_SHOWN, all in G2 post-review versions (V1: 2 J1 + 2 J2; V2: 1 J1 + 1 J2). G1C and W0 had full parity;
  - secondary counts: SINGLE_CELL_FORMAT_MISSING 1 in each G2 view; SKIPPED_WITHOUT_RECORDED_CAUSE 1 (G2 V1 J2; it may be the MISSING S8 position);
  - run 1 (all D_UNVERIFIED) is kept in `P1_RUN1_D_UNVERIFIED\`.
- **38b frame and packet:**
  - reconciliation MATCH: B1-NEW 234/2/2 and FRESH 234/10/10;
  - flags and controls: 2 + 2 and 10 + 10, giving 24 items with shortfall 0;
  - one-version evidence term count = **13**, to be disclosed in REPORT_38B;
  - GRADER test script `EVAL\addendum\38B\GRADER_B38_TEST.js` (sha `54b14db3…`). Claude re-ran it, and a negative control (template with `minutes`) correctly gave FAIL.
- **Zips:**
  - SV1: `_handoff\SV1_38B.zip` (`6cd1066a…`);
  - SV2: `_handoff\PAI_GRADING\38B\PAI_38B.zip` (`62afb59c…`).
  - **Owner, 17 Nov: the zips stay local and are NOT sent yet, because Pai is busy.** The owner decides when to send them; the label target is 10 Dec.
- **Grading tool:** Codex changed `GRADER.html` (hides the timer when the template has no `minutes` column) and `SUBMIT_LABELS.ps1` (round 38b). Both were reviewed and committed 17 Nov.
- **Before the owner types `PART C`:** Claude writes a short Part C ruling. It adds count-only disclosures to REPORT_38B:
  - the cue count of 13;
  - a COMMENT_NOT_SHOWN parity count for the 38b items, computed after the lock, using the P1 functions unchanged.
- **Next:**
  - `PART E` can run any time;
  - `PART D` (a fresh session) runs after Part C, so that it verifies both 38b and RQ1a.
- **Firewall:** Claude never opens `_sealed\`, `PARITY_FLAGS.csv` rows or verdict fields. The owner (SV1) does not open them before the lock either.

### CHECKPOINT, 17 Nov (Pai's P-0)

**Pai's P-0 (`bea7bdb`) and erratum E-1, pushed to `spike/p-gen-1-r2` @ `d145fc4`.**
- Pai restored the run-1 code: 11/11 files blob-identical to tag `spike-p-gen-1-run1`. Old machine: `spike_out/checker/heldout/`, `private/`, `spike_out/part_e/` and the held-out binders all still exist (yes/no only).
- The P-0 replay `rebuild_spike replay --label pai_restore` was a **spec error** (written in `0387391`, before the script was on the branch): the run-1 CLI takes only run1/run2, needs run-1 files kept on the tag, and rebuilds the void audit set. Pai stopped and recorded it.
- **Decided (Dat, 17 Nov), DECISIONS_IN_FORCE §9 E-1:** P-0 parity = FAB env + 20 DEV binders vs manifest + 357/357 CR-06 pack hashes (Pai PASS). Solver parity on CR-06 DEV added as the first item of Q3 (one-liner prints MATCH on Dat's machine). No run-1 replay on r2; W6 (Dat) reworks it after Q3/Q4. Pai's deviation renumbered D-28 → D-37 (run-1 D-28..D-31 are on the tag; D-32..D-36 reserved for Q7).
- `bf4dee9`: `rebuild_spike.py` no longer builds the old HUMAN_AUDIT_150 (C2_PLAN §8), with `tests/spike/test_rebuild_no_old_audit.py`.
- Known: `test_part_e.py` fails 4/6 on r2 (reads run-1 outputs and asserts the original selection). Pai rewrites it in Q3/Q4.
- **Open for Pai:** ENV json update (restore PASS, replay superseded, exact commands), AI-use line, then tick P-0 → solver parity → Q3.
- **Next for Dat/Claude:** the C2 packet-builder prompt (C2_PLAN §8), now unblocked by the restore commit.

### CHECKPOINT, 16 Nov

**Pai reported the spike done.** `origin/spike/p-gen-1` HEAD `1576a8c` (9 new commits since `42d81ee`: 7 authored "Codex", 2 by ezraPai: Part E and W6). Claude reviewed on 16 Nov from a `git archive` snapshot (no worktree touched, nothing merged). Report to the owner in chat; **not merged, no fix applied yet.**

**Codex cross-check, same day:** `evidence/SPIKE_CROSSCHECK_2026-11-16/` (untracked) plus `_handoff/SPIKE_CROSSCHECK_2026-11-16.zip` (sha `12f63ca2…`). Verdict on Claude's review: PASS WITH ISSUES. The corrections below are adopted. Remote HEAD re-fetched by Claude on 16 Nov: still `1576a8c`. Do not commit `inputs/` (1.7 MB copy of 184 spike files, including `src/d4s2`) to `main`. That would be a back-door partial merge. `REVIEW_VI.md` is Vietnamese, against the English-only repo rule.

**Owner, 16 Nov:** Pai did not read the 13 Nov update while working, and that is fine. Treat the gaps as "not done", with no fault, worded neutrally.

**T0-R38 and prompt 42 written on 16 Nov (uncommitted):**
- `docs/rulings/T0_R38_POST_T0_CLOSEOUT_AND_ADDENDUM_RUN_2026-11-16.md`:
  - closes the open T0 items (RQ1a headline, residual, S8, terra, errata, Codex config stays hardened until prompt 42 ends);
  - **Amendment 1 to `38` §3.4:** the executor writes the P1 script, and the plan owner reviews the code at gate `P1-CODE`;
  - sets how 38b runs in Codex.
- `docs/prompts/42_PROMPT_CODEX_P1_PARITY_AND_38B.md`: the owner runs it in a fresh Codex session.
  - Part A is P1, then STOP at gate `P1-CODE`. Part B is the 38b frame and packet, then STOP at gate `38B-PACKET`. Part C is scoring, Part D a fresh R-VERIFY session, Part E covers S8 and T0-R20 metadata.
  - Both addendum sidecars were verified on 16 Nov.
- **At each gate, Claude reviews and replies with the exact `<GATE> PASSED` line.**

**DECIDED by the owner, 16 Nov: the GRADER `minutes` column is dropped for every later human session (38b and the C2 audit).**
- The timer is not fixed. Remove `minutes` from the label templates, from GRADER.html exports and from the `SUBMIT_LABELS` format check.
- Grading time is self-reported in the weekly hours log only.
- 38b §3 allows this ("timer fixed, or `minutes` dropped"), so no amendment is needed. Cite this decision in T0-R38.
- The executor prompt for P1/38b and the C2 packet (DECISIONS_IN_FORCE Q6) must apply it and test the tool before release.

**Q0 done locally (16 Nov):**
- In worktree `D:\GRADUATION_THESIS\d4-spike`, branch `spike/p-gen-1-r2` from `42d81ee`, commit `0387391` (author "Claude Opus 5.5 (AI, for Dat)").
- The commit adds `build/spike/DECISIONS_IN_FORCE.md` (the Vietnamese spec), `GATES.md`, the README_PAI pointer, and keeps the run-1 brief as `README_PAI_RUN1.md`.
- Tag `spike-p-gen-1-run1` → `1576a8c` is local only.
- **Pushed on 16 Nov at the owner's request:** branch `spike/p-gen-1-r2` @ `0387391` and tag `spike-p-gen-1-run1`, both checked with `ls-remote`.
- **Split (owner, 16 Nov):** Pai Q1–Q4 (P-0 → Q3 → Q4 → Q2 → Q1); Dat Q5–Q11; C2 labels by both, packet built on Dat's machine and sent like T0; Claude does Q0 and gates R1–R4.

**Single spec for Step 3 close-out:** `deliverables/team/STEP3_CLOSEOUT_TASKS_2026-11-16.md`. It covers tasks, checklists, gates R1–R4, the decisions in force and the Pai/Dat split, and replaces README_PAI from Part D on. The owner copies it to `spike/p-gen-1-r2` as `handoff_spike/README_PAI.md` and `build/spike/DECISIONS_IN_FORCE.md`. Claude reviews only at gates R1–R4.

**Owner choices, 16 Nov (to be frozen as plan 40 after the owner confirms the final table):**
- Q1b: a new pre-registered held-out run 2, with the case builder fixed.
- Q2b: checker v2.1 with ARITHMETIC now.
- Q3a and Q4a.
- Q5: DeepSeek V4.1 Flash 1017 plus GLM-5.3 Flash as preparers (OpenRouter pages read on 16 Nov):
  - DeepSeek direct $0.30 / $1.20 per 1M;
  - Z.ai direct $0.15 / $0.50;
  - reasoning status not shown on the pages.
- Pai's machine broke mid-work. The owner redoes D/E/W6 on the owner's machine (d4-spike already has the FAB venv and DEV data). Claude advises: start a new branch from `42d81ee`; never delete Pai's commits (B1); keep run-1 aggregates as superseded.

**Root cause (found in git on 16 Nov):**
1. *Spec loss across two condensations.*
   - Claude's prompt 37 (10 Nov) was replaced by the brief `handoff_spike/README_PAI.md` (`f4dc246`, 10 Nov). Pai then added a working prompt 37 (`d356a21`, 12 Nov) that defers to that brief.
   - The brief has 0 mentions of SOLVED_MATCH-only cases, counterexamples, the 20 hand-written cases, the sibling rule, pilot stratification or the token estimate.
2. *Decision propagation.*
   - The 13 Nov update exists only on `main`, as a side document; it was never on the spike branch.
   - The spike branch's binding text (DEVIATIONS "Owner conditions" 1) still says ORIGINAL = primary and CR-06 = secondary. Part E followed the rules of its own branch.
3. *No review gate before an irreversible step.* One Codex run went from DEV build (14:07:54) to freeze (14:08:39) to held-out report (14:18:31), about 10 minutes, with no review in between.
4. *Same author for checker and cases.* Codex wrote v1.5/v2, the case builder and the v1 adapter in one pass, which led to the `wrong_column` information mismatch. Prompt 37 made only the solver independent, not the case builder. That is Claude's spec gap.

**Verified OK:**
- Part D freeze (`ca72f50` → receipt `e12cc83`). The record is *consistent with* one held-out run after the freeze (12 attempts, 2 stock failures disclosed, seeds 7,100,200–211). Git cannot prove what happened locally, and nothing suggests otherwise.
- Independent recompute of the DEV assay on the owner's machine (d4-spike data, Pai's frozen code): exact match (1,656 cases; v1 828/1302 FS; v1.5 117/354 FR; v2 0/0).
- `src/d4` identical to `199f7e6`; no key, `.env` or private answer tracked; `MANIFEST_SPIKE.sha256` 460/460 verify (260 only as CRLF bytes).
- Part E runner: key only from env, `--live --paid-go`, cap, refuses reruns; no paid call made.

**Not done from the 13 Nov update** (ask the owner whether Pai received it before Part D):
- Part E trial and the main forecast use PRIMARY, not CR-06 (A2). CR-06 yield (15.2 and 12.0 per binder) appears only as a sensitivity. The trial has no staffing COPY or ARITHMETIC strata, and there is no `PILOT_ESTIMATE.md`.
- `MAPPABLE_POOL_DEV.md` already covers the cap-lifted pool at the mappable/exact level. Still missing: the uncapped SOLVED_MATCH yield after the solver.
- C2 re-draw not done; W6 rebuild regenerates the old exposed audit; no D-entry for the history exposure.
- No `PART_D_LOCK.md`, no `original`/`cr06` tags, no VALUE/COMPUTED split; v1.5 COMPUTED counted as false reject (49/158) instead of "not supported". Held-out already used, so the lock cannot be retro-fitted: re-tabulate frozen decisions only.
- Pai's facts are already confirmed (39 §1.4). Only the dated written records are missing; do not ask Pai again.
- ACCESS_LOG stops on 12 Nov. That is not a firewall breach: prompt 37 logs only reads outside the worktree. Add a D/E/W6 provenance line or a no-external-read attestation.
- AI use: the metadata shows 7 commits authored "Codex" and 2 by Pai with no trailer. Writing style proves nothing. Ask Pai for a disclosure; do not infer one.
- Retabulation fixes the reporting only. The missing lock, the SOLVED_MATCH filter and the sibling-label rule stay recorded as deviations, and Part D stays PARTIAL.

**Part D validity issues:**
- `wrong_column` decoy: 237/237 DEV cases are identical to `real_support` in every field v1 sees (only the gold-derived `expected_field` differs), so v1's 63% false support includes cases it cannot detect; without them about 55%.
- 13 AMBIGUOUS packs in the DEV suite; held-out packs never ran through the solver.
- ARITHMETIC outside v2; no counterexamples, no 20-case hand-written slot, no sibling-label rule.

**Runner/scorer before any paid GO** (corrected after Codex):
- The runner has no resume, and its cap applies per invocation.
- The reservation lives only in RAM, and a response is written only after `_live_call` returns. A paid call that fails can therefore leave no durable record.
- `content: ""` is fine (scored INVALID). `content: null` raises TypeError, and a missing field raises KeyError.
- The scorer follows the prompt contract (string value, no Markdown): keep it strict. Before the run, pre-register where INVALID and ABSTAIN go in the yield and error-rate denominators.
- The mock exercised only ABSTAIN. Mock-test ANSWER, error and retry paths before GO.

**Merge:** do not merge into `main`. It would bring 7 `build/sol-dev` commits (`src/d4`) into `main` before `V2C_INPUT_PACKAGE`, and prompt 37 conflicts (add/add). Tag the branch after the fixes instead.

### CHECKPOINT, 13 Nov evening

**DECIDED by the owner on 13 Nov:**
- A2: CR-06 for Studies 2/2b/3. The supervisor is told later; if they reject it, A1 applies automatically.
- B1: keep the Git history. Credit wording: Pai did A/B; Dat and Pai did the rest with AI assistance.
- C2: re-draw the 150-item audit.
- Addendum 38b option (a): census of the judge-flagged breaks plus blinded controls; KR stays judge-based.
- Preparer pilot: prepared only. The cost estimate against the Study 2 budget goes to the owner before any call.

**Correction (owner, 13 Nov, later): the whole spike branch is Pai's work.** Parts D, E and W6, the C2 re-draw and the pilot package are Pai's. They are not run by Codex or by me. Today's decisions and the roadmap update go to Pai as `deliverables/team/PAI_DECISIONS_AND_ROADMAP_UPDATE_2026-11-13.md` (the owner sends it). When Pai sends the branch or asks to merge, the owner tells me, and I review it before any merge. The short-lived "prompt 42 for Codex" was renamed back to that file and never sent.

**Git:**
- `main` = `ab6f415` on GitHub.
- The later local edits are uncommitted: HANDOFF, plan 39, and the Pai update (renamed from prompt 42). Claude Code's auto-mode classifier denied my commit+push; the owner commits or allows it.
- The repo-local `user.email` is now the GitHub noreply address.
- Left out of Git: 5 PDFs, plus the root `main.tex` and `tdtu_logo.png` (old IT-project cover template). Ask the owner.

**Next actions:**
1. Owner sends Pai the update. Pai works on the spike until 22 Nov. Owner tells me when Pai pushes or asks to merge, and I review on disk.
2. I write **T0-R38** (T0 items listed below).
3. **38b FROZEN 13 Nov** (`docs/plan/38b_STUDY1_BREAK_CONFIRMATION.md`, sidecar sha `746d0c93…`). Next: a prompt for P1 parity and the 38b packet; T0-side running work may go to Codex or the executor. The owner and Pai label later.
3b. **Roadmap update 13 Nov:** `deliverables/team/THESIS_ROADMAP_2026-11-13.html`. A PDF exists locally and is not in Git. The owner shares it with Pai together with `PAI_DECISIONS_AND_ROADMAP_UPDATE_2026-11-13.md`. The owner's rule: keep everything saved, and wait until Pai finishes Step 3 (the spike) and the owner says so. Only work that affects Pai is done before that. Everything else is discussed at the next team meeting.
4. When Pai's `PILOT_ESTIMATE.md` arrives: check it and send the owner a GO/NO-GO on the cost.
5. Before about 19 Nov: the professor progress report with the T0 results, plus the supervisor question list (`39` §2.2 item 5). Present CR-06 there.
6. Students: weekly hours log; ≥ 25 pages of their own draft by 13 Dec.

**Decisions and the path to the 15 Dec gate:** `docs/plan/39_DECISIONS_AND_NEXT_STEPS_2026-11-13.md` (PROPOSED: A2 / B1 / C2 / D recorded; owner to confirm in chat).
- It adopts the GPT cross-review corrections:
  - CR-06 rationale wording;
  - COMPUTED cases also come from AGGREGATE;
  - the COPY+AGG view is a robustness check, not a reproduction of the original sample;
  - "human-confirmed breaks" is dropped from the Study 1 claims.
- Highest gate risk: the hours rule. No hours log was found in the repo, and 25 student-written pages are needed by 13 Dec.

**Midterm report: submitted by the owner.**
- The owner's copy is `D:\GRADUATION_THESIS\Midterm\midterm_2026-11-12` (PDF `523K0078_722I0004_MidtermReport_GraduationThesis.pdf`). It shows T0 as In progress (442/525 at 20:34) and P-GEN-1 Part C as provisional NARROW. Nothing more to do on it.
- `deliverables/report/midterm_2026-11/` is the base for the final thesis.

### T0 is DONE and verified on disk

T0 finished at resume 28 (12 Nov, 15:50 UTC). I checked it on disk on 13 Nov.

**What I verified:**
- The zip `runs/FAB_D4_T0_2026-10-29/_handoff/FAB_D4_T0_2026-10-29.zip` has sha256 `74f206c6…` and 430 entries.
- `T0_REPORT.md` has sha256 `60ca45be…`, the same in the zip and on disk.
- I recomputed the ledger from its 12,162 rows:
  - S = 27.305626420, exactly equal to report §3.1. The 15 `SETTLED_CEILING` rows sum to 10.6701975. Real settled cost is 16.63542892. Key usage is 16.67445055, which leaves a residual of 0.03902163.
  - 0 open reservations; `stopped = false`.
  - The agent attempts sum to the E2_AGENT total. B0R cost: 0.59956209 + 0.0253005 = 0.62486259.
- G1(c): I recomputed the one-sided 80% Clopper–Pearson lower bound for 29/30 and got ≈ 0.9035.
- All marginal totals add up: by binder, by criterion class and by split for the 10 models. The replay tiers sum to 230 (75 + 93 + 16 + 46).
- The package has no `minutes` column, and `SEALED_FINAL` contributes only `AGGREGATES.json`.
- The memory dir matches its baseline (22 files, same sizes and mtimes).
- Git shows no change under `src/`.

**Results.** All numbers are DEV/PILOT; FINAL appears only through the three permitted aggregates.

*Gates:*
- **G1: PASS.**
  - (a) 14/45 and 14/44, inside the range 9–17 (the paper reports 13/45).
  - (b) 87.41 against 87.34.
  - (c) 29/30, LB80 0.9035.
- **G2: census route, GO.**
  - R-M: H_CR 12/26 = 0.4615, LB80 0.2727.
  - R-MR: G_R 13/26 = 0.5000, LB80 0.4074.
  - Judge-sensitivity flag OFF; FSRM 13 on 8 tasks.

*RQ1a, symmetric k = 3.* CR is the fix rate on the 33 error-cohort criteria; KR is the break rate on the 234 correct-cohort criteria.

| Condition | CR | KR |
|---|---|---|
| B1-NEW (review) | 12/33 = 0.364 | 2/234 = 0.009 |
| FRESH (redo) | 24/33 = 0.727 | 10/234 = 0.043 |
| B0-REJUDGE (judge-noise floor) | 1/33 = 0.030 | 0/234 = 0 |

*Other results:*
- **RQ1b:** FRESH repeats the same error on 9/33 criteria (0.273).
- **10-model RQ1a (gated, k = 1):**
  - Only gemini-3.8-flash and kimi-k3 pass the 50% `REPLAY_OK_FULL` cut.
  - On G (10 tasks, 17 error criteria): CR 0.118–0.176, KR 0.000.
  - luna B1-NEW on G: 0.294 / 0.019.
- **Cost:** key usage $16.67 of $33.

**What this means for the thesis** (my reading; interpretation is INFERENCE):
- **Gates.** The evaluator is valid (G1) and there is real headroom for repair (G2 GO), so the Study 1 conditions for Study 2 are met.
- **Fix and break trade off.** This is the headline pair; report both together.
  - Reviewing the draft (B1-NEW) repairs about a third of the errors and breaks almost nothing.
  - Redoing from scratch (FRESH) repairs about three quarters but breaks about 5× as often (4.3% vs 0.9%).
- **Judge noise is low** (CR 3%, KR 0%), so the B1-NEW and FRESH rates are not judge artefacts. Still disclose that part of any KR can be judge noise (T0-R36 §2.4).
- **FRESH keeps 27% of the errors** (the same criterion fails again): some errors persist even with a fresh preparer. This is diagnostic only.
- **The cross-model RQ1a is thin.** Replay fidelity left 2 of 10 models, and with only 17 error criteria the CIs are wide. Treat it as descriptive.

**Open T0 decisions, with my recommendations.** These go into ruling T0-R38 when the owner says go.
1. **RQ1a headline** (issue T0-RQ1A-LABEL, MAJOR).
   - PREREG 23 §4.1 L221 drops the range only if tasks < 8 AND error criteria < 40. G has 10 tasks, so the main table and the range are registered.
   - Headline: the G table, "2 of 10 models qualified", CR 0.118–0.176, KR 0.000, gated k = 1, descriptive, no ranking (the CIs overlap).
   - R-EVAL's "per-model tables only" is not a registered rule; do not use it.
   - Before the thesis uses this, have a fresh R-VERIFY recompute table 4.3 and the range line offline ($0). They were not in the S11 list.
2. **Cost residual of $0.039:** accept it as UNVERIFIED and disclose it.
3. **CHECKPOINT S8:** set it to done. It is stale.
4. **gpt-5.6-terra was not graded.**
   - It has no DEV `REPLAY_OK_FULL` workbook, so there is no DEV mean for the T0-R33 §1 cost projection. The executor skipped terra only and continued with the next model.
   - Ratify this: T0-R33 did not cover the "no mean" case. There is no effect, because terra is LOW_FIDELITY.
5. **Report errata.** Record these in the ruling; do not rewrite the report.
   - §4 deviation count: the real count is 2 MAJOR (T0-S1-002 uv cache, accepted by T0-R1; the late B0R run), 1 BLOCKER (resolved), 1 FINDING and about 36 MINOR lines. The report says 1 MAJOR and 21 MINOR.
   - The `T0_REPORT_WRITTEN` receipt hash `266735c5…` is from before the last edit. The final hash is `60ca45be…` (zip and CHECKPOINT).
   - The B0R block in CHECKPOINT has stale fields.
   - The same-family disclosure should also cover R-EVAL and R-VERIFY (both Sonnet 5.5, same family as JUDGE-2).
6. **Remaining after-T0 work:**
   - write the ruling-35 record;
   - run the addendum 38 analyses, P1 parity first (report §5: none was run);
   - restore Codex `config.toml` from `config.toml.pre-T0-20261110`;
   - write the professor progress report;
   - fix the GRADER timer before any further human session;
   - explain T0-R20-UNREADABLE.

### Step 3: P-GEN-1 spike

Branch `spike/p-gen-1`, HEAD `42d81ee`. Fetched on 13 Nov: Pai has made no commit since.

**Done so far:**
- Parts A and B: Pai (`e083f11`, `3023c53`).
- Part C: done in an AI session.
  - **Provisional label: NARROW**, under the original selection.
  - Counting cells: COPY 60 (manufacturing only), AGGREGATE 117, ARITHMETIC 0.
  - Why ARITHMETIC has 0: the 60 manufacturing cells are prior-year invoices with no displayed operand record, and the 60 staffing cells are degenerate.
  - 237/237 packs are SOLVED_MATCH.
- CR-06 secondary analysis: **PASS**.
  - DEV: 344/357 SOLVED_MATCH, 13 AMBIGUOUS; families 107/117/48.
  - CONFIRM: 317/338, 21 AMBIGUOUS; families 99/98/50.

**Findings:**
- Open-binder shortcut (the target's value is printed on another document):

  | Industry, family | Shortcut rate |
  |---|---|
  | manufacturing COPY | 100% |
  | manufacturing ARITHMETIC | 100% |
  | staffing AGGREGATE | 100% |
  | staffing COPY | 72.2% (sibling rows only) |
  | manufacturing AGGREGATE | 3.2% |

- The stock generator failed 2 of 54 runs (3.7%).
- Cross-machine regeneration: 20/20 hashes match.
- 91 tests pass; `src/d4` is unchanged.

**Still with Pai (due 22 Nov):**
- Part D: checker assay.
- Part E: yield, timing and the pilot package.
- W6: reproduction and the final report.
- The 150-item human audit (by the students) is pending.

**Correction to the Phase C hand-back (D-27).**
- The three solver-answer files were added in `c69090e` and deleted in `e8f5f1a`. They are gold-equivalent for SOLVED_MATCH cells: PRIMARY 237, SECONDARY_CR06 357 and SECONDARY_CONFIRM 338 lines.
- Both commits are ancestors of HEAD, so the answers stay readable in the branch history (`git show c69090e:build/spike/solver_answers/…`). "About one minute" was true only of the working tree.
- The repo is private, so this is not a public leak. The cost is that the sealed key of the 150-item human audit is recoverable by anyone with repo access.
- Study 2, Study 3 and the held-out ranges are not affected: they were never generated.

**Open spike decisions** (owner decides; my recommendations follow each):

**A. Should later studies use CR-06?**
- Options:
  - A1. Keep NARROW. Studies 2/2b run on COPY + AGGREGATE only, and the Study 3 held-out-template test is dropped (prompt 37 §5).
  - A2. Adopt CR-06 prospectively for Studies 2/2b/3, registered before their data exist.
    - The spike label stays NARROW in the record.
    - Disclose that the rule was written after the first funnel.
    - Add a pre-registered sensitivity analysis on COPY + AGGREGATE only.
  - A3. Ask the supervisor first. The question is already in midterm ch8.
- **Recommendation: A2, after the supervisor answers.**
- Decide before Pai freezes the Part D checkers. The held-out suite runs only once, and non-degenerate COMPUTED cases come only from manufacturing ARITHMETIC, which exists only under CR-06.
- Interim advice for Pai: tag every Part D case with the selection rule that produced it (original or CR-06) and report both.
- Under every option, Study 2 must use evidence packs because of the shortcut. CR-06 does not fix the shortcut.

**B. Commit authorship.** Commits from `9bf73c2` on show the owner's git name. The AI is named in `Co-Authored-By`, `README_PAI`, `SOLVER_PROVENANCE` and midterm AppD.
- Options:
  - B1. Keep the history and the disclosure.
  - B2. Rewrite the history and force-push.
- **Recommendation: B1.** From now on, AI-made commits use a distinct author name, and Pai commits under Pai's own identity.
- Why not B2:
  - It changes hashes cited in the submitted midterm and in receipts (`2817d50`, `f4a6b7c`, `00542c1`, `42d81ee`).
  - GitHub can still serve old commits by SHA.

**C. What to do about D-27.**
- Options:
  - C1. Accept it, with an attestation that no auditor opens the history.
  - C2. Re-draw the 150-item audit from fresh DEV-range seeds whose answers were never committed ($0).
  - C3. Rewrite the history (same costs as B2).
- **Recommendation: C2.** C1 is the fallback, with disclosure.

**D. Facts to collect from Pai:**
- Python and package versions on Pai's machine;
- whether Parts A and B used an AI coding tool;
- SV2's personal confirmation of the exposure row.

## 0a. Current state, 2026-11-10 evening (history; superseded by §0b where they differ)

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
- [x] **Pai's written confirmation of the addendum §1 row:** received before wave 2a, as reported by the owner in chat on 12 Nov (channel not recorded). Record it in ruling 35. The owner also stated that SV2's CSVs were never opened and no item was discussed before the lock. SV2's G1C file reached `HUMAN\IN` at 23:27 on 11 Nov, before SV1 finished G2 at 00:38 on 12 Nov.
- [x] **Wave 2a LOCKED 12 Nov 10:46** (receipt `ROUND2_INDEPENDENT_LOCKED`).
  - G1C: 28/30 agree, κ 0.865.
  - G2: 86/90 agree, κ 0.910.
  - 0 UNSURE from either grader.
  - 6 disagreement rows to reconcile (2 G1C, 4 G2).
  - **Timer deviation** (logged in `T0_STATE/DEVIATIONS.md`, 12 Nov): GRADER counts only while its tab is visible, so the `minutes` column does not measure grading time. Addendum T1 is "not computable as written". The minutes stay unchanged in the locked files and are never reported. Self-reported totals replace them: SV1 about 4 h, SV2 about 5 h (G1C + G2), with the graders responsible for the figures. Put this in ruling 35. Fix the GRADER timer before any later human session.
- [x] **Reconciled and finalized 12 Nov 11:26** (receipt `ROUND2_RECONCILED`).
  - 6 disagreements, all resolved; 0 UNRESOLVED; `changed_by` SV1 4, SV2 2.
  - The graders dictated the decisions to the owner, the plan owner typed them, and the owner confirmed SV2's agreement.
  - `RECONCILED_G1C.csv` sha `2bf9afcb…`, `RECONCILED_G2.csv` sha `359c5e9d…`. The flag is raised.
- [x] 12 Nov: resume 26 passed S9 (50 checks, committed), then stopped at S11 because B0-REJUDGE records were missing. Ruling **T0-R36**: B0-REJUDGE was recorded NOT_RUN at S6 on 5 Nov and missed then. No gate uses it. S10–S12 proceed with `NOT_RUN (T0-R36)`, plus a MAJOR deviation line. A late run is optional and needs the owner's GO for paid calls. Free generation-metadata lookups are allowed.
- [ ] 12 Nov evening: the owner paused both jobs to go home.
  - **Executor (Claude Code):** PAUSED_SAFE via PAUSE.flag. B0R is at 271/525 positions (270 scored; 1 UNSCORED, pos 210 L00011212, settled at the $0.0253 ceiling). B0R has cost $0.26; key usage is $16.31; 0 open rows. S10–S12 still to do.
    - **On resume:** the owner types RESUME in the same executor session. If that session is gone, use a new session with prompt 40 (resume 28).
    - **Pending item:** pos 210 had only one attempt. PREREG 23 §2 allows 2 HTTP attempts per position, so it keeps its registered retry. Tell the executor to dispatch attempt 2 at the end of the pass.
  - **Midterm report writer** (Sonnet subagent, prompt 41): stopped on purpose part-way. Already written: macros, main, bib, front matter, figures 01–10, data. Still missing: chapters ch1–ch7, appendices A–E, README_COMPILE, static check, zip.
    - **On resume:** start a new writer with prompt 41 plus "continue; keep existing files, verify them, write the missing ones". Then I review.
- [ ] 12 Nov night: **midterm report DONE.** The writer resumed after the rate limit. My review fixed the B0R spend at 16:00 ($0.18 → $0.11), removed the executor model name from AppE, and made `\inprocess` breakable.
  - Zip: `deliverables/report/MIDTERM_REPORT_2026-11-12.zip`, sha `59d1f810…8d720d51`. Static check: 0 errors. NOT committed.
  - **Next for the report:** the owner is running P-GEN-1 Parts C–E in another session (helping Pai). When those finish, update ch6, the abstract, the figures, AppB, AppC and README with the Part C–E results (no private answer values). T0 stays IN PROCESS unless T0_DONE is verified. Re-run the static check and rebuild the zip.
  - **Done later the same night (owner: "write it now"):** I edited the .tex directly with Part C from `spike/p-gen-1` @ `42d81ee` (`PHASE_C_REPORT.md`).
    - Content: provisional NARROW (237/237 solved; COPY 60, AGG 117, ARITH 0); CR-06 secondary → PASS; shortcut finding; 3.7% stock failures; D-27; cross-machine 20/20.
    - New figures fig11 and fig12. Edits in ch1/5/6/7/8, abstract, fig01/02/09 and AppA–E. CR-06 is added as a supervisor question.
    - `main.tex` now falls back if vntex is missing. README rewritten for **TeXPage**; the owner zips the folder themselves.
    - Static check: 0 errors. Body is about 30 pages (estimate). The old zip `MIDTERM_REPORT_2026-11-12.zip` is outdated; the owner zips the folder.
    - Parts D/E/W6 (Pai) and T0 stay IN PROCESS.
- [ ] 12 Nov 14:0x: T0-R36 §3 Amendment 1 (owner GO), so B0R (the late B0-REJUDGE) runs inside resume 26 before S10. It started 13:41 local: 23 W0 all cache hits, 525 vote positions, separate namespace (`EVAL/RESUME26_R36/B0R/judge_cache`), no Docker. Reservation total $12.43 for first attempts and $24.87 with every retry. This is worst-case admission; my $1–3 was a spend estimate. The key had $16.93 left before B0R. The owner had to reset the machine, so a safe PAUSE was requested from Codex. **Paused safely at 14:07: 132/525 DONE, B0R $0.105, key usage $16.18, 0 HELD.** The owner then chose to switch executor: **T0-R37** (Claude Code, Sonnet 5.5 xhigh, subagents `sonnet-gate-xhigh`, auto memory off via `D:\GRADUATION_THESIS\_t0_exec\claude_settings_t0.json` + env), with **prompt 40** pasted into a fresh CLI session. After T0_DONE, check that the executor did not touch the memory dir (file list and timestamps only). The older restart text that follows is superseded by T0-R37 and prompt 40. **On restart (old):** open a new Codex session, re-anchor as resume 27 (prompt 25 §7.6), and continue prompt 39 from §1b B0R. Votes that are already done must hit the B0R cache, never be resent. Check that the ledger has no orphan HELD row first. Then do S10–S12.
- [ ] **Executor resume 26 (continue from S10):** `docs/prompts/39_PROMPT_CODEX_T0_RESUME26_S9_S12.md` (S9 wave-2 check → S10 → S11 → S12, $0, no Docker). The Codex config is still hardened (memories off, MCPs off). Then verify `T0_DONE`, write ruling 35, run addendum P1, and restore the Codex config. **Owner exposure statement (11 Nov): "none"**, meaning no judge verdict, replay result, review output or T0 aggregate seen beyond cost and progress. Step 3 (spike) is confirmed to run in parallel; Pai runs it. Planned contents: error-type table from the note codes; a count-only evidence-parity check between judge input and the human packet (the FAB harness recalculates with LibreOffice, so the v1 defect is not shown to be a judge defect); agreement robustness measures.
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
