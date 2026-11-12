# P-GEN-1 generator test: Phase C report

Written for a reader who has not seen the session. Each statement is marked **VERIFIED** (checked on disk, in data, or by a saved test run; the file is named) or **INFERENCE** (a judgment from evidence). This is the Phase C report, not the final spike report: Phases D and E and the reproduction step W6 were not done.

## 1. Provisional outcome label

**NARROW (provisional)**, from the PRIMARY analysis only. The owner fixed the rule: the original Part B selection (first six eligible cells per family per binder, no replacement) alone decides the label, and if the evidence sits between two labels the lower one is reported.

| Number (PRIMARY, 20 DEV binders, 2 industries) | Value |
|---|---:|
| Cells kept by Part B | 357 |
| Packs built (8 records each) | 237 |
| `BUILDER_UNMAPPED` (no pack could be built) | 120 (60 manufacturing ARITHMETIC, 60 staffing COPY) |
| Frozen solver: SOLVED_MATCH / MISMATCH / AMBIGUOUS / NO_FIT | 237 / 0 / 0 / 0 |
| of the 237, `ARITHMETIC_DEGENERATE` (outside the family bar) | 60 |
| Families with at least 30 SOLVED_MATCH cells | 2: COPY 60 (manufacturing only), AGGREGATE 117 |
| ARITHMETIC SOLVED_MATCH cells that count | 0 |

- VERIFIED (`SOLVABILITY.md`, `SOLVABILITY.json`, `PACK_FUNNEL_DEV.md`): the table above. The solver is `src/d4s2/solver_displayed.py`, frozen at `2817d50`, sha256 `dbf1c88b97600f8ec2037a3531eaa2436f4c17d7fd6726d01b1986d67a46ad86`, run unedited with no crash. Rules: `SOLVABILITY_RULES.md`, committed (`3d8f687`) before any solver existed.
- W1 (Part A, keep the world) status: **PASS**, re-verified on the final code (section 6).
- INFERENCE: the label is NARROW and not borderline: two families clear the bar by a wide margin and the third has zero counting cells, so there is no "between labels" case.
- **What would move the PRIMARY label up** (VERIFIED where counted, INFERENCE where it is a consequence): only a third family can do it, and that is ARITHMETIC. Under the PRIMARY selection it has 0 counting cells for two data reasons. (a) The 60 manufacturing cells are the six lowest invoice numbers per binder; these are prior-year invoices that the FY2025 register lists but the revenue-detail file does not, so their operands have no displayed record (`NO_OPERAND_RECORD`, 60 of 60). (b) The 60 staffing cells are degenerate: discount, freight, rebate and tax are zero on all 3,772 eligible staffing rows, so the formula is Quantity x Price (ruling CR-04 keeps them off the bar). The label would move to PASS if the owner changed the eligibility rule so that invoices outside the audited fiscal year are not eligible (that is CR-06, below), or if a non-degenerate staffing template were built (a follow-up idea only; not built, not part of this spike).
- **SECONDARY label (CR-06), for information only: PASS** (3 families). It does not set the label.

## 2. PRIMARY and SECONDARY runs

Frozen-solver audit, same rules in all three runs (`SOLVABILITY.md`):

| Run | Packs built / kept | Unmapped | SOLVED_MATCH | AMBIGUOUS | COPY | AGGREGATE | ARITHMETIC (not degenerate) | Label |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| PRIMARY: original selection (`spike_out/packs/dev`) | 237 / 357 | 120 | 237 | 0 | 60 | 117 | 0 | **NARROW** |
| SECONDARY: CR-06 (`dev_cr06`) | 357 / 357 | 0 | 344 | 13 | 107 | 117 | 48 | would be PASS |
| SECONDARY-CONFIRM: CR-06 on untouched seeds (`confirm_cr06`) | 338 / 338 | 0 | 317 | 21 | 99 | 98 | 50 | PASS |

- A PASS/NARROW difference exists, and it rests entirely on CR-06 (VERIFIED: the funnels in `PACK_FUNNEL_DEV.md`, the audit above).
- **CR-06** (coordinator ruling after the first funnel, adopted on DEV after the problem was seen; disclosed as such): a target is eligible only if its invoice date (for inventory SKUs the register period) lies inside the audited fiscal year named in the register's period label. The rule reads only the displayed date and period label (a test runs it with a context that holds nothing else) and reproduces Part B's selection exactly when switched off.
- **CONFIRM pool** (seeds 7,100,020 upward, ten per industry, generated after the criterion was written down): VERIFIED (`CONFIRM_POOL_CR06.md`): among all 16,923 in-scope eligible cells there were 0 value mismatches, 0 exactness failures and 0 display failures, so the pre-declared criterion is met. All 660 display failures in the CONFIRM pool are outside the fiscal year. Applying the original rule to the same CONFIRM binders leaves the same pattern (60 manufacturing ARITHMETIC and 60 staffing COPY unmapped).
- The 13 and 21 AMBIGUOUS cells are all manufacturing COPY. VERIFIED: in every one, the shipment record's "Support reference" text lists partial shipments (for example "(1.21 tons) / (0.63 tons)") that add up to the Quantity cell, and the solver reads those numbers as a second candidate. The classification stands (nothing is reclassified, the solver and the pack profile were not changed after seeing results). INFERENCE: a model reading the same record could be misled the same way; the solver's choice to read numbers inside text cells is its own design.
- INFERENCE: the 237 of 237 match rate says the packs are solvable by a label-matching program that sees only the pack. It does not say a language model would find the right records, and every pack was built to contain the operand records, so a perfect match rate is expected.

## 3. Acceptance items W0 to W3 (README_PAI parts A to C)

| Item | Status | Evidence |
|---|---|---|
| W0 environment, pinned upstream, receipts, `src/d4` snapshot | PASS | `W0_RECEIPTS.json`, `SRC_D4_SHA256.txt`, `SRC_D4_VERIFY_C2.txt` |
| W0 seed ranges and guard, seed checker, access log, deviations | PASS | `seeds.py`, `check_fab_seeds.py`, `FAB_SEEDS_CHECK_DEV.json` (44 manifests, all DEV range), `ACCESS_LOG.csv`, `DEVIATIONS.md` |
| W1 wrapper over the six stages, keeps the world | PASS | `gen_keep.py`, `PYTEST_C2_gen_keep.txt` (7 passed) |
| W1 same output as stock, 3 seeds x 2 industries; same seed twice gives the same world hash | PASS | Pai's tests, re-run on final code; plus builder tests of the whole retained tree and the path-normalised file map (`PYTEST_C2_full_spike.txt`) |
| W1 20 DEV binders with manifest | PASS | `WORLD_MANIFEST_DEV.csv` (Pai, unchanged); regenerated here, every hash column equal (`CROSS_MACHINE_HASH_COMPARISON.txt`); `WORLD_RECEIPTS_DEV.csv` |
| W2 inventory of world-linked cells | PASS | `LINEAGE_INVENTORY_DEV.csv` (Pai, unchanged), 24 file paths without a link listed in `COVERAGE.md` |
| W2 three families, at most 6 inputs; formula equals world value on 100% of kept cells | PASS | `COVERAGE.md`; the marked builder block adds all eligible cells (17,654 on the 20 DEV binders, 18,243 in the CONFIRM pool): 0 mismatches against world, cell map and delivered cell |
| W2 at least 3 families with at least 30 exact cells | PASS (exactness only) | `COVERAGE.md`: COPY 120, AGGREGATE 117, ARITHMETIC 120 kept and exact |
| W3 an 8-record pack per target cell, target hidden | PARTIAL | 237 of 357 PRIMARY cells (66%) got a pack; 120 are `BUILDER_UNMAPPED`. 357 of 357 under CR-06 |
| W3 fixed task text per family, no answer in it | PASS | `SOLVER_BRIEF.md`, `test_packs.py` (gold absent from task text) |
| W3 answers and world links only under `private/`; test that no path, field name or ID leaks | PASS | `test_packs.py`; masking checker with negative controls |
| W3 separate solver sees only pack and task text; classify every candidate; only matches stay | PASS with a caveat | frozen solver `2817d50`; `SOLVABILITY.md`. Caveat: the solver writer, the builder and the coordinator are all Claude models (section 7) |
| W3 export of 150 kept cells for a later human audit | PASS (export); the human check itself is pending | `spike_out/HUMAN_AUDIT_150/ITEMS.html` (git-ignored; rebuild with `python -m d4s2.human_audit`), sealed key `private/HUMAN_AUDIT_150_KEY.csv`; `test_audit_c2.py` |
| W3 pack size report | PASS | `PACK_STATS.md` |

Human audit packet (VERIFIED): 150 items, 30 per stratum over the five non-degenerate family x industry strata (manufacturing COPY, AGGREGATE, ARITHMETIC; staffing COPY, AGGREGATE), SOLVED_MATCH cells only. Drawn from PRIMARY first: manufacturing COPY, manufacturing AGGREGATE and staffing AGGREGATE are all PRIMARY; manufacturing ARITHMETIC and staffing COPY have no PRIMARY match and are filled from cells that exist only under CR-06 (tag `CR06_ONLY`, in the sealed key only). The HTML holds task text and pack only.

Pack size, all PRIMARY packs (VERIFIED, `PACK_STATS.md`): characters of the compact JSON mean 5,186, median 4,993, p95 6,065, max 6,092; whitespace tokens of the file text mean 768, p50 724, p95 956, max 972. CR-06 packs: compact mean 5,404, p95 6,602, max 6,697.

## 4. Coordinator rulings and owner conditions (all in `DEVIATIONS.md`)

| Ruling | What it says |
|---|---|
| CR-01 | On the target row show only identifier cells and declared operand cells; all other numeric cells are masked. COPY and AGGREGATE take operands from a different displayed record, otherwise the cell is `BUILDER_UNMAPPED`. |
| CR-02 | Distractors never share the target's key. The shortcut rate (another record with the same key shows the gold value) is counted and reported, not hidden. |
| CR-03 | An operand counts as displayed only if a delivered record found by its key shows the world value under the numeric rule (cents rounding of manufacturing Price stated). |
| CR-04 | Staffing ARITHMETIC cells with all non-gross components zero are built, tagged `ARITHMETIC_DEGENERATE`, and kept off the family bar and the label. |
| CR-05 | `uv.lock` unchanged; a separate environment only if W6 needs one. Not needed so far. |
| CR-06 | Fiscal-year scope as a value-blind eligibility rule; SECONDARY sensitivity analysis only (owner condition 1). |
| CR-07 | A stock-generator validation failure is a recorded outcome: no retry, no patch, no silent substitution; the replacement is the next unused seed, logged. |
| Owner conditions | Original selection is primary. Pai's A/B result files stay as recorded (only separate files or marked appended blocks). A/B tests re-run on the final code. Credit to Pai for `e083f11` and `3023c53`. Solver frozen at `2817d50`. |

Builder decisions inside these rulings are D-01 to D-26 in `DEVIATIONS.md`.

## 5. Findings

### 5.1 Shortcut rate (design finding; the packs are protected from it, an open binder is not)

VERIFIED (`PACK_FUNNEL_DEV.md`, `MAPPABLE_POOL_DEV.md`). "Shortcut" means: another delivered record with the same invoice number or SKU shows the gold value exactly in a numeric cell, other than the target row and the declared operand records. The packs exclude such records; this matters for studies in which a model reads the whole binder.

| Industry, family | PRIMARY kept cells | CR-06 kept cells | All in-scope mappable cells | Where the value is shown |
|---|---:|---:|---:|---|
| manufacturing COPY (Quantity) | 0/60 | 60/60 | 3636/3636 (100%) | complete annual revenue detail |
| manufacturing AGGREGATE (Gross inventory) | 1/57 | 1/57 | 3/93 (3.2%) | raw-material cost support |
| manufacturing ARITHMETIC (Total) | 7/60 | 60/60 | 3092/3092 (100%) | journal entry population (and AR aging for open invoices) |
| staffing COPY (Bill rate) | 0/60 | 48/60 | 2487/3445 (72.2%) | only sibling time rows of the same invoice; 0% in another document |
| staffing AGGREGATE (Hours) | 60/60 | 60/60 | 2087/2087 (100%) | billing-reconciliation sheet and revenue detail |
| staffing ARITHMETIC (Total, degenerate) | 11/60 | 60/60 | not computed | journal entries, billing reconciliation |

INFERENCE: the PRIMARY manufacturing rows read 0% only because the first six invoices are prior-year ones that the revenue detail does not list; the in-scope columns show the realistic redundancy. In an open binder the invoice quantity, the invoice total and the staffing hours are shown directly on another document almost every time.

### 5.2 Generation failures (CR-07)

VERIFIED (`GENERATION_LOG.csv`, `STOCK_FAILURE_STAFFING_7100101.txt`): 54 distinct (industry, seed) generations attempted (20 DEV, 8 in tests, 5 example, 21 CONFIRM including the replacement), 2 failed: manufacturing 7,100,024 (CONFIRM) and staffing 7,100,101 (examples). That is 1 of 27 per industry, 3.7%. Both fail inside the stock generator with the same validation request (`DOC-AR-CONFIRMATION-1`, `ar_confirmed_balance_1`) and were reproduced with independent stock runs. They were not retried, patched or silently replaced; replacements are the next unused seeds (7,100,030 and 7,100,102). INFERENCE: a rate near 4% from 54 attempts is only a rough input for the Part E yield calculation.

### 5.3 R3-02 claims checked against the pinned generator and `src/d4`

The panel note `handoff_spike/plans/panel_r3_02_study2_architect.md` points into the code. Checked this session, all VERIFIED against `_upstream/fab` at `fc8a5cc` and `src/d4`:

Found **wrong or unusable**:
1. Gold source (c), materiality as ARITHMETIC gold (`planning_inputs.py` L47-48). The lines are right, but the note says "round(benchmark x 0.01)"; the code rounds UP to the next 100 or 1,000 (`_rounded_materiality`, L25-27). More important, the delivered planning file has no cell map and no line map (its JSON twin is deleted from the delivered binder), so lineage cannot supply exact gold from it (`LINEAGE_INVENTORY_DEV.csv`).
2. Gold source (b), AR "Gross AR subledger" as an AGGREGATE (`foundational_receivables.py` L26-35). The pointer is right, but the total sums every AR aging row (48 sheet rows in one binder) and those rows have no cell map, so it does not fit the cap of six operands.
3. Line numbers off: the stage tuple in `fsm.py` starts at L38 (note: L44); `context['D'] = index.payload` in `eir.py` is L65 (note: L63-64); `pipelines.py` is `src/d4/baselines/pipelines.py`.
4. The list of renderers without lineage is incomplete: 24 delivered file paths have neither a cell map nor a line map (`COVERAGE.md`).

Found **correct**: `fsm.py` L73 and L110-116 (removal of `sampled_world/` and `validation/`; it also deletes the planning-inputs JSON, which the note omits); `models.py` L7; the re-roll rule in `construct.py` and the non-collision of the seed ranges (`seeds.py` proves it); `materialize.py` L316/326/343; the AP-03 mapping of only "AP Record ID" and "Invoice Amount" (`ap.py` L428-436); the four `"cell_map": []` renderers; the removal of the auditor adjustment layer (`projection/__init__.py` L153-163 area); `checker.py` L99-112 (lexical label binding); the DEV-only guards (`eir.py` L41-42, `pipelines.py` L15-16, `cli/bundle.py` L101); `params.yaml` `max_model_calls_per_run: 200`; HTTP 408 is fatal in `client.py` (status other than 429 or 5xx raises); the generator emits no PDF; formula cells have no cached value (8 found in two binders, none used by any template).

Not tested: that stage 6 "passes vacuously" on an edited world (INFERENCE only).

### 5.4 Other findings that R3-02 did not anticipate

- VERIFIED: the displayed invoice row obeys Total = Quantity x Price (to cents), so masking only the target leaves it recoverable from its own row; this is why CR-01 masks every non-operand number on key-sharing rows (`COVERAGE.md` builder block).
- VERIFIED: the FY2025 register lists prior-year and next-year invoices, which have no displayed operand records in several documents.
- VERIFIED: staffing ARITHMETIC is degenerate for every kept cell.
- VERIFIED: some displayed text cells embed numbers (partial-shipment notes), which made 34 CR-06/CONFIRM manufacturing COPY packs AMBIGUOUS for the solver.

## 6. Integrity

- Pai's Part A and Part B result files are unchanged (VERIFIED: `test_scope_selection.py` compares them byte for byte with `3023c53`: `PART_A_RESULT.md`, `WORLD_MANIFEST_DEV.csv`, `LINEAGE_INVENTORY_DEV.csv`, and the main text of `COVERAGE.md`; `COVERAGE.md` has one clearly marked block appended by the builder, accepted by the owner).
- The builder changed `gen_keep.py` (seed guard), `part_a.py` (`--manifest`) and `exact_answers.py` (`--out-dir`) after Pai's work. All changes keep default behaviour. **Re-verified on the final code (commit `f4a6b7c`; nothing in `src/` or `tests/` changed afterwards):** `tests/spike/test_gen_keep.py` 7 passed in 184.7 s (`PYTEST_C2_gen_keep.txt`: stock-versus-wrapper equivalence for 3 seeds x 2 industries, same-seed repeatability, refusal to overwrite); `tests/spike/test_exact_answers.py` 1 passed in 14.5 s (`PYTEST_C2_exact_answers.txt`: all 20 DEV binders, exact mapped targets, at least 30 cells per family); `tests/spike` 91 passed in 334 s (`PYTEST_C2_full_spike.txt`, including the frozen solver's own tests). Commit of the saved outputs: `00542c1`.
- Not re-verified: Pai's original binders and timings (they are not on this machine); equality with Pai's hashes was shown by regenerating the 20 DEV binders here (`235dda4`), and every hash column matched.
- `src/d4` is byte-identical to the W0 snapshot (VERIFIED: `SRC_D4_VERIFY_C2.txt`, `git diff 3023c53 HEAD -- src/d4` empty). The solver file hash is unchanged (`dbf1c88b...`).
- The held-out range 7,100,200 to 7,100,299 and the Study 2 and Study 3 ranges were never generated (VERIFIED: `FAB_SEEDS_CHECK_DEV.json`: 44 generated binders, all in the DEV range; `gen_keep` refuses other ranges).
- Python and package versions of this machine are in `W0_RECEIPTS.json` (CPython 3.12.13, uv 0.11.20, 97 packages). For Pai's machine they are "not recorded by Pai: requested".

## 7. Credit and authorship

Pai wrote Parts A and B (`e083f11`, `3023c53`). Everything from `9bf73c2` on was done by AI agents in one session: the builder (Claude Sonnet 5.5), the independent solver writer (Claude Sonnet 5.5, commit `2817d50`, `SOLVER_PROVENANCE.md`) and the coordinator (Claude Opus 5.5). VERIFIED: git's author field shows the repository owner's name on those commits because they were made through the owner's git configuration; each message carries a `Co-Authored-By` line naming the model.

## 8. Open risks

1. **Same-family authorship** (VERIFIED provenance; INFERENCE on the effect): the builder, the solver writer and the coordinator are all Claude models. The solver saw only the brief and 12 example packs, so its independence rests on what it was shown, not on a different author. The 150-item human audit is the non-AI check; it has not been done.
2. **The label depends on the selection rule**, not only on the generator: the same data give NARROW (original rule) and PASS (CR-06). The owner chose the original rule.
3. **The packs are easy by construction** (INFERENCE): each contains exactly the operand records, so a program that matches labels succeeds. No real preparer model was run; that is Study 2 territory.
4. **Open-binder redundancy** (section 5.1) is a design problem for studies that give a model the whole binder.
5. **Small samples**: the CONFIRM pool has 10 binders per industry; the failure rate comes from 54 attempts.
6. **Text cells with embedded numbers** can make a pack ambiguous; the profile that includes the shipment support-reference text was not changed after the results were seen.
7. **Determinism evidence is Windows-only** as far as known (INFERENCE: Pai's operating system is not recorded); the raw file-map hash contains backslashes, so a normalised hash is also recorded.

## 9. What was NOT done

- Part D (checkers v1.5 and v2, 200 DEV cases, freeze, held-out run): handed to Pai (`README_PAI.md`, last section).
- Part E (seconds per binder protocol, yield and binder needs, the 100-pack trial package with a dry run): not started.
- W6 (one command that rebuilds everything, run twice with equal hashes; the final spike report `SPIKE_P_GEN_1_REPORT.md`; the whole-repository manifest): not done. `MANIFEST_PHASE_C.sha256` covers only the committed `build/spike`, `src/d4s2` and `tests/spike` files at the end of Phase C.
- The human audit of the 150 items; whole-repository `pytest` in a separate environment (ruling CR-05); pushing the branch (the coordinator checks and pushes).

## 10. Rebuild commands (git-ignored data is regenerated locally)

See the last section of `handoff_spike/README_PAI.md`. In short: `uv sync --frozen --python 3.12` in `_upstream/fab`; `PYTHONUTF8=1`, `PYTHONPATH=src`; `python -m d4s2.part_a --manifest <new file>`; `python -m d4s2.exact_answers --out-dir <dir>`; `python -m d4s2.pack_run [--selection cr06]`; `python -m d4s2.solver_displayed --packs <dir> --out <file>`; `python -m d4s2.audit`; `python -m d4s2.human_audit`; `python -m d4s2.pack_stats`.
