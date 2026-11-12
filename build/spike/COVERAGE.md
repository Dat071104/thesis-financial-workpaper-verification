# P-GEN-1 Part B — exact-answer coverage

**Recorded:** 2026-11-12T08:40:35+00:00
**Result:** all selected mapped numeric cells matched their retained-world field, independent formula, and displayed workbook cell. This is Part B only; displayed-pack solvability remains Part C.

## Fixed selection rule

On each of the 20 DEV binders, take the first 6 structurally eligible targets per family after sorting by invoice number or SKU. Do not replace a failing selected target with another. One source record is used for COPY, 2–6 for AGGREGATE, and five component fields for ARITHMETIC. Duplicate displayed cells are forbidden.

- COPY: manufacturing invoice-line Quantity or staffing invoice-line Price, directly from its one world line.
- AGGREGATE: staffing invoice-line Quantity from 2–6 linked time entries, or manufacturing Gross inventory from 2–6 linked lots.
- ARITHMETIC: invoice-line Total = gross − discount + freight − rebate + tax.

Eligibility uses record counts, IDs, and mapped field presence; it does not use formula success or the target value. Numeric comparison is exact `Decimal` equality, with no tolerance.

## Counts

| Industry | Family | Structurally eligible | Kept and exact | Mismatches |
|---|---|---:|---:|---:|
| manufacturing | COPY | 3965 | 60 | 0 |
| manufacturing | AGGREGATE | 93 | 57 | 0 |
| manufacturing | ARITHMETIC | 3965 | 60 | 0 |
| staffing_services | COPY | 3772 | 60 | 0 |
| staffing_services | AGGREGATE | 2087 | 60 | 0 |
| staffing_services | ARITHMETIC | 3772 | 60 | 0 |

## Lineage inventory

`LINEAGE_INVENTORY_DEV.csv` lists all 1326 file-map entries, delivery status, mapped-cell counts, and line-map counts. FAB's `pbc_validation.json` passed on all 20 binders.
20 map entries refer to the planning-input JSON moved to `private/` by Part A; these are not auditor-visible files or exact-answer targets.
350 file entries have neither a cell map nor a line map, across 24 distinct paths. They are excluded from exact-answer candidates:
- `pbc_package/Package Index.xlsx` (20 file-map entries across 20 binders)
- `pbc_package/accounts_receivable/Allowance for credit losses.xlsx` (40 file-map entries across 20 binders)
- `pbc_package/ap_and_accruals/Vendor invoices purchase orders and receiving support.xlsx` (10 file-map entries across 20 binders)
- `pbc_package/documents/Payroll Register Detail 2025.xlsx` (20 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Quexford Personnel Network LLC Staffing Services Agreement.txt` (1 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Quexford Staffing Services LLC Staffing Services Agreement.txt` (3 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Quilmaven Personnel Network LLC Staffing Services Agreement.txt` (4 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Quixley Workforce Solutions Inc Staffing Services Agreement.txt` (1 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Quovalize Staffing Services LLC Staffing Services Agreement.txt` (2 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Valtronix Personnel Network LLC Staffing Services Agreement.txt` (1 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Vaxilume Staffing Services LLC Staffing Services Agreement.txt` (1 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Voxford Workforce Solutions Inc Staffing Services Agreement.txt` (3 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Zarvexion Personnel Network LLC Staffing Services Agreement.txt` (2 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Zaxvento Staffing Services LLC Staffing Services Agreement.txt` (2 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Zenvoque Staffing Services LLC Staffing Services Agreement.txt` (2 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Zephirax Staffing Services LLC Staffing Services Agreement.txt` (4 file-map entries across 20 binders)
- `pbc_package/documents/agreements/Zixmantel Personnel Network LLC Staffing Services Agreement.txt` (4 file-map entries across 20 binders)
- `pbc_package/documents/cash/Cash Account Listing and Reconciliations.xlsx` (140 file-map entries across 20 binders)
- `pbc_package/documents/inventory/Steel Production Orders and Yield.xlsx` (10 file-map entries across 20 binders)
- `pbc_package/documents/payroll/Approved Assignment Time and Billing Reconciliation.xlsx` (10 file-map entries across 20 binders)
- `pbc_package/foundational/Chart of accounts with FSLI mapping.xlsx` (20 file-map entries across 20 binders)
- `pbc_package/inventory/Shipping and receiving cutoff.xlsx` (10 file-map entries across 20 binders)
- `planning/Financial Audit Planning Inputs.json` (20 file-map entries across 20 binders)
- `planning/Financial Audit Planning Inputs.txt` (20 file-map entries across 20 binders)

Private per-cell answer values, world links, and operands are in `private/PART_B_TARGETS_DEV.jsonl`; they must not enter a model-visible pack.

<!-- BEGIN BUILDER ADDITION (Phase 0): full-pool exactness, funnel, per-binder statistics -->

## Builder addition (Phase 0): full eligible pool, not only the kept cells

Everything below was added by the builder after Parts A and B were committed. The selection rule above is unchanged (first 6 per family per binder). The three templates were run over **all** structurally eligible cells on the 20 DEV binders. For each cell, three values are compared with the retained-world value by exact `Decimal` equality (no tolerance): the independent formula, the generator's `cell_map` value, and the value read from the delivered workbook cell.

Eligible counts here equal the table above: **True**. First-six selection equals Part B's target file: **identical**.

| Industry | Family | Eligible | Formula != world | cell_map != world | Displayed != world | Displayed cells that are formulas | Kept | Kept that fail any check |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 3965 | 0 | 0 | 0 | 0 | 60 | 0 |
| manufacturing | AGGREGATE | 93 | 0 | 0 | 0 | 0 | 57 | 0 |
| manufacturing | ARITHMETIC | 3965 | 0 | 0 | 0 | 0 | 60 | 0 |
| staffing_services | COPY | 3772 | 0 | 0 | 0 | 0 | 60 | 0 |
| staffing_services | AGGREGATE | 2087 | 0 | 0 | 0 | 0 | 60 | 0 |
| staffing_services | ARITHMETIC | 3772 | 0 | 0 | 0 | 0 | 60 | 0 |

COPY is a **tautology at world level**: its formula reads the same world field it is compared with, so `Formula != world` is 0 by construction. Its only independent checks are the `cell_map` and displayed-cell columns. The real independence of COPY must come from Part C: the operand must be a *displayed* record other than the masked target.

### Per-binder statistics (10 DEV binders per industry)

| Industry | Family | Eligible per binder (mean / min / max) | Kept per binder (mean / min / max) | Binders with < 6 eligible | Binders with 0 eligible | Operands per kept cell (mean / min / max) |
|---|---|---|---|---:|---:|---|
| manufacturing | COPY | 396.5 / 342 / 438 | 6 / 6 / 6 | 0 | 0 | 1 / 1 / 1 |
| manufacturing | AGGREGATE | 9.3 / 4 / 15 | 5.7 / 4 / 6 | 2 | 0 | 2.158 / 2 / 6 |
| manufacturing | ARITHMETIC | 396.5 / 342 / 438 | 6 / 6 / 6 | 0 | 0 | 5 / 5 / 5 |
| staffing_services | COPY | 377.2 / 323 / 432 | 6 / 6 / 6 | 0 | 0 | 1 / 1 / 1 |
| staffing_services | AGGREGATE | 208.7 / 37 / 310 | 6 / 6 / 6 | 0 | 0 | 3.85 / 2 / 6 |
| staffing_services | ARITHMETIC | 377.2 / 323 / 432 | 6 / 6 / 6 | 0 | 0 | 5 / 5 / 5 |

### Eligibility funnel (sum over the 10 DEV binders of each industry)

**manufacturing**

- `inventory_mapped_rows`: 250
- `inventory_rows_lots_1`: 105
- `inventory_rows_lots_2to6`: 93
- `inventory_rows_lots_gt6`: 2
- `inventory_rows_with_sku_and_gross_inventory`: 200
- `revenue_cells_copy_eligible`: 3965
- `revenue_mapped_rows`: 3965
- `revenue_rows_single_line_invoice`: 3965
- `revenue_rows_with_invoice_marker`: 3965

**staffing_services**

- `revenue_cells_copy_eligible`: 3772
- `revenue_mapped_rows`: 3772
- `revenue_rows_single_line_invoice`: 3772
- `revenue_rows_with_invoice_marker`: 3772
- `staffing_single_line_rows_with_quantity_time_entries_0`: 327
- `staffing_single_line_rows_with_quantity_time_entries_1`: 958
- `staffing_single_line_rows_with_quantity_time_entries_2to6`: 2087
- `staffing_single_line_rows_with_quantity_time_entries_gt6`: 400

### Same worksheet row used by several kept families

- manufacturing: 177 kept cells sit on 117 distinct worksheet rows (rows carrying more than one kept family: {'ARITHMETIC+COPY': 60}). Because selection is first-6 by invoice number for every family, COPY and ARITHMETIC targets share the same invoice rows; a pack must mask only its own target cell and may still display the sibling cells of that row.
- staffing_services: 180 kept cells sit on 120 distinct worksheet rows (rows carrying more than one kept family: {'ARITHMETIC+COPY': 60}). Because selection is first-6 by invoice number for every family, COPY and ARITHMETIC targets share the same invoice rows; a pack must mask only its own target cell and may still display the sibling cells of that row.

### Same-row leakage and ARITHMETIC operand displayability (informational, not a selection rule)

The displayed invoice rows carry these mapped fields (union over the 10 binders):

- manufacturing: Approved quote, Customer, Customer PO, Discounts, Exemption certificate, Freight, Goods/services, Invoice, Invoice date, Price, Quantity, Sales order, Tax rate, Tax treatment, Taxes, Terms, Total
- staffing_services: Customer, Goods/services, Invoice, Invoice date, Price, Quantity, Terms, Total

The ARITHMETIC template uses world fields (gross, discount, freight, rebate, tax). 

- manufacturing: 3965 eligible ARITHMETIC rows; rows with non-zero discount / freight / rebate / tax: 729 / 879 / 0 / 2792; world gross != world quantity x world unit price: 3216.
- staffing_services: 3772 eligible ARITHMETIC rows; rows with non-zero discount / freight / rebate / tax: 0 / 0 / 0 / 0; world gross != world quantity x world unit price: 0.

Row-recoverable = the masked target can be recovered, rounded half-up to cents and compared exactly with the world value, from the OTHER displayed cells of the same row using Total = Quantity x Price (ARITHMETIC: Total from Quantity and Price; COPY Price: Total / Quantity; COPY Quantity and AGGREGATE Quantity: Total / Price). If this is high, masking only the target cell does not make the target depend on a separate source record.

| Industry | Family | Eligible | Row-recoverable (eligible) | Kept | Row-recoverable (kept) |
|---|---|---:|---:|---:|---:|
| manufacturing | COPY | 3965 | 3940 | 60 | 60 |
| manufacturing | AGGREGATE | 93 | n/a (inventory file) | 57 | n/a |
| manufacturing | ARITHMETIC | 3965 | 3020 | 60 | 60 |
| staffing_services | COPY | 3772 | 3772 | 60 | 60 |
| staffing_services | AGGREGATE | 2087 | 2087 | 60 | 60 |
| staffing_services | ARITHMETIC | 3772 | 3772 | 60 | 60 |

Mismatch examples (if any) are written to `private/POOL_MISMATCH_EXAMPLES_DEV.jsonl`, not to this file. Raw numbers: `build/spike/POOL_EXACTNESS_DEV.json`. Reproduce: `python -m d4s2.pool_exactness`.

<!-- END BUILDER ADDITION -->
