Generated: 2026-10-09T01:03:44+07:00
Author: PREP-1b evidence worker (gpt-6-luna, effort max)
Files produced:
- EVID_EXTRACT.py sha256=28c24ecadbb7ffff40dd8ff38716829963ba4378a91fda6b54dbca641b0be152
- evid_inventory.csv sha256=680e7caaa584c68d5e8f064dac4555fe8e58f36e427703763331422022b2fbf1
- evid_sample.csv sha256=29eeea25b4fec23a2ef93da0429a58a96192af73dfaf64d59ce4099a0856f542
- session_receipts.json sha256=a43907a9aff778072d5e6882fda89d3c5e678680d7b8c36cbf078478778915a8

# D evidence extractability

**Scope.** Read-only source: `D:\GRADUATION_THESIS\FAB_GATE_M1_2026-10-05\data\fab\inputs\`. All 1,029 regular files in its six binder directories were SHA-256 hashed and inventoried. Only the 30 sampled PDFs and 10 sampled XLSX files were opened for content extraction; the other 989 evidence files were counted and hashed only. No source documents, PDF text, or workbook cell values were copied into the outputs. The sample CSV retains paths, hashes, counts, sheet names, row indices, and qualitative structure notes.

**V — Inventory check.** The observed totals match the reported totals exactly: 684 PDF, 336 XLSX, 3 CSV, 5 TXT, and 1 DOCX (1,029 total).

| Binder | PDF | XLSX | CSV | TXT | DOCX | Total |
|---|---:|---:|---:|---:|---:|---:|
| manufacturing_v1_01 | 128 | 60 | 1 | 0 | 1 | 190 |
| manufacturing_v1_02 | 129 | 60 | 0 | 1 | 0 | 190 |
| manufacturing_v1_03 | 129 | 60 | 1 | 1 | 0 | 191 |
| staffing_v1_01 | 99 | 52 | 0 | 1 | 0 | 152 |
| staffing_v1_02 | 100 | 52 | 1 | 1 | 0 | 154 |
| staffing_v1_03 | 99 | 52 | 0 | 1 | 0 | 152 |
| **Total** | **684** | **336** | **3** | **5** | **1** | **1,029** |

**Sampling rule.** Seed 20261009 was used. PDFs were sorted by relative POSIX path within each binder (case-insensitive); one `random.Random(20261009)` stream selected five without replacement from each binder, for 30 total. XLSX allocation used Hamilton largest remainder proportional to binder counts, then a separate `random.Random(20261009)` stream selected from sorted paths: two each from the three manufacturing binders and staffing_v1_01, and one each from staffing_v1_02 and staffing_v1_03. The exact sample paths and hashes are in `evid_sample.csv`; the script reproduces the selections.

**V-pdf — PDF sample.** The 30 sampled PDFs contain 65 pages; pypdf extracted nonempty text from all 65 pages (30/30 files had at least one nonempty page). Per-file page counts, nonempty-page counts, and text-pattern counts are in `evid_sample.csv`. The syntactic scan found 302 comma-grouped number candidates in 20 PDFs, 153 decimal-point candidates outside comma-grouped numbers in 19 PDFs, and no locale decimal-comma candidates. It found 13 parenthesized-number candidates: manual context review identifies two financial-negative contexts, ten telephone area-code contexts, and one year heading. It found five percent candidates in four PDFs.

Manual text-layout review classified 19 PDFs as `linear_rows`, six as `linewise_fields`, and five as `mixed_rows`. Mixed examples include risk-assessment headers or account/response rows that wrap, staffing rate-card rows where authorization dates continue on the next line, and audit-planning tables with split labels. No replacement/control-character or selected mojibake marker was detected in the extracted PDF text. These counts describe the extracted text layer; they do not demonstrate that it preserved every visible page element. No OCR or image rendering was run, so image-only regions, text-image disagreement, and visual garbling remain unassessed.

**V — XLSX sample.** The ten sampled workbooks contain 12 sheets. Extraction used `openpyxl` in read-only mode with `data_only=False`; formula cells are exposed as formulas and are not recalculated. The header detector selects the first of the first 25 nonempty rows with at least three populated cells, at least two text cells, and no numeric/date/formula values. Manual notes distinguish a detail-table header from a preceding control table where needed.

| Sample workbook | Sheet name(s) | Header / period and value-row observation |
|---|---|---|
| manufacturing_v1_01 — Inventory Detail | Inventory Valuation Detail | Header row 11; title/as-of row 3; detail rows 12 onward include date cells with the row values. |
| manufacturing_v1_01 — Shipment and Delivery Log | Shipment and Delivery Log | Header row 5; report window row 3; detail rows carry their own dates. |
| manufacturing_v1_02 — Package Index | Final Package Index | Header row 1; package-date column shares each package row with file/category labels. |
| manufacturing_v1_02 — Debt Maturity Schedule | Debt Maturity Schedule | Header row 6; as-of period row 3; maturity date is in the loan row, while year-bucket meanings come from column headings. |
| manufacturing_v1_03 — Credit Memo Register | Credit Memo Register | Header row 5; report-year row 3; detail rows carry date and accounting-period fields with the customer and amount. |
| manufacturing_v1_03 — Payroll Register IPE Control | Payroll Register IPE Control | Detail header row 15; report window row 3 and extraction bounds rows 8–9; run rows carry dated periods and control values. |
| staffing_v1_01 — Interbank Transfer Activity | Interbank Transfer Schedule | Header row 5; report-year row 3; transfer rows carry dates, account labels, and amount together. |
| staffing_v1_01 — Income Statement | Income Statement | No explicit column header detected; fiscal-year period is row 3, while labeled values begin in rows 6 onward. A literal same-row period check would miss this context. |
| staffing_v1_02 — Payments - January 2026 | Subsequent Disbursements; Bank Debit Control; Outstanding Check AP Relief | Control headers begin at row 5; detail headers are row 15 for Bank Debit Control and row 12 for AP Relief. The first sheet has a total row but no populated detail; summary periods are row 3, separate from summary values. |
| staffing_v1_03 — Note Payable Rollforward and Amort Schedule | Note Payable Rollforward and | Amortization header row 10; loan identity and schedule period rows 5–6; monthly rows carry dates, values, and formulas, while entity identity is not repeated in each row. |

All 10 sampled workbooks had no replacement-character or selected mojibake markers in scanned cells. The period-cell detector is lexical and the row counts are structural metadata, not judgments about accounting correctness.

**INFERENCE — Quote and VALUE-context feasibility.** A deterministic presence check is feasible when the source has a usable text layer or cell value: re-extract the cited PDF page or XLSX cell/row, apply the frozen normalizer, then check literal quote/value presence and the required block label. This sample does not implement or validate the §2.2.4 normalizer. The §2.3 contract permits a label in the same XLSX row or PDF page and requires the period when the block has one. The sample shows why locator and context scope matter:

- PDF column positions may be flattened to spaces; five sampled files had row/header wrapping or split columns. A same-page match can still join a value with an unrelated label when several rows or entities share a page.
- XLSX row labels and periods are often present on transaction rows, but fiscal/report dates also occur in separate title rows. A strict same-row period requirement fails for examples such as income-statement line items and summary controls. Debt maturity bucket values rely on headings, and amortization rows do not repeat the loan identity.
- Repeated values and labels can occur across dates, accounts, customers, and files. A value-only quote can match the wrong entity or period unless its citation includes the correct row/page and relevant label.
- Unicode compatibility, spaces, punctuation, and minus/parenthesis conventions can alter literal matches. Normalization needs to preserve the distinction between numeric formatting and meaning.
- Scanned or image-only PDF pages may return empty text because this extractor performs no OCR. Formula cells are visible as formulas in the XLSX sample, not evaluated results.

This is extractability evidence only. It does not score evidence correctness, adjudicate any value, or establish lossless PDF extraction. Sampling and table/garbling classifications are descriptive of the 40-file draw, not estimates for all 1,029 files. `MANIFEST.sha256` records hashes for all output files, including this report; the manifest itself is excluded from its own hash list.
