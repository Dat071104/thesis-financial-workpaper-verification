# Part D checker report, run 2 (held-out)

Date: 25 Nov 2026. Protocol: `build/spike/PART_D_LOCK.md` (SHA-256 `33a189f15e0ab1f691f196662d71f59fb2b7b2a0e78eaa03c10899e9f048915f`). Gate R1 passed 25 Nov. Frozen code `fc6286d` (`CHECKER_FREEZE_R2.json`). Script: `src/d4s2/case_heldout_r2.py --heldout`, run once. All tables below are copied by script from `build/spike/part_d_heldout_r2/`; nothing is typed by hand. Artifacts: `_handoff/PART_D_HELDOUT_R2_2026-11-25.zip` (SHA-256 in `PART_D_HELDOUT_R2_ZIP.sha256`).

## 1. What was run

- DEV rehearsal first (`PART_D_R2_REHEARSAL_RECEIPT.json`): the same pipeline on the 20 DEV binders reproduced `pack_funnel.csv`, `checker_table.csv` and `checker_table_by_family.csv` byte for byte, the 3,707 case IDs, and all 39 case/decision shard hashes.
- Held-out: one shared seed counter from 7,100,230. 12 generation attempts used seeds 7100230-7100241; 10 binders generated, 2 failures (FAB PBC validation, staffing-services seeds 7100235, 7100237). Failed seeds are consumed, not reused. Seeds 7,100,242–259 were never generated.
- 1,780 cases, 7,120 checker decisions (v1, v1.5, v2, v2.1). Exclusions: UNMAPPED 60 (no builder or masking exclusion).

## 2. Pack funnel

| Selection | Industry | Family | Tag | Solver class | Packs |
|---|---|---|---|---|---:|
| cr06 | manufacturing | AGGREGATE | — | SOLVED_MATCH | 25 |
| cr06 | manufacturing | ARITHMETIC | — | SOLVED_MATCH | 24 |
| cr06 | manufacturing | ARITHMETIC | ARITHMETIC_DEGENERATE | SOLVED_MATCH | 6 |
| cr06 | manufacturing | COPY | — | AMBIGUOUS | 8 |
| cr06 | manufacturing | COPY | — | SOLVED_MATCH | 22 |
| cr06 | staffing_services | AGGREGATE | — | SOLVED_MATCH | 30 |
| cr06 | staffing_services | ARITHMETIC | ARITHMETIC_DEGENERATE | SOLVED_MATCH | 30 |
| cr06 | staffing_services | COPY | — | SOLVED_MATCH | 30 |
| original | manufacturing | AGGREGATE | — | SOLVED_MATCH | 25 |
| original | manufacturing | COPY | — | SOLVED_MATCH | 30 |
| original | staffing_services | AGGREGATE | — | SOLVED_MATCH | 30 |
| original | staffing_services | ARITHMETIC | ARITHMETIC_DEGENERATE | SOLVED_MATCH | 30 |

Cells selected but not built:

| Selection | Industry | Family | Status | Reason | Cells |
|---|---|---|---|---|---:|
| original | manufacturing | ARITHMETIC | UNMAPPED | NO_OPERAND_RECORD | 30 |
| original | staffing_services | COPY | UNMAPPED | NO_OPERAND_RECORD | 30 |

ARITHMETIC_DEGENERATE packs are counted but generate no cases. AMBIGUOUS packs generate no cases.

## 3. Primary result: checker × case type matrix

Errors are false accepts for decoy cases and false rejects for genuine cases. `sibling_account` is left out (diagnostic only). Not supported (no rate, no denominator): v1.5 × COMPUTED, v2 × ARITHMETIC × COMPUTED, v2.1 × VALUE × ARITHMETIC. Cell = errors / cases (rate). Full matrix with accepted/rejected counts and the per-family split: `headline_matrix.csv`, `headline_matrix_by_family.csv`.

**cr06 · VALUE**

| Case type | Truth | v1 | v1.5 | v2 | v2.1 |
|---|---|---:|---:|---:|---:|
| `real_support` | genuine | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) |
| `real_operand` | genuine | 0/79 (0%) | 0/79 (0%) | 0/79 (0%) | 0/55 (0%) |
| `wrong_account` | decoy | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) |
| `wrong_period` | decoy | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) |
| `wrong_column` | decoy | 52/52 (100%) | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) |
| `nearby_number` | decoy | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) |
| `far_label` | decoy | 52/52 (100%) | 0/52 (0%) | 0/52 (0%) | 0/52 (0%) |

**cr06 · COMPUTED**

| Case type | Truth | v1 | v1.5 | v2 | v2.1 |
|---|---|---:|---:|---:|---:|
| `real_support` | genuine | 0/79 (0%) | n/s | 0/55 (0%) | 0/79 (0%) |
| `real_operand` | genuine | — | n/s | — | — |
| `wrong_account` | decoy | 0/79 (0%) | n/s | 0/55 (0%) | 0/79 (0%) |
| `wrong_period` | decoy | 0/79 (0%) | n/s | 0/55 (0%) | 0/79 (0%) |
| `wrong_column` | decoy | 79/79 (100%) | n/s | 0/55 (0%) | 0/79 (0%) |
| `nearby_number` | decoy | 0/79 (0%) | n/s | 0/55 (0%) | 0/79 (0%) |
| `far_label` | decoy | 79/79 (100%) | n/s | 0/55 (0%) | 0/79 (0%) |
| `single_input` | decoy | 79/79 (100%) | n/s | 0/55 (0%) | 0/79 (0%) |

**original · VALUE**

| Case type | Truth | v1 | v1.5 | v2 | v2.1 |
|---|---|---:|---:|---:|---:|
| `real_support` | genuine | 0/30 (0%) | 30/30 (100%) | 30/30 (100%) | 30/30 (100%) |
| `real_operand` | genuine | 0/55 (0%) | 0/55 (0%) | 0/55 (0%) | 0/55 (0%) |
| `wrong_account` | decoy | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) |
| `wrong_period` | decoy | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) |
| `wrong_column` | decoy | 30/30 (100%) | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) |
| `nearby_number` | decoy | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) |
| `far_label` | decoy | 30/30 (100%) | 0/30 (0%) | 0/30 (0%) | 0/30 (0%) |

**original · COMPUTED**

| Case type | Truth | v1 | v1.5 | v2 | v2.1 |
|---|---|---:|---:|---:|---:|
| `real_support` | genuine | 0/55 (0%) | n/s | 0/55 (0%) | 0/55 (0%) |
| `real_operand` | genuine | — | n/s | — | — |
| `wrong_account` | decoy | 0/55 (0%) | n/s | 0/55 (0%) | 0/55 (0%) |
| `wrong_period` | decoy | 0/55 (0%) | n/s | 0/55 (0%) | 0/55 (0%) |
| `wrong_column` | decoy | 55/55 (100%) | n/s | 0/55 (0%) | 0/55 (0%) |
| `nearby_number` | decoy | 0/55 (0%) | n/s | 0/55 (0%) | 0/55 (0%) |
| `far_label` | decoy | 55/55 (100%) | n/s | 0/55 (0%) | 0/55 (0%) |
| `single_input` | decoy | 55/55 (100%) | n/s | 0/55 (0%) | 0/55 (0%) |

## 4. Aggregates (mix-dependent)

False rejects per genuine case and false accepts per decoy case, supported cells only. **These rates depend on the constructed case-type mix**: changing the proportions changes the rate with the checker unchanged. Read section 3 first.

| View | Checker | Selection | Evidence | False rejects | False accepts |
|---|---|---|---|---:|---:|
| headline | v1 | cr06 | VALUE | 0/131 (0.00%) | 104/260 (40.00%) |
| headline | v1 | cr06 | COMPUTED | 0/79 (0.00%) | 237/474 (50.00%) |
| headline | v1 | original | VALUE | 0/85 (0.00%) | 60/150 (40.00%) |
| headline | v1 | original | COMPUTED | 0/55 (0.00%) | 165/330 (50.00%) |
| headline | v1.5 | cr06 | VALUE | 0/131 (0.00%) | 0/260 (0.00%) |
| headline | v1.5 | cr06 | COMPUTED | n/s | n/s |
| headline | v1.5 | original | VALUE | 30/85 (35.29%) | 0/150 (0.00%) |
| headline | v1.5 | original | COMPUTED | n/s | n/s |
| headline | v2 | cr06 | VALUE | 0/131 (0.00%) | 0/260 (0.00%) |
| headline | v2 | cr06 | COMPUTED | 0/55 (0.00%) | 0/330 (0.00%) |
| headline | v2 | original | VALUE | 30/85 (35.29%) | 0/150 (0.00%) |
| headline | v2 | original | COMPUTED | 0/55 (0.00%) | 0/330 (0.00%) |
| headline | v2.1 | cr06 | VALUE | 0/107 (0.00%) | 0/260 (0.00%) |
| headline | v2.1 | cr06 | COMPUTED | 0/79 (0.00%) | 0/474 (0.00%) |
| headline | v2.1 | original | VALUE | 30/85 (35.29%) | 0/150 (0.00%) |
| headline | v2.1 | original | COMPUTED | 0/55 (0.00%) | 0/330 (0.00%) |
| diagnostic_with_sibling_account | v1 | cr06 | VALUE | 0/131 (0.00%) | 156/312 (50.00%) |
| diagnostic_with_sibling_account | v1 | cr06 | COMPUTED | 0/79 (0.00%) | 316/553 (57.14%) |
| diagnostic_with_sibling_account | v1 | original | VALUE | 0/85 (0.00%) | 90/180 (50.00%) |
| diagnostic_with_sibling_account | v1 | original | COMPUTED | 0/55 (0.00%) | 220/385 (57.14%) |
| diagnostic_with_sibling_account | v1.5 | cr06 | VALUE | 0/131 (0.00%) | 52/312 (16.67%) |
| diagnostic_with_sibling_account | v1.5 | cr06 | COMPUTED | n/s | n/s |
| diagnostic_with_sibling_account | v1.5 | original | VALUE | 30/85 (35.29%) | 0/180 (0.00%) |
| diagnostic_with_sibling_account | v1.5 | original | COMPUTED | n/s | n/s |
| diagnostic_with_sibling_account | v2 | cr06 | VALUE | 0/131 (0.00%) | 52/312 (16.67%) |
| diagnostic_with_sibling_account | v2 | cr06 | COMPUTED | 0/55 (0.00%) | 55/385 (14.29%) |
| diagnostic_with_sibling_account | v2 | original | VALUE | 30/85 (35.29%) | 0/180 (0.00%) |
| diagnostic_with_sibling_account | v2 | original | COMPUTED | 0/55 (0.00%) | 55/385 (14.29%) |
| diagnostic_with_sibling_account | v2.1 | cr06 | VALUE | 0/107 (0.00%) | 0/312 (0.00%) |
| diagnostic_with_sibling_account | v2.1 | cr06 | COMPUTED | 0/79 (0.00%) | 0/553 (0.00%) |
| diagnostic_with_sibling_account | v2.1 | original | VALUE | 30/85 (35.29%) | 0/180 (0.00%) |
| diagnostic_with_sibling_account | v2.1 | original | COMPUTED | 0/55 (0.00%) | 0/385 (0.00%) |

`diagnostic_with_sibling_account` is not a headline result.

## 5. Findings

1. **Held-out replicates DEV exactly.** Every one of the 384 cells of the per-family headline matrix has the same status and the same error rate as the DEV rehearsal. Every scored cell is 0% or 100%, as on DEV, so each checker's behaviour on each case type is deterministic on these constructions.
2. **v1 accepts three decoy types every time:** `wrong_column`, `far_label` and (COMPUTED) `single_input`, 100% of cases in both selections. It accepts every genuine case and rejects `wrong_account`, `wrong_period` and `nearby_number`.
3. **v1.5, v2 and v2.1 accept no headline decoy** in any supported cell (0 false accepts in both selections).
4. **The only headline false rejects are `original` × VALUE × `real_support`** (manufacturing COPY, 30/30 for v1.5, v2 and v2.1). These cells exist only in the original selection: it keeps invoices dated before the register's fiscal year (for example an invoice dated 2024-11-17 in a register for the year ended 31 Dec 2025), and checkers that bind the claim to the fiscal period reject them. This is the limitation the lock pre-registered (tables rule 7); under CR-06 the same checkers have no false rejects.
5. **`sibling_account` (diagnostic only):** v1 accepts all of them; v1.5 and v2 accept the VALUE ones in CR-06 and v2 also the COMPUTED ones; v2.1 rejects all. This tests the optional account-label interface, not FAB evidence, and is not a headline result.

Counterexamples (up to ten per checker, deterministic order) are in `counterexamples.csv` (raw) and `headline_counterexamples.csv` (supported headline cells only).

## 6. Run 1

Run 1 (`spike-p-gen-1-run1` at `1576a8c`, seeds 7,100,200–211) is superseded by this run. Its seeds were not regenerated and its counts are not part of any run-2 denominator.

## 7. Limitations

- Rates describe constructed synthetic cases on FAB binders with self-built decoys. They are not error rates on external audit work.
- Aggregates in section 4 depend on the case-type mix; the matrix in section 3 is the result.
- The two selections share cells, so their rows are not independent samples.
- In `wrong_column`, the two columns are separately addressable even when a synthetic Control amount cell supplies the equal-valued alternative.
- 10 binders (5 per industry); 60 selected original-scope cells were unmapped (`NO_OPERAND_RECORD`) and are reported, not replaced.
- No code or protocol was changed after the held-out results were seen.
