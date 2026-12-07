# Prompt 43: Codex cross-check of the Step 3 close and the 5 Dec roadmap revision

> **For:** a fresh Codex session on Dat's machine. The owner pastes this whole file.
> **Written by:** Claude (plan owner), 2026-12-07, on Dat's instruction.
> **Role:** independent cross-checker. You verify claims against files and re-run checks. You do not fix, relabel, decide or pass gates.
> **Output:** one report, `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\evidence\CROSSCHECK_STEP3_CLOSE_2026-12-07\REPORT.md`, plus the logs it cites in the same folder. English only. Write nothing else anywhere.

## 0. Rules (stop and ask the owner if a step would break one)

1. **Do not commit, push, tag, reset or stash** in either repository. Do not edit any existing file. Write only inside the output folder above, and use a temporary folder for scratch outputs.
2. **Secrets.** Never open or print `.env` files or API keys. Make no model or API call. Network use is limited to reading public arXiv abstract pages (§3.4).
3. **Sealed data.**
   - Never open `d4-spike\private\c2\`, `d4-spike\private\HUMAN_AUDIT_150_KEY.csv`, any `_sealed\` folder, `ORDER_KEY.json`, `FRAME.json`, `PARITY_FLAGS.csv` rows or any verdict field.
   - The C2 key may be read **only** by `python -m d4s2.c2_audit score`, writing to your temporary folder (§2.3). Read only the aggregate report it writes.
   - `d4-spike\private\PART_E_TRIAL_GOLD.jsonl` may be read only by `python -m d4s2.part_e_scorer` (§2.4).
4. **No once-only step.** Do not run any held-out seed, `--heldout`, `lock`, `handin`, `finalize`, or the pilot runner.
5. **Answer-bearing C2 tables.** The files `d4-spike\build\spike\c2_lock\*.csv` are local and git-ignored, because the reconciled answers equal the sealed key. You may pass them to scripts and compute hashes. Do not quote any answer, gold value or item-level label in the report.
6. **Never write** `GATE R4 PASSED` or `GATE R5 PASSED` anywhere. Your verdict is input to the gate reviewer.
7. **Labels on every claim:**
   - **V** = verified by you, with the command or file named;
   - **R** = reported in a file you did not re-derive;
   - **NOT VERIFIED** = with the reason.

## 1. Environment

- Spike worktree: `D:\GRADUATION_THESIS\d4-spike`, branch `spike/p-gen-1-r2`. Expected head `3bb02aa` (evidence commit `1e893dd`). Record the actual head; if it differs, say so and continue on the actual head.
- Spike Python: `D:\GRADUATION_THESIS\d4-spike\_upstream\fab\.venv\Scripts\python.exe`, with `PYTHONUTF8=1` and `PYTHONPATH=src`, run from the worktree root.
- Full-suite Python (optional, §2.6): `D:\GRADUATION_THESIS\_venvs\d4spike_w6\Scripts\python.exe`.
- Main repository: `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification`, branch `main`.
- `D:\GRADUATION_THESIS\AGENTS.md` (Groq key rotation) does **not** apply to this task. You make no model calls.

## 2. Part A: Step 3 close (gate R4 evidence)

Start from `build\spike\STEP3_CHECKLIST.md`, `build\spike\SPIKE_P_GEN_1_REPORT.md` and the newest blocks of `build\spike\GATES.md`: "C2 hand-in and lock", "C2 reconciliation and scoring", "Local-only records and zips", and "R4 request".

### 2.1 Repository state

1. `git status --short` is empty, and `git log --oneline -3` shows the two Step 3 commits.
2. Run `python -m d4s2.rebuild_spike manifest-check`. Expected: verified, 536 files.
3. Confirm that no answer-bearing file is tracked:
   - `git ls-files build/spike/c2_lock` lists exactly `C2_LOCK_RECEIPT.json`, `C2_RECONCILE.html` and `c2_reconcile_helper.py`;
   - `git log --all --name-only` shows no `c2_lock/*.csv`, `private/` or `.env` path in any commit.
4. Confirm that `src/d4` is unchanged: `git diff 199f7e6 HEAD -- src/d4` is empty.
5. Confirm that no frozen file changed: `git diff fc6286d HEAD --name-only` contains no path listed in `build\spike\CHECKER_FREEZE_R2.json`.

### 2.2 W6 reproducibility

1. Run `python -m d4s2.rebuild_spike verify` and compare its output with `build\spike\W6_STATIC_VERIFY.json`.
2. Read `build\spike\W6_REPRO_COMPARISON.json`: status, artifact count and whether the two run manifests are equal.
   - Re-running the two replays takes about 30–60 minutes. Do it only if time allows (`replay --label run1`, `replay --label run2`, `compare`, all writing under the ignored `spike_out\w6_replay\`). Otherwise mark it **R**.
3. Read the code diff of `src\d4s2\rebuild_spike.py` from `d96316b` to `HEAD`. Report any change that could make a check pass falsely, for example a weakened comparison, a skipped file class or a widened exclusion. Two manifest exclusions are intended and must be named:
   - git-ignored `build/spike/c2_lock/*.csv`;
   - the worktree `.git` pointer file.

### 2.3 C2

1. **Lock.** Check that `c2_lock\C2_LOCK_RECEIPT.json` matches the label hashes and times in `GATES.md` and in `D:\GRADUATION_THESIS\Thesis-financial-workpaper-verification\Submit\LABELS_C2_SV1.csv` / `LABELS_C2_SV2.csv`. Hash the files; do not print them.
2. **Merge and reconcile.** In a temporary copy of `build\spike\c2_lock\`:
   - run `c2_reconcile_helper.py merge` on `C2_RECONCILE_34_FILLED.csv`;
   - run `c2_audit reconcile` against the committed `C2_LOCK_RECEIPT.json`;
   - confirm that the reconciled sha256 is `f631d52f…`;
   - edit one locked column in a copy of the FILLED file, run `merge` again, and confirm that it refuses.
3. **Score.** Run `c2_audit score` with `--report` in your temporary folder. Confirm that the generated report is byte-identical to the generated part of `build\spike\C2_REPORT.md`, that is, everything before the heading "Note added after generation (D-42)". Its sha256 at generation was `a592d12d…`. Report the per-stratum result as counts only.
4. **D-42.** Check that both dated statements exist: Dat's in `DEVIATIONS.md` D-42, and Pai's in `CONFIRMATIONS_PAI.md`. Check that `C2_REPORT.md` carries the D-42 note.
5. **Display page.** Read `c2_lock\C2_RECONCILE.html`. Confirm that:
   - it pre-fills no decision (the only automatic text comes from buttons the user clicks);
   - it reads no key or private file;
   - it sends nothing over the network.

### 2.4 Pilot (Q5)

1. Rescore the pilot into your temporary folder:
   `python -m d4s2.part_e_scorer --responses spike_out/part_e/pilot_q5b/responses.jsonl --out-prefix <tmp>/PILOT_SCORE`
   Compare the output with `build\spike\trial\PILOT_SCORE.json`.
2. Recompute the forecast table in `trial\PILOT_RESULT.md`. Use the CR-06 non-degenerate `SOLVED_MATCH` counts per industry and family from `part_d_dev_r2\pack_funnel.csv` ÷ 10 × 30, with Wilson 95% intervals. Expected: preparer A 36.00, preparer B 139.05, mean 87.525.
3. Sum `usage.cost` over the run's result rows in `spike_out\part_e\ledger.jsonl`, run `845bb1bc…`. Expected: $0.09422022, with ledger sha256 `66621e53…`.
4. Hash `_handoff\PILOT_Q5B_RAW_2026-12-07.zip` and `_handoff\C2_LOCK_LOCAL_2026-12-07.zip`, and compare with `GATES.md`. List the members of each zip, names only.

### 2.5 Final report and checklist

For every row of the audit table in `SPIKE_P_GEN_1_REPORT.md`:
- the linked evidence file exists;
- each number in the row appears in that file;
- the PASS or PARTIAL mark is justified.

List each mismatch with the row, the claimed value and the found value. Then do the same for every `[x]` item in `STEP3_CHECKLIST.md` sections 1–4.

### 2.6 Tests (optional, about 20 minutes)

- `pytest tests/spike -q` in the spike environment. Expected: 180 passed.
- `pytest tests -q` in the full-suite environment. Expected: 320 passed, 0 skipped. LibreOffice is reached through the git-ignored junction `build\tooling\lo747`.

If you skip them, mark the logged results `PYTEST_SPIKE_2026-12-07.txt` and `PYTEST_FULL_2026-12-07.txt` as **R**.

## 3. Part B: the 5 Dec roadmap revision

Files:
- `Thesis-financial-workpaper-verification\THESIS_ROADMAP_2026-12-05.pdf` (English, for Pai) and its source `THESIS_ROADMAP_2026-12-05.html`;
- `PLAN_ROADMAP_OFFICIAL.md` (Vietnamese);
- `evidence\REDTEAM_2026-11-01\plans\08_PLAN_v4.2_REVISION_POST_STEP3_PC8-PC17_2026-12-05.md` (the technical source, PC-8 to PC-17).

### 3.1 Numbers against their sources

Check every number in the roadmap PDF and in `08` §0–§8 against the file it rests on, chiefly:
- `d4-spike\build\spike\trial\PILOT_BINDER_FORECAST.txt` and `pilot_binder_forecast.py` (binder-level counts, for example manufacturing 9/10 and staffing 4/10);
- `STUDY2_POWER_SIM.txt` and `study2_power_sim.py`, seed 20261205 (the about-117 eligible binders from 180 candidates, and the MDE figures).

Re-run both scripts if they need no network and no key; they read the frozen scorer only. Compare the outputs byte for byte with the committed `.txt` files.

### 3.2 Consistency

- The PDF, the HTML, the Vietnamese file and `08` must agree on the PC list, the costs ($5–25, cap $40), the cut order, the 15 Dec gate conditions G-a to G-d, and the "cannot fix" list.
- Report any statement that one file makes and another contradicts.

### 3.3 Logic

For each of PC-8 to PC-17, check that:
- it is prospective: governed data does not exist yet;
- or, where it was shaped by pilot information, `08` §5 says so.

Flag any change that would alter T0, Study 1, 38b, the C2 rules, Part D or anything frozen, against the "Not changed" lines.

**PC-10** (C2 decides which strata enter Study 2) was written on 5 Dec, before the C2 lock on 7 Dec, but committed only on 7 Dec, after it. Say whether this matters, given that all five strata passed 30/30.

### 3.4 Literature

Confirm from the public arXiv abstract pages that 2604.01029, 2602.04288 and 2602.02416 exist, and that the titles, authors and one-line findings in `08` §9 match the abstracts. Do not use any other source.

### 3.5 Stale status

The roadmap is dated 5 Dec. List each status line that 7 Dec events have overtaken, for example:
- C2 "being labelled" (now PASS);
- Q11 "not done" (now done);
- the pilot "not committed" (now committed).

Do not edit the roadmap.

## 4. Report format (`REPORT.md`)

1. **Verdict for Part A:** PASS, PASS WITH ISSUES or FAIL, with one line per issue and its severity (BLOCKER, MAJOR, MINOR).
2. **Verdict for Part B:** the same scale.
3. **Environment:** heads, interpreters and the commands you ran, with exit codes.
4. **Tables:**
   - one row per check in §2 and §3: check, expected, found, label (V, R or NOT VERIFIED), evidence path;
   - one row per mismatch.
5. **Firewall statement:** the files you opened under `private\`, `_sealed\` or `c2_lock\` (expected: none opened by you; scripts only), and confirmation that no answer is quoted in the report.
6. **Logs:** save each command log in the output folder and give its SHA-256 in the report.

Reply to the owner with the two verdicts and the path of the report. Stop there.
