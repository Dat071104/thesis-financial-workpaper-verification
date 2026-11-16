> **SUPERSEDED for run 2 (16 Nov 2026).** Read `build/spike/DECISIONS_IN_FORCE.md` in full instead. This file is kept unchanged below for history.

# Prompt 37 — build the P-GEN-1 generator spike for Pai

> **Working prompt prepared 2026-11-12.** The task specification is `handoff_spike/README_PAI.md`. Follow it when this prompt is shorter or ambiguous. This file is not a recovered copy of a prior prompt 37. The supporting plan texts are `handoff_spike/plans/04_ADVANCED_PLAN_v4.1_FINAL.md`, `05_PLAN_v4.2_DELTA.md`, `06_PROTOCOL_CLARIFICATIONS_PC4-PC7_2026-11-10.md`, and `07_STUDY3_DESIGN_NOTE_2026-11-10.md`. The panel note is background, not a source of extra binding thresholds. Do not alter the frozen plan or its gates.

## Your assignment

You are the coding builder for Pai's **P-GEN-1 generator test**, not a preparer, reviewer, grader, or Study 3 trainer. Answer whether the FinancialAuditBench generator can produce binders with exact answers that are solvable from the evidence a model would see. Work on `spike/p-gen-1`, separate from the grading folder. This is a **$0** spike: no model API call, API key, real preparer/reviewer, or paid trial. A clear failure is a valid result. Do not relax a check to make it pass.

Start by reading `handoff_spike/README_PAI.md` in full. Use Python 3.12 or 3.13 for FAB (not 3.14) and record tool versions. Use the pinned FAB generator commit `fc8a5cc76f71c399a93b91ac7d0290ee188a356c`. The handoff has the clone and `uv` setup commands. No dataset download is needed; generate synthetic data from the registered seeds. Do not use FAB task data.

### File boundaries

| Location | Purpose |
|---|---|
| `src/d4s2/` | New spike implementation; commit |
| `tests/spike/` | New spike tests; commit |
| `build/spike/` | Reports, tables, deviations; commit |
| `_upstream/` | Private FAB source copy; ignore in Git |
| `spike_out/` | Generated binders and human audit items; ignore in Git |
| `private/` | Retained worlds and answer store; ignore in Git |

Do not edit `src/d4/`; its Study 1 checker v1 is frozen. Do not edit FAB source except, if necessary, a small private-copy switch around `synthetic_binders/fsm.py` line 73; document its diff. Keep grading packets, labels, Study 1 results, hidden rubric material, FINAL data, credentials, and secrets out of the spike. Add/check the three ignored paths before generating files. Record unclear choices in `build/spike/DEVIATIONS.md`; stop and ask the owner if a key/model call, a file outside this task's scope, an edit to `src/d4/`, or colliding seed ranges seem necessary.

### Seeds

| Range | Use in this spike |
|---|---|
| `7,100,000–7,100,199` | Development |
| `7,100,200–7,100,299` | Held-out checker test: use once in Part D |
| `7,230,017–7,230,216` | Study 2 TEST: do not generate |
| `7,360,034–7,369,999` | Study 3 TRAIN/VAL: do not generate |
| `7,480,051–7,480,250` | Study 3 fresh TEST: do not generate |

Generator retries use `seed + 100000 × attempt`; preserve split separation. Use both `manufacturing` and `staffing_services` industries.

## Part A — keep the world

1. Implement `src/d4s2/gen_keep.py` as a wrapper over the same six FAB generator stages. Preserve `sampled_world/`, `validation/`, and the planning-inputs JSON under `private/<industry>_<seed>/`. Delivered binders must match normal generator output.
2. Compare stock versus wrapper on **3 seeds × 2 industries**: identical file lists and cell values in every delivered file. Compare values, not raw `.xlsx` bytes, because timestamps can differ.
3. Run the same seed twice and compare the `sampled_world.json` hashes.
4. Generate **20 DEV binders, 10 per industry**. Record seed, industry, hashes, and seconds per binder in `build/spike/WORLD_MANIFEST_DEV.csv`.

## Part B — exact answers

1. Inventory world-linked cells using `pbc_file_map.json`, `pbc_validation.json`, and renderer `cell_map`; report files with no usable link.
2. Implement three formula families with **at most six inputs** each: COPY, AGGREGATE, and ARITHMETIC. Use source records independently of the retained world value.
3. Across all 20 binders, require formula = world value for **100% of kept cells**. Fix or drop a mismatching family; do not widen tolerance or remove individual failures after seeing them.
4. Report coverage by family in `build/spike/COVERAGE.md`. The target is **at least three families with at least 30 good cells each**.

## Part C — displayed evidence and solvability

1. For each target cell, build an **eight-record** pack: 2–6 true source records plus similar wrong records from the same area. Hide the target cell. Provide fixed task text per family with account, period, unit, and requested calculation; never include the answer.
2. Keep answer keys and world links only in `private/`. Test that a pack contains no answer-store path, field name, or ID.
3. Write a separate solver using **only the pack and task text**, not the world or Part B formulas. Classify every candidate as match, mismatch, ambiguous, or no fitting record. Only matches remain. Fix exclusion rules before examining which cells they remove. Report counts and examples in `build/spike/SOLVABILITY.md`.
4. Export **150 kept cells** for a later human audit at `spike_out/HUMAN_AUDIT_150/ITEMS.html`, showing task and pack only. Keep the key in `private/`. The human check is later, after grading.
5. Report pack length in characters: average, median, 95th percentile, and maximum.

## Part D — checker comparison

Keep `src/d4/evidence/checker.py` unchanged as v1. Implement v1.5 in `src/d4s2/` with account, period, and cited-column matching for copied values. Implement v2 with those checks plus computed-value operand matching, recomputation, and rejection of a single input presented as a computation.

Build **at least 200 DEV cases**, covering wrong account, wrong period, wrong column, nearby number, far label, single input, and genuine support. Develop v1.5/v2 only on DEV. Then commit and record their hashes. After that freeze, generate **10 binders from the held-out range**, build **at least 200 new cases**, and run v1, v1.5, and v2 **once**. Do not edit the checkers afterward. Report wrong cases accepted and real support rejected, both counts and rates by case type. The handoff sets **no pass mark** for this comparison.

## Part E — prepare the next decision

Report generation seconds per binder and kept cells per binder and family. Calculate the binder needs for **60 TEST binders with six kept cells each** and for **2,000 training cells**, using observed yield. Prepare a **100-pack**, two-preparer trial package: prompt, runner with a spend cap, scorer, and dry run with a fake model. Do not call the real preparers. The paid pilot requires the owner's separate GO.

## Outcome and handoff

Apply the labels exactly as `handoff_spike/README_PAI.md` §6 defines them:

| Label | Condition |
|---|---|
| **PASS** | Part A passes; at least three families have at least 30 exact cells; every kept cell is a solvability match |
| **NARROW** | Part A passes; only one or two families make it |
| **F-GOLD** | Part A passes; no family yields exact, solvable answers |
| **F-GEN** | The wrapper cannot match the normal generator |

If a result falls between labels, report the lower one. Do not build a replacement generator or substitute injected errors. Stop with the report.

The final `build/spike/SPIKE_P_GEN_1_REPORT.md` starts with the outcome label and supporting numbers. Then list each checkbox from `handoff_spike/README_PAI.md` as PASS, FAIL, or PARTIAL, with its proof file, every deviation, and unfinished work. Provide one command to rebuild from seeds; run it twice and compare hashes. Run `pytest`; show that `src/d4/` is byte-identical to its initial state. Commit and push only `spike/p-gen-1` (`git push origin spike/p-gen-1`), then tell the owner the outcome label. Do not merge into `main` or `build/sol-dev`.
