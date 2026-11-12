# P-GEN-1 C1: pack funnels and shortcut rates (DEV, counts only)

Two funnels are kept. **A** is the original selection (Part B's first six eligible cells per family per binder). **B** is the CR-06 selection (first six eligible cells whose invoice date, or for inventory SKUs the register period, lies inside the audited fiscal year stated in the register's period label). CR-06 is a value-blind scope rule; it was adopted on the DEV binders after funnel A had shown that the first six invoices by number are prior-year invoices with no displayed operand records. By the owner's decision, A is the PRIMARY analysis and alone determines the Phase C outcome label; B is a SECONDARY sensitivity analysis (what would move the label up), and any PASS/NARROW difference between A and B rests on CR-06. The confirmation of CR-06 on untouched binders is in `CONFIRM_POOL_CR06.md`. `BUILDER_UNMAPPED` cells are counted by reason and never dropped silently; `ARITHMETIC_DEGENERATE` packs (all non-gross components zero) are built but do not count toward the family bar.

## A. Original selection (PRIMARY: alone determines the Phase C label)

Part B's kept cells, not widened, not replaced.

### Funnel

| Industry | Family | Part B kept | Packs built | of which ARITHMETIC_DEGENERATE | Built and counting toward the bar | BUILDER_UNMAPPED | NO_OPERAND_RECORD | OPERAND_VALUE_MISMATCH | OPERAND_COUNT_MISMATCH | TARGET_ROW_UNREADABLE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 57 | 57 | 0 | 57 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 60 | 0 | 0 | 0 | 60 | 60 | 0 | 0 | 0 |
| staffing_services | COPY | 60 | 0 | 0 | 0 | 60 | 60 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 60 | 60 | 60 | 0 | 0 | 0 | 0 | 0 | 0 |
| **all** | | 357 | 237 | 60 | 177 | 120 | | | | |

### Shortcut rate (CR-02): another delivered record with the same key shows the gold value exactly

Scanned: every worksheet of every `.xlsx` file in the delivered binder. A record is a worksheet row holding the key (invoice number or SKU) in a text cell and the gold value in a numeric cell (exact `Decimal` equality). "Other" excludes the target row and the declared operand records; "incl. operand records" excludes only the target row (so it also counts masked cells in operand records, for example Invoice Total in the revenue-detail row). "Different document or sheet" excludes sibling rows of the same operand document (for example other time rows of the same invoice). This is a finding about the redundancy of the delivered binder, not something the pack builder fixes.

| Industry | Family | Kept cells scanned | Shortcut: other record | rate | of which in a different document or sheet | rate | Shortcut: incl. operand records | rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 0 | 0.0% | 0 | 0.0% | 60 | 100.0% |
| manufacturing | AGGREGATE | 57 | 1 | 1.8% | 1 | 1.8% | 1 | 1.8% |
| manufacturing | ARITHMETIC | 60 | 7 | 11.7% | 7 | 11.7% | 7 | 11.7% |
| staffing_services | COPY | 60 | 0 | 0.0% | 0 | 0.0% | 0 | 0.0% |
| staffing_services | AGGREGATE | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |
| staffing_services | ARITHMETIC | 60 | 11 | 18.3% | 11 | 18.3% | 60 | 100.0% |

Where the "other record" shortcuts are (document | sheet, number of kept cells with a hit there):

- manufacturing AGGREGATE: pbc_package/inventory/Raw-material and purchased-component cost support.xlsx | Raw-material and (1)
- manufacturing ARITHMETIC: pbc_package/accounts_receivable/Detailed AR aging.xlsx | AR Aging Detail (7)
- staffing_services AGGREGATE: pbc_package/revenue/Complete annual revenue detail.xlsx | Complete annual revenue detail (60); pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx | Billing Reconciliation (60)
- staffing_services ARITHMETIC: pbc_package/accounts_receivable/Detailed AR aging.xlsx | AR Aging Detail (11)

Cells that could not be scanned (target row unreadable): 0.

### Pack composition and caveats

| Industry | Family | True records per pack (count of packs) | Packs with several same-key operand rows (COPY) | Formula cells shown | of which operand cells | Operands via rounded display |
|---|---|---|---:|---:|---:|---:|
| manufacturing | COPY | 1: 60 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 2: 53, 3: 2, 5: 1, 6: 1 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | - | 0 | 0 | 0 | 0 |
| staffing_services | COPY | - | 0 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 2: 11, 3: 14, 4: 15, 5: 13, 6: 7 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 2: 60 | 0 | 0 | 0 | 0 |

## B. CR-06 selection (SECONDARY sensitivity analysis only)

Same builder, same rules; only the eligibility of a target changed (first six eligible inside the audited fiscal year).

### Funnel

| Industry | Family | CR-06 kept | Packs built | of which ARITHMETIC_DEGENERATE | Built and counting toward the bar | BUILDER_UNMAPPED | NO_OPERAND_RECORD | OPERAND_VALUE_MISMATCH | OPERAND_COUNT_MISMATCH | TARGET_ROW_UNREADABLE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 57 | 57 | 0 | 57 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 60 | 60 | 12 | 48 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | COPY | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 60 | 60 | 60 | 0 | 0 | 0 | 0 | 0 | 0 |
| **all** | | 357 | 357 | 72 | 285 | 0 | | | | |

### Shortcut rate (CR-02): another delivered record with the same key shows the gold value exactly

Scanned: every worksheet of every `.xlsx` file in the delivered binder. A record is a worksheet row holding the key (invoice number or SKU) in a text cell and the gold value in a numeric cell (exact `Decimal` equality). "Other" excludes the target row and the declared operand records; "incl. operand records" excludes only the target row (so it also counts masked cells in operand records, for example Invoice Total in the revenue-detail row). "Different document or sheet" excludes sibling rows of the same operand document (for example other time rows of the same invoice). This is a finding about the redundancy of the delivered binder, not something the pack builder fixes.

| Industry | Family | Kept cells scanned | Shortcut: other record | rate | of which in a different document or sheet | rate | Shortcut: incl. operand records | rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |
| manufacturing | AGGREGATE | 57 | 1 | 1.8% | 1 | 1.8% | 1 | 1.8% |
| manufacturing | ARITHMETIC | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |
| staffing_services | COPY | 60 | 48 | 80.0% | 0 | 0.0% | 60 | 100.0% |
| staffing_services | AGGREGATE | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |
| staffing_services | ARITHMETIC | 60 | 60 | 100.0% | 60 | 100.0% | 60 | 100.0% |

Where the "other record" shortcuts are (document | sheet, number of kept cells with a hit there):

- manufacturing COPY: pbc_package/revenue/Complete annual revenue detail.xlsx | Annual Revenue Detail (60)
- manufacturing AGGREGATE: pbc_package/inventory/Raw-material and purchased-component cost support.xlsx | Raw-material and (1)
- manufacturing ARITHMETIC: pbc_package/documents/Complete Journal Entry Population.xlsx | Complete Journal Entry (60)
- staffing_services COPY: pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx | Approved Assignment Time (48)
- staffing_services AGGREGATE: pbc_package/revenue/Complete annual revenue detail.xlsx | Complete annual revenue detail (60); pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx | Billing Reconciliation (60)
- staffing_services ARITHMETIC: pbc_package/documents/Complete Journal Entry Population.xlsx | Complete Journal Entry (60); pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx | Billing Reconciliation (60)

Cells that could not be scanned (target row unreadable): 0.

### Pack composition and caveats

| Industry | Family | True records per pack (count of packs) | Packs with several same-key operand rows (COPY) | Formula cells shown | of which operand cells | Operands via rounded display |
|---|---|---|---:|---:|---:|---:|
| manufacturing | COPY | 1: 60 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 2: 53, 3: 2, 5: 1, 6: 1 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 2: 60 | 0 | 0 | 0 | 0 |
| staffing_services | COPY | 1: 60 | 48 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 2: 11, 3: 14, 4: 15, 5: 13, 6: 7 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 2: 60 | 0 | 0 | 0 | 0 |
