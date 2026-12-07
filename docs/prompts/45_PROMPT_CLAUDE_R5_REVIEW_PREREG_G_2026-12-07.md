# Prompt 45: gate R5 review of PREREG-G, fresh Claude session

> **For:** a fresh Claude Code session on Dat's machine, opened in `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`.
> **Written by:** Claude (plan owner), 7 Dec 2026, on Dat's instruction.
> **Run only when:** Dat and Pai have edited `docs/plan/40_PREREG_G_STUDY2_2B_2W_DRAFT_2026-12-07.md`, have resolved its **[OPEN]** items, and have written §1 and §16. If any of these is missing, stop and say so.
> **Why a fresh session:** the session that drafted PREREG-G must not review it. Order for R5: this review first, then Codex (prompt 46), then the freeze.
> **Reply to Dat in Vietnamese. Write repository files in English.**

## 0. Rules

1. **Never** read or print `.env` files or API keys. Make no model or API call.
2. **Never open:**
   - `d4-spike\private\`;
   - `_sealed\`, `ORDER_KEY.json`, `FRAME.json`, `PARITY_FLAGS.csv` rows;
   - `d4-spike\build\spike\c2_lock\*.csv`.
3. **Never run:**
   - a TEST seed (7,230,017–7,230,216);
   - a held-out seed;
   - any reviewer, preparer or pilot call.
4. **Never edit:**
   - the student sections (§1, §16) or the acceptance lines;
   - files listed in `CHECKER_FREEZE_R2.json`;
   - `src/d4/`.

   You may fix plain errors elsewhere in the draft, but list every change.
5. **Commits.** Commit locally only. **Do not push.** Never force-push.
6. **Gate line.** Write `GATE R5 PASSED` **only** when both of these hold:
   - Codex's cross-check (prompt 46) is recorded and resolved;
   - every [FILL AT FREEZE] value is filled.

   Your output is the **Claude review half** of R5. Normally you end with "R5 Claude review: READY FOR CODEX" or "NOT READY".
7. `D:\GRADUATION_THESIS\AGENTS.md` (Groq key rotation) does not apply.

## 1. Read, in this order

1. `docs/plan/40_PREREG_G_STUDY2_2B_2W_DRAFT_2026-12-07.md`: the whole file.
2. The sources named at the top of that file:
   - `evidence/REDTEAM_2026-11-01/plans/04_…` §5;
   - `05_…` §1–2;
   - `06_…`;
   - `08_…`, including §10 (changes on 7 Dec) and §9;
   - `D4_MASTER_PLAN_v4.2.html`: PC-1 to PC-3;
   - `d4-spike/build/spike/DECISIONS_IN_FORCE.md`: E-1 to E-3 and A2.
3. `evidence/CROSSCHECK_STEP3_CLOSE_2026-12-07/REPORT.md`, Part B. Check that each B item is fixed in plan 08, `PLAN_ROADMAP_OFFICIAL.md` and `THESIS_ROADMAP_2026-12-05.html`/`.pdf`.
4. The spike files PREREG-G cites:
   - `trial/SCORING_RULES.md`, `trial/TRIAL_CONFIG.json`, `trial/PREPARER_PROMPT.md`;
   - `CAPACITY_CR06.md`, `CHECKER_PART_D_REPORT_R2.md`, `C2_PLAN.md` §3 and §6;
   - `trial/study2_power_sim.py`.

## 2. Checks

1. **Traceability.** Every † parameter traces to a source, or is marked as new in PREREG-G. List any parameter with no source.
2. **Consistency.** PREREG-G must agree with plan 08 (revised 7 Dec) on:
   - the pool and the cap;
   - eligibility and targets;
   - the wording rule;
   - the anchors;
   - the 2b primary and the claim rule;
   - the 2W design;
   - preparer C (1,080 calls);
   - the cost table ($5–28; $40; $32);
   - the cut order.

   List every mismatch.
3. **Prospectivity.** Nothing in PREREG-G may depend on Study 2 outcome data. Confirm:
   - the exposure statement (§2) is complete and dated;
   - the PC-10 timing line is present;
   - D-42 is carried.
4. **The six-prepared-cells rule (§4.2).** This was a gap in all earlier files. Judge the students' resolution:
   - is it neutral with respect to error behaviour?
   - is it consistent with the PC-8 forecast (rates measured on stratum-balanced pilot cells)?
   - does staffing (no usable ARITHMETIC) work?
5. **Statistics.** Check that:
   - H and B are well defined when a binder lacks a family-matched correct target;
   - the bootstrap is clustered by binder and stratified by industry;
   - the MDE uses the N-specific t value;
   - the three-case wording rule covers every interval.
6. **Study 2b.** Check that:
   - the preservation policy (§9.2) is operational and matches "REPAIR only with strong evidence";
   - the checker-v2.1 scope is right (VALUE × ARITHMETIC unsupported, so submitted as COMPUTED);
   - arm N is present;
   - the claim rule matches PC-6.
7. **Firewall and feasibility.** Every [FILL AT FREEZE] item can be filled without a TEST seed or a reviewer call. List any item that cannot.
8. **Arithmetic.** Recompute:
   - the call counts at N = 117;
   - 2,280, 1,080, 936 and 468;
   - the $27.7 upper estimate.

## 3. Output

1. Append a block `## R5 Claude review, <date>` to `d4-spike/build/spike/GATES.md` containing:
   - the checks and their results;
   - the numbered fixes, with an owner for each;
   - the verdict line: "R5 Claude review: READY FOR CODEX" or "NOT READY".
2. Apply plain fixes (typos, wrong references, arithmetic) to the PREREG-G draft, outside the student sections, and list them in the block. Bump the draft label to r2.
3. In the spike worktree, regenerate the manifest (`python -m d4s2.rebuild_spike manifest`, then `manifest-check`), with the FAB Python, `PYTHONUTF8=1` and `PYTHONPATH=src`. Commit locally in both repositories. Do not push.
4. Reply to Dat in Vietnamese with:
   - the verdict;
   - the fixes made;
   - what remains, in order and with an owner;
   - one line saying nothing was pushed.
