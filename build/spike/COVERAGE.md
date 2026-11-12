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
