# PROMPT 37: Opus as SPIKE BUILDER, P-GEN-1 exact-gold spike ($0, no API)

> **Written by:** Claude (plan owner), 2026-11-10. **Sent by:** the owner, to a **fresh** Claude Opus 5.5 session opened at the root of a checkout of branch `spike/p-gen-1` (see `handoff_spike/README_PAI.md`). All paths below are relative to that checkout root.
> **Runs in parallel with** T0 human grading. It shares nothing with T0.
> **Source of the design:** master plan v4.2 (Step 3), plan v4.1 §5.1, Sol v4 §4.1, panel R3-02 §5.2–§5.7. This prompt is self-contained; where it differs from those files, this prompt wins.
> **Language:** everything you write (code, comments, reports) is in English.

---

## 0. What this is and why it matters

The thesis asks whether an AI reviewer fixes or breaks a financial workpaper. Three planned studies (Study 2, 2b and 3) need tasks whose correct answer is known **exactly**, with no LLM judge. The plan is to get those tasks from the public FinancialAuditBench (FAB) synthetic-binder generator: it samples a hidden "world" (the company's true numbers), then renders the files an auditor would receive. The true numbers are the gold.

There is one known obstacle. The stock generator deletes the world after every successful run: `synthetic_binders/fsm.py` line 73 calls `_remove_successful_run_working_files`, which removes `sampled_world/`, `validation/` and one planning JSON. Patch **P-GEN-1** keeps them.

This spike answers one question with evidence: **can we produce binders with exact, independently checked gold, where the displayed evidence alone is enough to derive that gold?** Everything downstream waits for this answer. Your job is to build the pieces, measure, and report truthfully. A clean negative result is a successful spike. Do not rescue a failing check by relaxing it.

You run to the end without asking routine questions. When something is unclear, take the conservative choice, record it in `build/spike/DEVIATIONS.md`, and continue. Stop only for the hard stops in §2.

## 1. Workspace

- **Your worktree:** the checkout root, branch `spike/p-gen-1` (created from `build/sol-dev` @ `199f7e6`). It contains the existing method code under `src/d4/`.
- **Upstream FAB source:** the public repository `https://github.com/modus-audit/financial-audit-bench`, commit `fc8a5cc76f71c399a93b91ac7d0290ee188a356c`. Clone it into `_upstream/fab`, check out that exact commit, and confirm the tree is clean. This one `git clone` is allowed network use. Use only the generator source code; do not download or open FAB task data, rubrics or leaderboard outputs. FAB needs Python ≥ 3.12 and < 3.14; the system Python is 3.14, so let `uv` provide the interpreter.
- **Where things go** (all inside the worktree):

| Path | Content | Git |
|---|---|---|
| `src/d4s2/` | all new spike code (wrapper, templates, pack builder, checkers v1.5 and v2, suites) | commit |
| `tests/spike/` | tests for the above | commit |
| `build/spike/` | report, receipts, manifests, deviations, access log | commit |
| `_upstream/`, `spike_out/` | upstream copy, generated binders and packs | ignore |
| `private/` | retained worlds, validation folders, the gold store | ignore; never inside any model payload |

- **Do not edit any existing file under `src/d4/`.** Checker v1 (`src/d4/evidence/checker.py`) is frozen for T0. Record the sha256 of every file under `src/d4/` at start and at end, and show they are identical. Import from `src/d4/`; add new behaviour only in `src/d4s2/`.
- Commit small, each commit with tests. Commit on `spike/p-gen-1` only. **Do not merge, do not touch `main` or `build/sol-dev`.** Do not push; the human running this session pushes after reading the report.
- Installing packages from PyPI is allowed; log each one. No other network use.
- Ignore any `AGENTS.md` found above this checkout. No Groq, no key rotation.

## 2. Firewall and hard stops

**You may read:** your worktree; your private upstream copy; and the plan files in `handoff_spike/plans/`, in particular:
- `handoff_spike/plans/panel_r3_02_study2_architect.md` (code pointers into the generator, marked [V] where its author checked them; re-verify each one you rely on)
- `handoff_spike/plans/04_ADVANCED_PLAN_v4.1_FINAL.md`
- `handoff_spike/plans/05_PLAN_v4.2_DELTA.md`

**You must never open, list, copy or search:**
- anything outside this checkout, in particular any T0 output, any human grading packet or label file (`CALIB`, `G1C`, `G2`, `ITEMS.html`, `LABELS_*.csv`), answer keys, FAB task data, rubrics, parquet files, and the Downloads folder;
- any `SHARE_TO_BUILD`, `EVAL`, `SEALED_FINAL`, `HUMAN`, `VERIFY*` folder;
- any `.env`, key file or credential, anywhere;
- any FAB task, rubric, score, judge verdict or PILOT/FINAL material.

**No model calls of any kind.** No API key is needed and none may be read. Do not use a subagent as a stand-in "preparer" or "reviewer" to estimate error rates: those numbers must come from the named cheap models in a later, separately approved pilot.

Log every file you read outside the worktree in `build/spike/ACCESS_LOG.csv` (`ts, path, purpose`).

**Hard stops** (write `build/spike/STOP.md` with the facts, then end):
1. A step cannot be done without reading a forbidden path, a key, or the network beyond PyPI.
2. The only way forward is to edit a file under `src/d4/` or to write into the read-only upstream folder.
3. You find evidence that a seed range in §3 collides with another range or with a published FAB binder.
4. Anything suggests T0 files or the grading folders were touched by this session.

Everything else is decided by you, conservatively, and recorded.

## 3. Seed registry (frozen by the plan owner; verify, do not change)

The generator rerolls with `seed + 100_000 * attempts` (`priors/graph/construct.py` L126). Ranges therefore must not share residues modulo 100,000. Confirm that line still reads so in your copy, and confirm no other seed arithmetic exists; if it does, hard stop 3.

| Range | Purpose | This spike |
|---|---|---|
| 7,100,000–7,100,199 | DEV (templates, packs, checker DEV suite) | **use** |
| 7,100,200–7,100,299 | Held-out checker suite | use **once**, in W4 step 3 only |
| 7,230,017–7,230,216 | Study 2 TEST | **never generate** |
| 7,360,034–7,369,999 | Study 3 TRAIN and VAL | **never generate** |
| 7,480,051–7,480,250 | Study 3 fresh TEST cohort (reserve) | **never generate** |

Both industries (`manufacturing`, `staffing_services`) are used throughout. Write `src/d4s2/seeds.py` with these ranges and a guard that refuses any seed outside the two ranges this spike may use.

You cannot check the seeds of the published FAB binders, because that data is behind the firewall. Instead, write `build/spike/check_fab_seeds.py`: a script that takes a folder, reads only the `seed` field of each `generation_manifest.json`, and reports overlap with the registry. The plan owner will run it.

## 4. Work packages

### W0. Setup and receipts
- [ ] Private upstream copy at the pinned commit; record the commit hash and the sha256 of `uv.lock` (G-HASH-1).
- [ ] A dedicated virtual environment for the spike; record Python and package versions.
- [ ] sha256 snapshot of `src/d4/**` (compared again in W6).
- [ ] `.gitignore` entries for `_upstream/`, `spike_out/`, `private/`.

### W1. P-GEN-1: keep the world
- [ ] Write `src/d4s2/gen_keep.py`. It runs the same six stages in the same order as `run_synthetic_binder` and writes the generation manifest, but does not delete the working files. It then moves `sampled_world/`, `validation/` and the planning inputs JSON to `private/<industry>_<seed>/`, so the delivered binder folder looks exactly like a stock run. Upstream code stays unmodified. Record the sha256 of `gen_keep.py` (G-HASH-2).
- [ ] If replicating the stage order cannot reach equivalence, the allowed fallback is a minimal flag-guarded change to line 73 **in your private copy only**, recorded as a diff with its sha256. If that also fails, outcome **F-GEN** (§5).
- [ ] **Equivalence test** on 3 DEV seeds × 2 industries: stock and patched runs deliver identical cell values in every delivered file and identical `generation_manifest.json` artifact lists. Compare parsed cell values and text, not xlsx bytes (workbook writers embed timestamps).
- [ ] **Determinism test:** the same seed generated twice gives the same sha256 for `sampled_world.json` and for the path-normalised `pbc_file_map.json`.
- [ ] Generate the DEV pool: 20 binders (10 per industry) from the DEV range. Write `build/spike/WORLD_MANIFEST_DEV.csv` (`seed, industry, attempts_used, sha256_world, sha256_file_map, validation_status, wall_seconds`) (G-HASH-4).
- [ ] Record whether any binder needed a reroll, and the final draw seed if so.

### W2. Gold templates and coverage
A target cell is eligible only if its gold can be computed in two independent ways that agree: the world field, and a small template function applied to operand records.

- [ ] Build the candidate inventory from the retained lineage (`pbc_file_map.json`, `pbc_validation.json` → `cells_tied_to_lineage`, and the renderers' `cell_map`). Report coverage per request family, and list what has no usable lineage (R3-02 §5.2 names renderers with an empty `cell_map`; confirm or correct that list).
- [ ] Implement three template families, each with at most 6 operands:
  - **COPY:** the target equals one source record.
  - **AGGREGATE:** the target is a sum or count over a defined set of records (for example, gross receivables from the subledger).
  - **ARITHMETIC:** the target is a fixed formula over operands (for example, overall materiality = round(benchmark × 0.01); performance materiality = 0.75 × overall).
  More families are welcome if they meet the same bar.
- [ ] **Exactness test:** on all 20 DEV worlds, template(operands) equals the world field for **100%** of included cells, under a stated numeric rule (exact Decimal equality unless the generator itself rounds; then state the rounding). A template with any mismatch is fixed on DEV or dropped. Never widen a tolerance to make a template pass.
- [ ] Deliver `build/spike/COVERAGE.md`: per family and industry, candidate cells per binder (mean, min, max), operands per cell, and the eligibility funnel (all lineage cells → templated → exact → solvable after W3).
- [ ] Bar for the report: at least 3 families, each with at least 30 exact candidate cells across the DEV pool. Report the real numbers either way.

### W3. Evidence packs and the solvability audit
This package is a hard gate in the plan. It is never weakened to reach a count.

- [ ] **Pack builder:** for a target cell, index the delivered files with the existing extractor (`src/d4/extract/`), then build a pack of K = 8 records: the lineage operands (2–6) plus distractor records from the same request family, chosen by a deterministic lexical ranking with a fixed seed. The target cell itself is masked. Note the known caveat that formula cells without a cached value vanish from the index, and count how many candidates this removes.
- [ ] **Task text:** a fixed template per family that states the account, period, unit and what to compute, as an audit procedure would. It never contains the answer.
- [ ] **Gold store:** gold values, lineage IDs and world paths live only under `private/`. A payload is `{task text, pack records as displayed}` and nothing else. Write a test that fails if any payload contains a `private/` path, a lineage or world field identifier, or any key from the gold store. A COPY target's value legitimately appears inside an evidence record; that is evidence, not leakage, so the test checks for identifiers and fields, not for the number.
- [ ] **Independent solver.** Solvability means the displayed pack justifies the gold by account, period, unit and operands, without access to the world. To keep this independent, have a **fresh subagent** write `src/d4s2/solver_displayed.py`. Give it only the payload format and the task-text templates. It must not see the template code from W2, the lineage, or anything under `private/`. The solver selects operands by matching displayed labels (account, period, column header, unit) and computes the answer. Record exactly what the subagent was given.
- [ ] **Audit:** run the solver on every eligible DEV cell. Classify each as SOLVED_MATCH, SOLVED_MISMATCH, AMBIGUOUS (more than one displayed record fits) or UNMAPPED (no record fits). Only SOLVED_MATCH cells stay eligible. Write the exclusion rules down before looking at which cells they remove, and apply them unchanged. Report counts per family and industry in `build/spike/SOLVABILITY.md`, with five concrete examples of each failure class.
- [ ] **Human audit packet:** export 150 eligible cells, stratified by family and industry, as `spike_out/HUMAN_AUDIT_150/ITEMS.html` (task text and pack only) plus a sealed `private/HUMAN_AUDIT_150_KEY.csv`. The students audit it later; you do not.
- [ ] **Pack statistics:** characters and whitespace tokens per payload (mean, p50, p95, max) per family. A later study fine-tunes an 8B model on these payloads, so length matters.

### W4. Checker assay (K4-D)
A checker decides whether a cited evidence record really supports a claimed value. Three versions are compared on the same cases.

| Checker | Rule |
|---|---|
| v1 | `src/d4/evidence/checker.py`, unchanged. Known weakness: it accepts a label found anywhere in quote + row + column header + title block. |
| v1.5 | New, `src/d4s2/checker_v15.py`: deterministic field match. Account, period and column of the cited cell must match the claim. VALUE claims only. |
| v2 | New, `src/d4s2/binding.py`: v1.5 plus COMPUTED claims: every operand is bound by the same field match, the expression is recomputed, and a "computation" that is a bare operand is rejected. Also reject when the same row or header carries a sibling-account label. |

Steps, in this order:
1. [ ] **DEV suite** from the DEV pool, programmatic, at least 200 cases: decoys of six kinds (wrong account, wrong period, wrong column, adjacent number, distant label, bare operand) and genuine-support cases, roughly balanced. Develop v1.5 and v2 against this suite only.
2. [ ] **Freeze:** commit v1.5 and v2 and record their sha256 in `build/spike/CHECKER_FREEZE.json` with a timestamp.
3. [ ] **Held-out suite:** only now generate binders from 7,100,200–7,100,299 (10 are enough) and build at least 200 cases with the same generator of cases. Run all three checkers **once**. No checker edit after this point. If you find a bug afterwards, report it and leave the held-out numbers as they are.
4. [ ] Report, for each checker on each suite: false support (decoy accepted) and false reject (genuine support refused), as raw counts and rates, split by decoy kind and by VALUE / COMPUTED. Publish 10 counterexamples per checker. There is no pass threshold: the thesis claim depends on whether v2 beats v1.5 and where, so the honest table is the deliverable.
5. [ ] Leave a documented slot and file format for 20 hand-written cases that a student will add later.

### W5. Measurements for the next gate, and a pilot package that makes no calls
- [ ] **Wall time** per binder (mean, max) on this machine, and peak memory if easy to get.
- [ ] **Yield:** eligible cells per binder after W3, per family. From that, the number of binders needed for (a) 60 TEST binders with at least 6 eligible cells each, and (b) 2,000 training cells for Study 3, with the generation time each implies.
- [ ] **Preparer pilot package, ready but not run.** The plan needs the error rate of two cheap "preparer" models on eligible cells. That costs money and needs the owner's approval, so prepare everything except the calls:
  - 100 DEV payloads (stratified), with a preparer prompt of the form: role = staff preparer; fill cell X per procedure Y from these records; return JSON `{value, cited_records}`. Single call, no tools.
  - a runner that takes model identifiers and prices from a config file left blank, enforces a spend cap from that config, and reads the key only from an environment variable;
  - a scorer against the gold store (exact match under the W2 numeric rule; ABSTAIN and unparseable answers counted separately);
  - a mock-transport run proving the whole path works end to end;
  - a token estimate for the 100 × 2 calls.
  State clearly in the report that no model was called.

### W6. Reproduction and report
- [ ] One command regenerates everything from seeds: `uv run python -m d4s2.run_spike` (or equivalent). Run it twice into two folders and show identical hashes for worlds, payloads, suites and result tables.
- [ ] `pytest` green; save the output.
- [ ] sha256 of `src/d4/**` identical to the W0 snapshot.
- [ ] Proof by search that `src/d4s2/` makes no network call and reads no `.env` or key (the pilot runner's environment-variable read is the one allowed mention).
- [ ] `build/spike/SPIKE_P_GEN_1_REPORT.md`, written for a reader who has not seen this session. Lead with the outcome label from §5 and the numbers behind it. Then: what was built, each acceptance item with PASS / FAIL / PARTIAL and its evidence file, every deviation, every claim in R3-02 that you found to be wrong, open risks, and what you did not do. Mark each statement VERIFIED (you ran it) or INFERENCE.
- [ ] `build/spike/MANIFEST.sha256` over the committed spike files.

## 5. Outcomes (written by the plan owner before the spike; you report which one the evidence meets)

| Label | Condition | Consequence (decided already; not yours to change) |
|---|---|---|
| **PASS** | W1 equivalence and determinism pass; at least 3 families with at least 30 exact cells each; every included cell is SOLVED_MATCH | Studies 2, 2b and 3 proceed to registration |
| **NARROW** | W1 passes; only 1 or 2 families meet the bar | Study 2/2b proceed on those families; the held-out-template test in Study 3 is dropped and that is disclosed |
| **F-GOLD** | W1 passes; no family reaches exact gold with solvable packs | Studies 2, 2b and 3 close on this generator. The thesis keeps Study 1, the checker assay (W4, on whatever cases exist) and RQ4-VN. Whether to build a small generator of our own is a separate plan-owner decision |
| **F-GEN** | Neither the wrapper nor the guarded fallback reaches equivalence or determinism | Same as F-GOLD |

If the evidence sits between two labels, report the lower one and say what would move it up. Do not build a replacement generator, do not add injected errors as a substitute for natural ones, and do not start Study 2. The spike ends with the report.

## 6. Final message

When finished, reply with: the outcome label; the five numbers that matter most (families passing, eligible cells per binder, solvability match rate, v1 / v1.5 / v2 false-support rates on the held-out suite, seconds per binder); the path of the report; the list of local commits; and anything the plan owner must decide. Keep it under one page.
