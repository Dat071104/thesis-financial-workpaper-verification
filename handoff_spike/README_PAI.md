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
