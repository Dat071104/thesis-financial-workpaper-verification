# Part D: frozen checker comparison

## Protocol and freeze

- DEV development used the CR-06 fiscal-year selection: 1,656 deterministic cases from 237 COPY or AGGREGATE packs in both industries. The case set includes real target support, real operand support, wrong account, wrong period, wrong column, nearby number, far label, and a single input passed off as a computation. See `CHECKER_DEV.md` and `CHECKER_DEV.json` for all DEV counts.
- The v1 checker is the unchanged Study 1 file. v1.5 binds a copied VALUE to the cited row's key, fiscal-year date, displayed column, and exact numeric value. v2 adds COMPUTED sums: every eligible displayed operand must be cited once, be bound, appear once in the expression, and recompute to the claim. A bare operand fails.
- Checker and assay code were frozen in `ca72f50fa3a3d97dab8723ab62536725fad0342d`. The timestamp and SHA-256 hashes are committed in `CHECKER_FREEZE.json` at `e12cc83f5597d8369610c8c86260e60cbbd59504`. Freeze verification passed before any held-out generation. No checker or assay source file was changed after the held-out run.
- The held-out range was used once, after the freeze. Ten successful binders, five per industry, produced 752 cases from 109 COPY or AGGREGATE packs. Full case inputs and decisions remain locally under `spike_out/checker/heldout/scored/`; the committed `CHECKER_HELDOUT.json` records their hashes. The seed and retained-world hashes are in `WORLD_MANIFEST_CHECKER_HELDOUT.csv`.

## Held-out results

| Checker | Wrong cases accepted | False-support rate | Genuine cases rejected | False-reject rate |
|---|---:|---:|---:|---:|
| v1 | 376 / 594 | 63.3% | 0 / 158 | 0.0% |
| v1.5 | 0 / 594 | 0.0% | 49 / 158 | 31.0% |
| v2 | 0 / 594 | 0.0% | 0 / 158 | 0.0% |

The by-type counts and denominators are in `CHECKER_HELDOUT.md`. v1 accepted all 109 wrong-column, 109 nearby-number, 109 far-label, and 49 single-input cases; it rejected all 109 wrong-account and 109 wrong-period cases. All 49 v1.5 false rejects are genuine COMPUTED target cases; v1.5 supports copied VALUE claims only. The v2 improvement over v1.5 on this suite is confined to those COMPUTED cases. No pass threshold was applied.

## Generator outcomes

The first two failed reserved seeds were excluded without a retry under the same seed. FAB's `VALIDATE_PBCS` stage failed on `DOC-AR-CONFIRMATION-1 / ar_confirmed_balance_1` for manufacturing 7,100,202 and staffing services 7,100,207. The next unused seeds, 7,100,205 and 7,100,211, supplied the fifth successful binder for each industry. All 12 attempts and replacements are in `GENERATION_LOG_CHECKER_HELDOUT.csv`. The failed output folders and their `state.json` files remain local. Successful seeds were manufacturing 7,100,200, 201, 203, 204, 205 and staffing services 7,100,206, 208, 209, 210, 211. No Study 2 or Study 3 seed was generated.

## Interpretation and limits

These are constructed checks on eight-record synthetic FAB packs, not a real-world error rate. The checker adapter gives v1 a stable synthetic address for each displayed field and row context made from the displayed fields; it does not compare native workbook coordinates. The `nearby_number` case adds an adjacent field to a displayed record. The `far_label` case puts the target key in distant title context around a distractor row. In `wrong_account` and `wrong_period`, the claim changes while source period context stays fixed. The case dictionary also carries scoring metadata (`truth` and `case_type`); the frozen checker implementations do not read either field.

The private gold store identifies genuine operands for case construction only. Checker decisions use displayed pack records and claims; they do not read the hidden world or gold value. This assay covers COPY and sum AGGREGATE. ARITHMETIC is outside the frozen v2 contract. The held-out suite contains 109 real target-support cases and 49 real operand-support cases, alongside 594 wrong cases.
