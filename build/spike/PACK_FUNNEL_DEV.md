# P-GEN-1 C1: pack funnel and shortcut rates (DEV, counts only)

Part B's kept cells (first six eligible per family per binder; not widened, not replaced) are taken through pack building. `BUILDER_UNMAPPED` cells are counted by reason and never dropped silently. `ARITHMETIC_DEGENERATE` packs (all non-gross components zero) are built but do not count toward the family bar.

## Funnel

| Industry | Family | Part B kept | Packs built | of which ARITHMETIC_DEGENERATE | Built and counting toward the bar | BUILDER_UNMAPPED | NO_OPERAND_RECORD | OPERAND_VALUE_MISMATCH | OPERAND_COUNT_MISMATCH | TARGET_ROW_UNREADABLE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 57 | 57 | 0 | 57 | 0 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | 60 | 0 | 0 | 0 | 60 | 60 | 0 | 0 | 0 |
| staffing_services | COPY | 60 | 0 | 0 | 0 | 60 | 60 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 60 | 60 | 0 | 60 | 0 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 60 | 60 | 60 | 0 | 0 | 0 | 0 | 0 | 0 |
| **all** | | 357 | 237 | 60 | 177 | 120 | | | | |

## Shortcut rate (CR-02): another delivered record with the same key shows the gold value exactly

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

## Pack composition and caveats

| Industry | Family | True records per pack (count of packs) | Packs with several same-key operand rows (COPY) | Formula cells shown | of which operand cells | Operands via rounded display |
|---|---|---|---:|---:|---:|---:|
| manufacturing | COPY | 1: 60 | 0 | 0 | 0 | 0 |
| manufacturing | AGGREGATE | 2: 53, 3: 2, 5: 1, 6: 1 | 0 | 0 | 0 | 0 |
| manufacturing | ARITHMETIC | - | 0 | 0 | 0 | 0 |
| staffing_services | COPY | - | 0 | 0 | 0 | 0 |
| staffing_services | AGGREGATE | 2: 11, 3: 14, 4: 15, 5: 13, 6: 7 | 0 | 0 | 0 | 0 |
| staffing_services | ARITHMETIC | 2: 60 | 0 | 0 | 0 | 0 |
