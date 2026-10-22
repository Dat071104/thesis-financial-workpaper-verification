Generated: 2026-10-09T01:13:26+07:00
Author: bounded template profiler (gpt-6-luna, effort max)
Files produced:
- TEMPLATE_PROFILE.csv sha256=eb1342fcbd79f32ac6ba8eb2f4ad93bed0d7fe8ef85750f6abd9335fc597a83f
- TEMPLATE_PROFILE.py sha256=52856a304fa0a6339a02ded0a0ec770ca9f097cce62af57bb32a2ca2b98bbebe
- session_receipts.json sha256=8d0fee6b33323c13ff05f7a6d719adc4b9c5a74a22d0874776c759a27400b5d3
# PREP-1b Completion Template Profile

## Findings

[V] The permitted completion workspace contains 45 templates across 420 worksheets. Counts below were recomputed from the blank completion workbooks named in the CSV.

[V] Median per-template blank input capacity is 1253 cells (range 809–1606); median formula count is 75 (range 11–244).

[V] Median per-template structural label count is 406; median percent-formatted cell count is 12.

[INFERENCE] Median workbook-wide template-based check-unit capacity is 102 connected components (range 49–143). This is a template-only proxy/capacity estimate conditional on the inferred answer mask; it is not a guaranteed bound on actual runtime B2-LV units.

[V] The profiler found 0 median cross-sheet formula-reference tokens per template, 1 total token(s), and 0 cross-sheet edges to candidate answer/formula cells. One token occurred in manufacturing_v1_03_debt, from <.3> Interest & Accrued!B27 to Planning Context!B12; the target is outside the inferred candidate mask, so it adds no component edge. Workbook-wide union handles any cross-sheet reference that does target a candidate node.

[NOT VERIFIED] Runtime B2-LV check units, W0 occupancy, workbook comparisons, and grading were not performed.

## Per-template counts

| Task | Sheets | Blank inputs | Formulas | Labels | Key-column candidates | Unit/scale headers | Percent-formatted | Estimated check-unit capacity | Cross-sheet refs | Unresolved formula refs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| manufacturing_v1_01_accounts_payable | 11 | 1072 | 53 | 389 | 32 | 0 | 12 | 79 | 0 | 0 |
| manufacturing_v1_01_accounts_receivable | 10 | 1375 | 164 | 476 | 21 | 0 | 44 | 123 | 0 | 0 |
| manufacturing_v1_01_cash | 9 | 892 | 56 | 435 | 25 | 0 | 10 | 101 | 0 | 0 |
| manufacturing_v1_01_debt | 12 | 1365 | 164 | 562 | 27 | 0 | 21 | 133 | 0 | 0 |
| manufacturing_v1_01_fixed_assets | 11 | 1025 | 141 | 406 | 24 | 0 | 20 | 97 | 0 | 0 |
| manufacturing_v1_01_je_completeness | 5 | 809 | 66 | 213 | 12 | 0 | 5 | 49 | 0 | 0 |
| manufacturing_v1_01_je_risk_testing | 8 | 1395 | 11 | 297 | 19 | 0 | 0 | 90 | 0 | 0 |
| manufacturing_v1_01_revenue | 11 | 1207 | 139 | 445 | 28 | 0 | 15 | 122 | 0 | 0 |
| manufacturing_v1_02_accounts_payable | 11 | 1532 | 53 | 389 | 32 | 0 | 12 | 79 | 0 | 0 |
| manufacturing_v1_02_accounts_receivable | 10 | 1375 | 164 | 476 | 21 | 0 | 44 | 123 | 0 | 0 |
| manufacturing_v1_02_cash | 9 | 1048 | 75 | 472 | 29 | 0 | 12 | 102 | 0 | 0 |
| manufacturing_v1_02_debt | 12 | 1365 | 164 | 562 | 27 | 0 | 21 | 133 | 0 | 0 |
| manufacturing_v1_02_fixed_assets | 11 | 1025 | 141 | 406 | 24 | 0 | 20 | 97 | 0 | 0 |
| manufacturing_v1_02_je_completeness | 5 | 809 | 66 | 213 | 12 | 0 | 5 | 49 | 0 | 0 |
| manufacturing_v1_02_je_risk_testing | 8 | 1452 | 11 | 297 | 19 | 0 | 0 | 93 | 0 | 0 |
| manufacturing_v1_02_revenue | 11 | 1530 | 224 | 445 | 28 | 0 | 15 | 139 | 0 | 0 |
| manufacturing_v1_03_accounts_payable | 11 | 1253 | 53 | 389 | 32 | 0 | 12 | 79 | 0 | 0 |
| manufacturing_v1_03_accounts_receivable | 10 | 1439 | 166 | 476 | 21 | 0 | 44 | 125 | 0 | 0 |
| manufacturing_v1_03_cash | 9 | 1048 | 75 | 472 | 29 | 0 | 12 | 102 | 0 | 0 |
| manufacturing_v1_03_debt | 12 | 1363 | 165 | 563 | 27 | 0 | 21 | 133 | 1 | 0 |
| manufacturing_v1_03_fixed_assets | 11 | 1025 | 141 | 406 | 24 | 0 | 20 | 97 | 0 | 0 |
| manufacturing_v1_03_je_completeness | 5 | 809 | 66 | 213 | 12 | 0 | 5 | 49 | 0 | 0 |
| manufacturing_v1_03_je_risk_testing | 8 | 1509 | 11 | 297 | 19 | 0 | 0 | 96 | 0 | 0 |
| manufacturing_v1_03_revenue | 11 | 1606 | 244 | 445 | 28 | 0 | 15 | 143 | 0 | 0 |
| staffing_v1_01_accounts_receivable | 10 | 1375 | 164 | 476 | 21 | 0 | 44 | 123 | 0 | 0 |
| staffing_v1_01_cash | 9 | 1048 | 75 | 472 | 29 | 0 | 12 | 102 | 0 | 0 |
| staffing_v1_01_debt | 12 | 1365 | 164 | 562 | 27 | 0 | 21 | 133 | 0 | 0 |
| staffing_v1_01_fixed_assets | 11 | 1025 | 141 | 406 | 24 | 0 | 20 | 97 | 0 | 0 |
| staffing_v1_01_je_completeness | 5 | 809 | 66 | 213 | 12 | 0 | 5 | 49 | 0 | 0 |
| staffing_v1_01_je_risk_testing | 8 | 1452 | 11 | 297 | 19 | 0 | 0 | 93 | 0 | 0 |
| staffing_v1_01_revenue | 8 | 1303 | 20 | 146 | 15 | 0 | 0 | 134 | 0 | 0 |
| staffing_v1_02_accounts_receivable | 10 | 1375 | 164 | 476 | 21 | 0 | 44 | 123 | 0 | 0 |
| staffing_v1_02_cash | 9 | 1048 | 75 | 472 | 29 | 0 | 12 | 102 | 0 | 0 |
| staffing_v1_02_debt | 12 | 1364 | 164 | 562 | 27 | 0 | 21 | 133 | 0 | 0 |
| staffing_v1_02_fixed_assets | 11 | 1025 | 141 | 406 | 24 | 0 | 20 | 97 | 0 | 0 |
| staffing_v1_02_je_completeness | 5 | 809 | 66 | 213 | 12 | 0 | 5 | 49 | 0 | 0 |
| staffing_v1_02_je_risk_testing | 8 | 1395 | 11 | 297 | 19 | 0 | 0 | 90 | 0 | 0 |
| staffing_v1_02_revenue | 8 | 1221 | 20 | 72 | 14 | 0 | 0 | 123 | 0 | 0 |
| staffing_v1_03_accounts_receivable | 10 | 1375 | 164 | 476 | 21 | 0 | 44 | 123 | 0 | 0 |
| staffing_v1_03_cash | 9 | 1048 | 75 | 472 | 29 | 0 | 12 | 102 | 0 | 0 |
| staffing_v1_03_debt | 12 | 1364 | 164 | 562 | 27 | 0 | 21 | 133 | 0 | 0 |
| staffing_v1_03_fixed_assets | 11 | 1025 | 141 | 406 | 24 | 0 | 20 | 97 | 0 | 0 |
| staffing_v1_03_je_completeness | 5 | 809 | 66 | 213 | 12 | 0 | 5 | 49 | 0 | 0 |
| staffing_v1_03_je_risk_testing | 8 | 1357 | 11 | 297 | 19 | 0 | 0 | 88 | 0 | 0 |
| staffing_v1_03_revenue | 8 | 1201 | 20 | 72 | 14 | 0 | 0 | 121 | 0 | 0 |

All per-sheet ranges, blank/formula addresses, header/key candidates, duplicate labels with locations, unit declarations, percent-formatted addresses, formula-reference ranges, and component sizes are retained in sheet_profiles_json in TEMPLATE_PROFILE.csv. Per-sheet component totals are local diagnostics; estimated_check_unit_capacity is the workbook-wide value.

## Region and key heuristics

The profiler uses only the blank completion workbooks. It detects short, visually emphasized multi-cell headers in active worksheets (row 6 is allowed only for a large, clearly emphasized header matrix), bounds body rows by actual content/bordered grids, and stops before the first TM Legends or sign-off footer. It excludes merged-cell followers and treats one-cell merged section headings as headings rather than input rows. Adjacent contiguous bordered columns are included where the body extends beyond blank header cells. Explicit validation cells and blank bordered cells with a non-General number format, non-default fill, or a short row label supplement the table masks. Columns named derived/computed/calculated/difference/variance/subtotal/total/formula are omitted from blank-input counts; formula cells remain candidate formula nodes.

Label counts are non-formula text cells inside detected table headers/bodies and contextual row labels adjacent to inferred inputs. Key-column candidates are semantic header matches (ID, reference, account, vendor, invoice, check, procedure, item, name, source/document, and related terms); if none match, the leftmost text header is retained as a fallback candidate. Duplicate labels are normalized for whitespace and case within each candidate column/table, and locations are included. Bracketed [Enter…], [Select…], [Insert…], [Choose…], and [Type…] prompts are excluded from duplicate-label counts.

Unit/scale declarations are searched in worksheet caption rows 1–6 and detected table headers for in thousands, 000s, $000s, and close variants. Percent-formatted-cell counts include all stored cells with a number format containing %, including blank/formula/value cells.

## Check-unit capacity interpretation

For each worksheet, graph nodes are inferred blank input cells plus formula cells in the content span. Nodes on the same worksheet row are linked. Formula cells are also linked to candidate cells referenced by standard direct A1 references/ranges, including quoted or unquoted same-sheet and cross-sheet references; links are treated as undirected precedent/dependent connections. Components are computed over all worksheet nodes for the template. Per-template capacity is the workbook-wide connected-component count. This is a template-derived capacity proxy, not an observed runtime unit count.

The dependency parser does not resolve external workbook references, named ranges, structured references, whole-row/whole-column references, dynamic reference functions, or references the OpenPyXL tokenizer cannot express as a direct A1 range. Such tokens are listed per sheet; zero unresolved tokens means only that no unresolved token was observed by this parser. Valid cross-sheet reference tokens and candidate-node edges are counted separately.

The inferred answer mask can over- or under-count genuinely writable cells when a workbook relies on implicit semantics, unstyled text fields, or blank-but-bordered columns. A missing header label can hide a semantic key; candidate key columns and duplicate labels are prompts for review, not a frozen row-alignment decision. Large templates with no header grid rely more heavily on validation/style/adjacent-label fallbacks. No filled workbook mask was inspected. Candidate occupancy can remove blank nodes that connect same-row components, splitting components and increasing a runtime unit count; an incomplete inferred mask can also omit genuine nodes. Therefore, this estimate is not a guaranteed upper or lower bound on actual runtime B2-LV units.

## Reproduction

Run from PowerShell with the bundled Python and bytecode disabled:

~~~powershell
$env:PYTHONDONTWRITEBYTECODE='1'
& 'C:/Users/ADMIN/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B 'D:/GRADUATION_THESIS/FAB_D4_PLAN_CORE_2026-10-08/PREP1B/TEMPLATE/TEMPLATE_PROFILE.py' --verify
& 'C:/Users/ADMIN/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe' -B 'D:/GRADUATION_THESIS/FAB_D4_PLAN_CORE_2026-10-08/PREP1B/TEMPLATE/TEMPLATE_PROFILE.py' --file-json 'D:/GRADUATION_THESIS/FAB_GATE_M1_2026-10-05/data/fab/tasks/manufacturing_v1_01_accounts_payable/environment/workspace/accounts_payable_workpaper.xlsx'
~~~

The --verify command recomputes all 45 source hashes and profile fields against the adjacent CSV without writing. The --file-json command re-profiles one completion template and prints JSON to stdout without writing. Both commands reject paths outside the completion-template workspace.

## Provenance

The exact source paths and SHA-256 values for the contract, three skills, allowed plan/registry sections, manifest helper, and all 45 input workbooks are in session_receipts.json. No review workbook, rubric, test, gold file, grader, score, W0-filled workbook, credential, or .env file was opened. No provider/network, Docker, replay, grading, or benchmark-agent action was used.
