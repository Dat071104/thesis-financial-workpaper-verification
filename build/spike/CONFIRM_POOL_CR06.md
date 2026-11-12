# P-GEN-1: CR-06 confirmation on untouched binders (CONFIRM pool, counts only)

The CONFIRM pool is DEV-range binders that had not been generated or inspected when CR-06 was adopted: seeds 7,100,020 upward, ten per industry, with CR-07 replacements. It is confirmation only and is not added to the 20 DEV binders. CR-06 is a SECONDARY sensitivity analysis: the original Part B selection is primary and alone determines the Phase C label, so this verdict says only whether the scope rule behaved on untouched binders.

## Pre-declared criterion and verdict

Written in `DEVIATIONS.md` before the binders were generated: CR-06 is confirmed only if, among ALL in-scope structurally eligible cells of the CONFIRM pool, there are 0 value mismatches and 0 display failures.

- In-scope value mismatches (`OPERAND_VALUE_MISMATCH`, `OPERAND_COUNT_MISMATCH`): **0**
- In-scope exactness failures (formula, cell map or delivered cell differs from the world value): **0**
- In-scope display failures (any `BUILDER_UNMAPPED` reason): **0**
- Exactness failures over all eligible cells, in or out of scope: 0
- **Verdict: CONFIRMED**

## Generation outcomes in the CONFIRM pool (CR-07)

- manufacturing seed 7100024 FAILED, not retried, replaced by the next unused seed 7100030: ValueError: PBC validation failed: [{'request_id': 'DOC-AR-CONFIRMATION-1', 'field': 'ar_confirmed_balance_1', 'line': 18, 'expected': '$92,018.61', 'actual': 'Balance                                                             $45,151.90'}]

Failure rate over all distinct (industry, seed) generations attempted so far (DEV, tests, examples, CONFIRM):

| Industry | Failed | Attempted | Rate |
|---|---:|---:|---:|
| manufacturing | 1 | 27 | 3.7% |
| staffing_services | 1 | 27 | 3.7% |

## Display check and exactness over the whole CONFIRM pool

Counts only. Part B's kept set is unchanged by this analysis. All structurally eligible cells (per-binder cap lifted) are run through the display check used for the packs (CR-03) and split by the CR-06 fiscal-year scope. "Mappable" means the declared operands are displayed under the numeric rule; the degenerate ARITHMETIC tag follows CR-04. Exactness compares formula, generator cell map and delivered cell with the world value (exact `Decimal` equality).

Binders: 20.

| Industry | Family | Eligible | In scope (CR-06) | Out of scope | In scope: mappable | In scope: mappable, not degenerate | In scope: unmapped | In scope: NO_OPERAND_RECORD | In scope: VALUE or COUNT mismatch | In scope: exactness failures | Cells kept under CR-06 | In-scope mappable-not-degenerate per binder (mean / min / max) | Binders with < 6 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| manufacturing | AGGREGATE | 73 | 73 | 0 | 73 | 73 | 0 | 0 | 0 | 0 | 38 | 7.3 / 1 / 20 | 5 |
| manufacturing | ARITHMETIC | 3991 | 3656 | 335 | 3656 | 3088 | 0 | 0 | 0 | 0 | 60 | 308.8 / 276 / 354 | 0 |
| manufacturing | COPY | 3991 | 3656 | 335 | 3656 | 3656 | 0 | 0 | 0 | 0 | 60 | 365.6 / 325 / 404 | 0 |
| staffing_services | AGGREGATE | 2608 | 2608 | 0 | 2608 | 2608 | 0 | 0 | 0 | 0 | 60 | 260.8 / 219 / 322 | 0 |
| staffing_services | ARITHMETIC | 3790 | 3465 | 325 | 3465 | 0 | 0 | 0 | 0 | 0 | 60 | 0 / 0 / 0 | 10 |
| staffing_services | COPY | 3790 | 3465 | 325 | 3465 | 3465 | 0 | 0 | 0 | 0 | 60 | 346.5 / 297 / 415 | 0 |

Out-of-scope cells (invoice date outside the audited fiscal year), for contrast:

| Industry | Family | Out of scope | Out of scope: mappable | Out of scope: unmapped | of which NO_OPERAND_RECORD |
|---|---|---:|---:|---:|---:|
| manufacturing | ARITHMETIC | 335 | 0 | 335 | 335 |
| manufacturing | COPY | 335 | 335 | 0 | 0 |
| staffing_services | ARITHMETIC | 325 | 325 | 0 | 0 |
| staffing_services | COPY | 325 | 0 | 325 | 325 |

Shortcut rate (CR-02 definition, see `PACK_FUNNEL_DEV.md`) over the mappable, not degenerate cells of the whole eligible pool:

| Industry | Family | Scope | Cells scanned | Shortcut: other record | rate | of which in a different document or sheet | rate |
|---|---|---|---:|---:|---:|---:|---:|
| manufacturing | AGGREGATE | in scope | 73 | 2 | 2.7% | 2 | 2.7% |
| manufacturing | AGGREGATE | all | 73 | 2 | 2.7% | 2 | 2.7% |
| manufacturing | ARITHMETIC | in scope | 3088 | 3088 | 100.0% | 3088 | 100.0% |
| manufacturing | ARITHMETIC | all | 3088 | 3088 | 100.0% | 3088 | 100.0% |
| manufacturing | COPY | in scope | 3656 | 3656 | 100.0% | 3656 | 100.0% |
| manufacturing | COPY | all | 3991 | 3656 | 91.6% | 3656 | 91.6% |
| staffing_services | AGGREGATE | in scope | 2608 | 2608 | 100.0% | 2608 | 100.0% |
| staffing_services | AGGREGATE | all | 2608 | 2608 | 100.0% | 2608 | 100.0% |
| staffing_services | COPY | in scope | 3465 | 3074 | 88.7% | 3 | 0.1% |
| staffing_services | COPY | all | 3465 | 3074 | 88.7% | 3 | 0.1% |


## CR-06 kept cells on the CONFIRM pool (unchanged C1 builder)

First six eligible cells inside the audited fiscal year per family per binder.

### Funnel

| Industry | Family | CR-06 kept | Packs built | of which ARITHMETIC_DEGENERATE | Built and counting toward the bar | BUILDER_UNMAPPED | NO_OPERAND_RECORD | OPERAND_VALUE_MISMATCH | OPERAND_COUNT_MISMATCH | TARGET_ROW_UNREADABLE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 38 | 38 | 0 | 38 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 60 | 60 | 10 | 50 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | COPY | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 60 | 60 | 60 | 0 | 0 | 0 | 0 | 0 | 0 |
| **all** | | 338 | 338 | 70 | 268 | 0 | | | | |

### Shortcut rate (CR-02): another delivered record with the same key shows the gold value exactly

Scanned: every worksheet of every `.xlsx` file in the delivered binder. A record is a worksheet row holding the key (invoice number or SKU) in a text cell and the gold value in a numeric cell (exact `Decimal` equality). "Other" excludes the target row and the declared operand records; "incl. operand records" excludes only the target row (so it also counts masked cells in operand records, for example Invoice Total in the revenue-detail row). "Different document or sheet" excludes sibling rows of the same operand document (for example other time rows of the same invoice). This is a finding about the redundancy of the delivered binder, not something the pack builder fixes.

| Industry | Family | Kept cells scanned | Shortcut: other record | rate | of which in a different document or sheet | rate | Shortcut: incl. operand records | rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |
| manufacturing | AGGREGATE | 38 | 0 | 0.0% | 0 | 0.0% | 0 | 0.0% |
| manufacturing | ARITHMETIC | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |
| staffing_services | COPY | 60 | 52 | 86.7% | 0 | 0.0% | 60 | 100.0% |
| staffing_services | AGGREGATE | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |
| staffing_services | ARITHMETIC | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |

Where the "other record" shortcuts are (document | sheet, number of kept cells with a hit there):

- manufacturing COPY: pbc_package/revenue/Complete annual revenue detail.xlsx | Annual Revenue Detail (60); pbc_package/inventory/Shipping and receiving cutoff.xlsx | Cutoff Population (1); pbc_package/documents/Complete Journal Entry Population.xlsx | Complete Journal Entry (1)
- manufacturing ARITHMETIC: pbc_package/documents/Complete Journal Entry Population.xlsx | Complete Journal Entry (60)
- staffing_services COPY: pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx | Approved Assignment Time (52)
- staffing_services AGGREGATE: pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx | Billing Reconciliation (60); pbc_package/revenue/Complete annual revenue detail.xlsx | Complete annual revenue detail (60)
- staffing_services ARITHMETIC: pbc_package/documents/Complete Journal Entry Population.xlsx | Complete Journal Entry (60); pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx | Billing Reconciliation (60)

Cells that could not be scanned (target row unreadable): 0.

### Pack composition and caveats

| Industry | Family | True records per pack (count of packs) | Packs with several same-key operand rows (COPY) | Formula cells shown | of which operand cells | Operands via rounded display |
|---|---|---|---:|---:|---:|---:|
| manufacturing | COPY | 1: 60 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 2: 34, 3: 2, 4: 1, 5: 1 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 2: 60 | 0 | 0 | 0 | 0 |
| staffing_services | COPY | 1: 60 | 52 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 2: 14, 3: 15, 4: 17, 5: 8, 6: 6 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 2: 60 | 0 | 0 | 0 | 0 |

## Contrast: Part B's original rule applied to the CONFIRM binders

First six eligible cells by invoice number or SKU, with no scope rule.

### Funnel

| Industry | Family | Original kept | Packs built | of which ARITHMETIC_DEGENERATE | Built and counting toward the bar | BUILDER_UNMAPPED | NO_OPERAND_RECORD | OPERAND_VALUE_MISMATCH | OPERAND_COUNT_MISMATCH | TARGET_ROW_UNREADABLE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 38 | 38 | 0 | 38 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 60 | 0 | 0 | 0 | 60 | 60 | 0 | 0 | 0 |
| staffing_services | COPY | 60 | 0 | 0 | 0 | 60 | 60 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 60 | 60 | 60 | 0 | 0 | 0 | 0 | 0 | 0 |
| **all** | | 338 | 218 | 60 | 158 | 120 | | | | |

### Shortcut rate (CR-02): another delivered record with the same key shows the gold value exactly

Scanned: every worksheet of every `.xlsx` file in the delivered binder. A record is a worksheet row holding the key (invoice number or SKU) in a text cell and the gold value in a numeric cell (exact `Decimal` equality). "Other" excludes the target row and the declared operand records; "incl. operand records" excludes only the target row (so it also counts masked cells in operand records, for example Invoice Total in the revenue-detail row). "Different document or sheet" excludes sibling rows of the same operand document (for example other time rows of the same invoice). This is a finding about the redundancy of the delivered binder, not something the pack builder fixes.

| Industry | Family | Kept cells scanned | Shortcut: other record | rate | of which in a different document or sheet | rate | Shortcut: incl. operand records | rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 0 | 0.0% | 0 | 0.0% | 60 | 100.0% |
| manufacturing | AGGREGATE | 38 | 0 | 0.0% | 0 | 0.0% | 0 | 0.0% |
| manufacturing | ARITHMETIC | 60 | 9 | 15.0% | 9 | 15.0% | 9 | 15.0% |
| staffing_services | COPY | 60 | 0 | 0.0% | 0 | 0.0% | 0 | 0.0% |
| staffing_services | AGGREGATE | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |
| staffing_services | ARITHMETIC | 60 | 8 | 13.3% | 8 | 13.3% | 60 | 100.0% |

Where the "other record" shortcuts are (document | sheet, number of kept cells with a hit there):

- manufacturing ARITHMETIC: pbc_package/accounts_receivable/Detailed AR aging.xlsx | AR Aging Detail (9)
- staffing_services AGGREGATE: pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx | Billing Reconciliation (60); pbc_package/revenue/Complete annual revenue detail.xlsx | Complete annual revenue detail (60)
- staffing_services ARITHMETIC: pbc_package/accounts_receivable/Detailed AR aging.xlsx | AR Aging Detail (8)

Cells that could not be scanned (target row unreadable): 0.

### Pack composition and caveats

| Industry | Family | True records per pack (count of packs) | Packs with several same-key operand rows (COPY) | Formula cells shown | of which operand cells | Operands via rounded display |
|---|---|---|---:|---:|---:|---:|
| manufacturing | COPY | 1: 60 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 2: 34, 3: 2, 4: 1, 5: 1 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | - | 0 | 0 | 0 | 0 |
| staffing_services | COPY | - | 0 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 2: 14, 3: 15, 4: 17, 5: 8, 6: 6 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 2: 60 | 0 | 0 | 0 | 0 |
