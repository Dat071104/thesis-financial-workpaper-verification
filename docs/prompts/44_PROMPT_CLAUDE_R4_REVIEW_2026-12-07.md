# Prompt 44: gate R4 review (close of Step 3), fresh Claude session

> **For:** a fresh Claude Code session on Dat's machine, opened in `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`.
> **Written by:** Claude (plan owner), 2026-12-07, on Dat's instruction.
> **Why a fresh session:** the session that prepared the Step 3 close evidence must not review it. You are the R4 reviewer (`DECISIONS_IN_FORCE.md` §6–7). Codex has already cross-checked it (prompt 43).
> **Reply to Dat in Vietnamese. Write repository files in English.**

## 0. Rules

1. **Never** read or print `.env` files or API keys. Make no model or API call.
2. **Never open:**
   - `d4-spike\private\` (including `private\c2\` and `HUMAN_AUDIT_150_KEY.csv`);
   - any `_sealed\` folder, `ORDER_KEY.json`, `FRAME.json`, `PARITY_FLAGS.csv` rows or verdict fields;
   - the answer-bearing `d4-spike\build\spike\c2_lock\*.csv`. You may hash them.
3. **Do not run** a held-out seed, `--heldout`, `handin`, `lock`, `finalize`, `score`, the pilot runner or a replay. Codex has already re-run the C2 and pilot checks.
4. Do not edit:
   - files listed in `CHECKER_FREEZE_R2.json`;
   - `src/d4/`;
   - generated reports.
5. **Commits.** Commit locally only if the review is complete. **Do not push**: that is the owner's call. Never force-push.
6. **Gate line.** Write `GATE R4 PASSED` only for a full pass, because scripts unlock on it. Otherwise write `GATE R4 NOT PASSED` with the reasons.
7. `D:\GRADUATION_THESIS\AGENTS.md` (Groq key rotation) does not apply.

## 1. State to start from

- Spike worktree `D:\GRADUATION_THESIS\d4-spike`, branch `spike/p-gen-1-r2`. Expected head: `12a3429`. Earlier close commits: `1e893dd`, `3bb02aa`.
- Main repository, branch `main`. Expected head: `db19d9f` or later; the commits that add this prompt follow it.
- Python for spike commands: `D:\GRADUATION_THESIS\d4-spike\_upstream\fab\.venv\Scripts\python.exe`, with `PYTHONUTF8=1` and `PYTHONPATH=src`, run from the worktree root.
- Nothing is pushed yet.

## 2. Read, in this order

1. `d4-spike\build\spike\DECISIONS_IN_FORCE.md`: §6 (Step 3 close list) and §7 (gate table). The R4 criterion is "every checklist item has evidence".
2. `d4-spike\build\spike\STEP3_CHECKLIST.md`: the whole file.
3. `d4-spike\build\spike\GATES.md`, the blocks of 7 Dec:
   - "C2 hand-in and lock";
   - "C2 reconciliation and scoring";
   - "Local-only records and zips";
   - "R4 request";
   - "Codex cross-check of the Step 3 close", which includes Claude's disposition of each finding.
4. `d4-spike\build\spike\SPIKE_P_GEN_1_REPORT.md`: the run-2 final report.
5. `evidence\CROSSCHECK_STEP3_CLOSE_2026-12-07\REPORT.md` in the main repository: Codex's Part A.
   - Part B concerns the roadmap documents. It is **not** R4 evidence; mention it only if it changes your R4 decision.
6. `d4-spike\build\spike\DEVIATIONS.md` D-32 to D-42, and `CONFIRMATIONS_PAI.md`.

## 3. Checks (light; do not redo Codex's work)

1. `git status` in the spike worktree is clean, and the head is as expected. Run `python -m d4s2.rebuild_spike manifest-check` and `python -m d4s2.rebuild_spike verify --repo-root <a scratch copy>`. `verify` writes a receipt, so do not let it write into the worktree.
2. `git ls-files build/spike/c2_lock` lists exactly three files: `C2_LOCK_RECEIPT.json`, `C2_RECONCILE.html` and `c2_reconcile_helper.py`. No `c2_lock/*.csv`, `private/` or `.env` path appears in `git log --all --name-only`.
3. Pick at least five rows of the final report's audit table and confirm their numbers in the linked files yourself.
4. Judge the disposition of Codex's Part A findings in `GATES.md`. Is each fix real, and is each "no change" justified? Pay attention to:
   - **A1 (D-42).** Is a recorded deviation with both statements enough for G-a, given that the C2 pass rule does not use agreement?
   - **A5.** Is the manifest and `verify` scope acceptable?
5. Decide, item by item, which open checklist items **block** R4 and which may follow it. Give a reason for each. The open items are:
   - push of both repositories;
   - off-machine copies of the three `_handoff` zips, and the Part D zip to Pai;
   - the supervisor's 22 Nov message (E-3 step 6);
   - Dat's key-usage re-read (A6);
   - the Step 3 report prose by Dat and Pai;
   - 38b Part C. This is Study 1, not Step 3. Ruling T0-R40 releases it.

   `DECISIONS_IN_FORCE.md` §6 lists "→ push → Step 3 closed" after R4, so push is not a precondition of R4.
6. Codex was meant to cross-check after the Claude review; here it ran first. State whether this order matters.

## 4. Output

1. Append a block `## R4 reply, <date>` to `d4-spike\build\spike\GATES.md` containing:
   - the checks you ran and their results;
   - your verdict on each Codex Part A finding;
   - the list of blocking and non-blocking open items;
   - then exactly one of:
     - `GATE R4 PASSED, <date>`, followed by any conditions that apply after the pass (such as push and off-machine copies), each with an owner;
     - `GATE R4 NOT PASSED`, followed by the numbered fixes needed and who does each.
2. Update the gate table at the top of `GATES.md`, the R4 line in `STEP3_CHECKLIST.md`, and the Overview row 5 if it applies.
3. Regenerate the manifest with `python -m d4s2.rebuild_spike manifest`, check it with `manifest-check`, then commit locally in the spike worktree. Commit message: "R4 review: <PASSED | NOT PASSED>", with a `Co-Authored-By` trailer. Do not push.
4. Add a dated checkpoint at the top of §0b in `HANDOFF.md` in the main repository: the R4 result, then the next steps from `PLAN_ROADMAP_OFFICIAL.md` §2.4. Commit locally. Do not push.
5. Reply to Dat in Vietnamese:
   - the verdict;
   - what you checked;
   - what remains, in order and with an owner;
   - one line saying nothing was pushed.
