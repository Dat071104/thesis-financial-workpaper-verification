# For Pai: the generator test (P-GEN-1 spike)

This is work you can do while we wait for grading labels. You decide how to do it (by hand, or with your own AI coding tool). This file says what the task is, what must come out of it, and how we will judge the result.

## 1. What this is and why now

Studies 2, 2b and 3 need tasks whose correct answer is known **exactly**, with no AI judge. The plan is to get them from the public FinancialAuditBench (FAB) generator. It first samples a hidden "world" (the company's true numbers), then writes the files an auditor would receive. The true numbers are our answer key.

The problem: after every successful run the generator **deletes** the world (`synthetic_binders/fsm.py`, line 73, `_remove_successful_run_working_files`). So today we cannot get the answer key.

This test answers one question: **can we produce binders with exact answers, where the evidence shown to a model is enough to work out that answer?**

Everything in Studies 2, 2b and 3 waits for this answer, which is why it should not wait for grading. It costs $0 and uses no AI model API. Report date in the plan: 22 Nov.

A clear "no" is a good result. Never relax a check to make it pass.

## 2. Setup

- Tools: `git`, [`uv`](https://docs.astral.sh/uv/). FAB needs Python 3.12 or 3.13 (not 3.14); `uv` can install it.
- This branch (`spike/p-gen-1`) already holds our method code in `src/d4/`.
  ```
  git clone --branch spike/p-gen-1 --single-branch https://github.com/Dat071104/thesis-financial-workpaper-verification.git d4-spike
  cd d4-spike
  git clone https://github.com/modus-audit/financial-audit-bench _upstream/fab
  git -C _upstream/fab checkout fc8a5cc76f71c399a93b91ac7d0290ee188a356c
  ```
- No dataset to download. All data is generated from seeds. Use only the generator source code of FAB, not its task data.
- Keep this folder separate from your grading folder.

Where things go:

| Folder | Content | Commit? |
|---|---|---|
| `src/d4s2/` | all new code | yes |
| `tests/spike/` | tests | yes |
| `build/spike/` | report, tables, notes | yes |
| `_upstream/`, `spike_out/` | FAB copy, generated binders | no (add to `.gitignore`) |
| `private/` | kept worlds and the answer store | no (add to `.gitignore`) |

## 3. Rules

- **Do not edit any existing file in `src/d4/`.** Checker v1 there is frozen for Study 1. New code goes in `src/d4s2/`.
- **Do not edit the FAB source**, except, if truly needed, a small switch around line 73 in your private copy. Write down the diff.
- **No AI model is called by the code. No API key.** Do not use an AI as a stand-in "preparer" or "reviewer" to estimate error rates.
- **Nothing from grading enters this folder**: no packet, no label file, no Study 1 result.
- **Seeds** (the generator retries with `seed + 100000 × attempt`, so ranges must stay apart):

| Range | Use |
|---|---|
| 7,100,000–7,100,199 | development: use freely |
| 7,100,200–7,100,299 | held-out checker test: use **once**, in Part D |
| 7,230,017–7,230,216 | Study 2 test: **never generate now** |
| 7,360,034–7,369,999 and 7,480,051–7,480,250 | Study 3: **never generate now** |

- Use both industries: `manufacturing` and `staffing_services`.
- When something is unclear, take the stricter choice and note it in `build/spike/DEVIATIONS.md`.
- Commit on `spike/p-gen-1` only. Do not merge into `main` or `build/sol-dev`.

## 4. The work, in five parts

### Part A. Keep the world
- [ ] Write a wrapper (`src/d4s2/gen_keep.py`) that runs the same six generator stages but does not delete `sampled_world/`, `validation/` and the planning-inputs JSON. Move them to `private/<industry>_<seed>/`. The delivered binder must look exactly like a normal run.
- [ ] **Same output:** for 3 seeds × 2 industries, the normal generator and the wrapper give the same cell values in every delivered file and the same file list. Compare values, not xlsx bytes (files contain timestamps).
- [ ] **Repeatable:** the same seed run twice gives the same hash of `sampled_world.json`.
- [ ] Generate 20 development binders (10 per industry). Record seed, industry, hashes and seconds per binder in `build/spike/WORLD_MANIFEST_DEV.csv`.

### Part B. Exact answers
A cell counts only if its answer can be computed in two separate ways that agree: the world value, and a small formula over source records.
- [ ] List the cells that have a link to the world (`pbc_file_map.json`, `pbc_validation.json`, the renderers' `cell_map`). Note which files have no link.
- [ ] Write three formula families, at most 6 inputs each: **COPY** (equals one record), **AGGREGATE** (a sum or count), **ARITHMETIC** (a fixed formula, for example performance materiality = 0.75 × overall materiality).
- [ ] On all 20 binders, formula = world value for **100%** of the cells you keep. A family with any mismatch is fixed or dropped. No tolerance widening.
- [ ] Target: at least 3 families with at least 30 good cells each. Report the real numbers in `build/spike/COVERAGE.md`.

### Part C. Evidence packs and the solvability check (the most important part)
- [ ] For each target cell build a pack of 8 records: the true source records (2–6) plus similar-looking wrong ones from the same area. Hide the target cell.
- [ ] Write a fixed task text per family (account, period, unit, what to compute). No answer in it.
- [ ] Answers and world links live only in `private/`. Add a test that fails if a pack contains any path, field name or ID from the answer store.
- [ ] **Solvability:** write a second, separate solver that sees only the pack and the task text (not the world, not the Part B formulas) and computes the answer by matching labels. Best if someone other than the Part B author writes it. Run it on every cell and sort the cells: match / mismatch / ambiguous / no record fits. **Only "match" cells stay.** Fix the exclusion rules before looking at what they remove. Report in `build/spike/SOLVABILITY.md` with examples.
- [ ] Export 150 kept cells for a later human check: `spike_out/HUMAN_AUDIT_150/ITEMS.html` (task + pack only), key in `private/`. We both check them after grading is over.
- [ ] Report the size of the packs (characters: average, median, 95th percentile, max). Study 3 needs this.

### Part D. Checker comparison
A checker decides whether a cited record really supports a claimed number.

| Checker | Rule |
|---|---|
| v1 | `src/d4/evidence/checker.py`, unchanged. Known weakness: accepts a label found anywhere near the number |
| v1.5 | new: account, period and column of the cited cell must match. Copied values only |
| v2 | new: v1.5 + computed values (each input matched, result recomputed, a single input passed off as a computation is rejected) |

- [ ] Build at least 200 development cases: wrong account, wrong period, wrong column, nearby number, far label, single input, and real support.
- [ ] Develop v1.5 and v2 on these only. Then **freeze** them (commit, record hashes).
- [ ] Only after the freeze: generate 10 binders from the held-out range, build at least 200 new cases, run all three checkers **once**. No checker edit afterwards.
- [ ] Report for each checker: wrong cases accepted, real support rejected (counts and rates, by case type). There is no pass mark; the honest table is the result.

### Part E. Numbers for the next decision
- [ ] Seconds per binder.
- [ ] Kept cells per binder, per family. From that: how many binders for 60 test binders with 6 kept cells each, and for 2,000 training cells.
- [ ] Prepare, but **do not run**, a small trial of 100 packs for two cheap "preparer" models (prompt, runner with a spend cap, scorer, a dry run with a fake model). It costs money and needs the owner's GO.

## 5. Done when

- [ ] One command rebuilds everything from seeds; two runs give the same hashes.
- [ ] `pytest` passes.
- [ ] `src/d4/` is byte-identical to the start.
- [ ] `build/spike/SPIKE_P_GEN_1_REPORT.md` exists. It starts with the outcome label and the numbers behind it, then lists each checkbox above as PASS / FAIL / PARTIAL with the file that proves it, every deviation, and what was not done.
- [ ] Pushed: `git push origin spike/p-gen-1`. Tell the owner the outcome label.

## 6. Outcome labels (decided in advance)

| Label | When | What it means for the thesis |
|---|---|---|
| **PASS** | Part A passes; 3+ families with 30+ exact cells; every kept cell is a solvability match | Studies 2, 2b, 3 go ahead |
| **NARROW** | Part A passes; only 1–2 families make it | Studies 2 and 2b go ahead on those families; one Study 3 test is dropped |
| **F-GOLD** | Part A passes; no family gives exact, solvable answers | Studies 2, 2b, 3 stop on this generator. The thesis keeps Study 1, the checker result (Part D) and the Vietnamese study, and we go to the supervisor with that |
| **F-GEN** | The wrapper cannot match the normal generator | Same as F-GOLD |

If the result sits between two labels, report the lower one. Do not build a replacement generator and do not add injected errors as a substitute. The test ends with the report.

## 7. Stop and ask the owner if

- a step seems to need a file outside this folder, a key, or an AI model call;
- the only way forward is to edit `src/d4/`;
- you find the seed ranges can collide.

## 8. Background (optional reading)

`plans/panel_r3_02_study2_architect.md` has pointers into the generator code (file and line numbers). Check each one before relying on it. `plans/04`, `05`, `06`, `07` are the plan texts behind this task.


---

## Handoff to Pai after Phase C (2026-11-12)

Phases A, B and C of the generator test are done. Phase D (checker comparison) and Phase E (numbers for the next decision) are yours. This section says what exists, what you must not touch, and how to start. Start with `build/spike/PHASE_C_REPORT.md`.

### 1. What was done, and by whom

Commits `e083f11` and `3023c53` are Pai's own work (Parts A and B). Every commit from `9bf73c2` onward was made by AI agents working in one session, not by a human: the **builder** (Claude Sonnet 5.5), the **independent solver writer** (Claude Sonnet 5.5, a fresh agent that saw only `build/spike/SOLVER_BRIEF.md` and 12 example packs) and the **coordinator** (Claude Opus 5.5). Git's "author" field shows the repository owner's name on these commits because they were created through the owner's git configuration; the `Co-Authored-By` line in each message names the model. The coordinator rulings are CR-01 to CR-07 in `build/spike/DEVIATIONS.md`; the solver's history is in `build/spike/SOLVER_PROVENANCE.md`.

| Commit | What it did | Author |
|---|---|---|
| `e083f11` | Part A: wrapper `gen_keep.py`, equivalence tests, 20 DEV binders | Pai |
| `3023c53` | Part B: exact-answer templates (COPY, AGGREGATE, ARITHMETIC), coverage report | Pai |
| `9bf73c2` | Registered seed ranges, seed guard in `gen_keep`, seed-range checker | Builder |
| `62848ec` | Environment receipts, `src/d4` sha256 snapshot, access log | Builder |
| `235dda4` | Regenerated the 20 DEV binders here; all hashes equal Pai's; world receipts; determinism tests | Builder |
| `37a6f49` | Part B templates checked on every eligible cell (about 17,000), funnel, per-binder statistics (marked block in `COVERAGE.md`) | Builder |
| `132524d` | `DEVIATIONS.md` | Builder |
| `e56a407` | Coordinator rulings CR-01 to CR-05 recorded | Builder (rulings by coordinator) |
| `3d8f687` | Solvability exclusion rules fixed before any solver existed | Builder |
| `d993d7f` | Pack builder (8 records), display check, leakage and masking tests, funnel, shortcut scan | Builder |
| `1a8a9ac` | Solver brief and 12 example packs | Builder |
| `afa93cc` | `DEVIATIONS.md` decisions D-14 to D-21 and observations | Builder |
| `933720c` | Shortcut split by document, full-pool shortcut rates | Builder |
| `321e864` | Rulings CR-06 (fiscal-year scope) and CR-07 (generation failures) recorded | Builder (rulings by coordinator) |
| `2817d50` | Independent displayed-pack solver, frozen, with its tests and provenance | Solver writer (Claude Sonnet 5.5); committed by coordinator (Claude Opus 5.5) |
| `efe5196` | Solver provenance: same-family disclosure, brief content check | Coordinator (Claude Opus 5.5) |
| `aa1aa1f` | Owner conditions recorded (original selection primary, CR-06 secondary) | Builder (conditions by coordinator and owner) |
| `65997cc` | CR-06 secondary analysis, CONFIRM pool (untouched seeds), CR-07 generation log | Builder |
| `c69090e` | Solvability audit of the frozen solver (PRIMARY, CR-06, CONFIRM) | Builder |
| `f4a6b7c` | Human audit export (150 items), pack statistics, audit tests | Builder |
| `00542c1` | Integrity re-run outputs on the final code (Part A and B tests, full tests, `src/d4` check) | Builder |
| `d2f0252` | R3-02 claim check and `PHASE_C_REPORT.md` | Builder |
| the last two commits (see `git log -2`) | this handoff section; `MANIFEST_PHASE_C.sha256` | Builder |

Provisional outcome label: see the first lines of `build/spike/PHASE_C_REPORT.md`. The label is decided by the PRIMARY analysis only (item 5).

### 2. Part D rule: held-out range, once, after the freeze

- Write v1.5 and v2 in `src/d4s2/` and develop them on DEV data only.
- **Freeze** them first: commit them, then write `build/spike/CHECKER_FREEZE.json` with the sha256 of each checker file (v1 is `src/d4/evidence/checker.py`, unchanged) and a timestamp, and commit that too.
- Only after that commit, generate the held-out range 7,100,200 to 7,100,299 and run all three checkers **once**. Do not edit any checker after the held-out run. A bug found later is reported, not fixed.

### 3. Do not touch `src/d4/**`

Study 1's checker v1 is frozen. Before and after your work run `python -m d4s2.receipts verify` (or `pytest tests/spike/test_src_d4_unchanged.py`); both compare `src/d4` with `build/spike/SRC_D4_SHA256.txt`. Also do not edit `src/d4s2/solver_displayed.py` (frozen at `2817d50`, sha256 `dbf1c88b...`), `_upstream/fab`, or the result files of Parts A and B.

### 4. Seed ranges are fixed

| Range | Use |
|---|---|
| 7,100,000 to 7,100,199 | development; already used: 000-003 (tests), 010-019 (the 20 DEV binders), 020-030 (CONFIRM pool), 100-102 (solver-brief examples) |
| 7,100,200 to 7,100,299 | held-out checker test, Part D, once, after the freeze |
| 7,230,017 to 7,230,216 | Study 2 TEST: never generate |
| 7,360,034 to 7,369,999 | Study 3 TRAIN/VAL: never generate |
| 7,480,051 to 7,480,250 | Study 3 fresh TEST: never generate |

`src/d4s2/seeds.py` is the guard. `gen_keep.run_synthetic_binder_keep` refuses any seed outside the allowed ranges before it writes a file; by default only the DEV range is allowed. The held-out range must be enabled explicitly (`allowed_seed_ranges=("held_out",)`) and only in Part D. The Study 2 and Study 3 ranges can never be enabled. `build/spike/check_fab_seeds.py` scans generated binders and exits non-zero on any seed outside the allowed ranges. The generator re-rolls a world with `seed + 100000 x attempt`; `seeds.py` proves no re-roll lands in another range.

### 5. How to start

1. Environment (Windows): clone as in section 2 above, then `cd _upstream/fab` and `uv sync --frozen --python 3.12` (do not change `uv.lock`). Always set `PYTHONUTF8=1` and `PYTHONPATH=src`. Use `_upstream\fab\.venv\Scripts\python.exe`. That environment has no numpy, scipy, pypdf or reportlab; if the whole-repo `pytest` needs them, make a separate environment and log each install (ruling CR-05).
2. DEV binders, packs and the solver audit are git-ignored (`spike_out/`, `private/`); rebuild them locally. The 20 DEV binders: `python -m d4s2.part_a --manifest spike_out/WORLD_MANIFEST_DEV_RERUN.csv`, then compare its hash columns with `build/spike/WORLD_MANIFEST_DEV.csv` (they must be equal). Part B targets: `python -m d4s2.exact_answers --out-dir spike_out/partb_rerun`, then copy `PART_B_TARGETS_DEV.jsonl` from there into `private/` (do not run it without `--out-dir`: it would overwrite Pai's `COVERAGE.md`). Packs: `python -m d4s2.pack_run` (original selection) and `python -m d4s2.pack_run --selection cr06`. Solver: `python -m d4s2.solver_displayed --packs spike_out/packs/dev --out spike_out/answers/dev.jsonl`, then `python -m d4s2.audit`. The CONFIRM pool and the example binders have their own modules (`confirm_pool`, `example_binders`); one stock-generator failure is expected there (see the report).
3. Do not run the solver on anything but pack files, and do not edit it.
4. Open items: **Part D** (checkers v1.5 and v2, at least 200 DEV cases, freeze, held-out once); **Part E** (seconds per binder, kept cells per binder and family, binder needs, the 100-pack trial package with a dry run and no API call); **W6** (one command that rebuilds everything, run twice with equal hashes; the final report; the manifest); the **human audit** of `HUMAN_AUDIT_150` after grading (the sealed key is `private/HUMAN_AUDIT_150_KEY.csv`); and Pai's **Python and package versions**, which Pai's files do not record: please add them (`python --version`, `uv --version`, `uv pip list`).
5. **Which selection sets the label.** The owner fixed it: the ORIGINAL Part B selection (first six eligible cells per family per binder, no replacement) is PRIMARY and alone decides the outcome label; if the evidence sits between two labels, report the lower one. CR-06 (only invoices dated inside the audited fiscal year are eligible) is a SECONDARY sensitivity analysis: report what it would change, never let it set the label. The PRIMARY run gives the provisional label in the first lines of `build/spike/PHASE_C_REPORT.md`.
