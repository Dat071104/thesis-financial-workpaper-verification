# SV2 milestone review: M1 source extraction

**Review date:** 2026-10-28  
**Status:** PASS for the coverage-report and green-test proof required by [guide section 6](../deliverables/partner/22d_PARTNER_BUILD_GUIDE_NO_API_2026-10-22.md).

| Check | Finding | Evidence |
| --- | --- | --- |
| PDF and XLSX lookup retains source addresses | PASS on handmade fixtures | [PDF tests](../tests/independent/test_extract_pdf.py), [XLSX tests](../tests/independent/test_extract_xlsx.py), and [extraction contract tests](../tests/independent/test_stage1_extraction_contract.py) check file, page/sheet, line/cell, and context |
| Normalisation has at least 30 handmade cases | PASS | [Normalization tests](../tests/independent/test_stage1_normalization.py) contain 12 text, 15 number, and 5 date parameter cases, plus a header-scale test |
| Unreadable files are reported | PASS on fixture; builder-reported for DEV | [Extraction contract test](../tests/independent/test_stage1_extraction_contract.py) checks an unreadable PDF failure; [DEV coverage report](../build/extract_coverage_DEV.md) reports 190/190 files readable, 174,559 records, and zero unreadable files |
| Tests pass | PASS | [Full-suite output](../runs/test_v1/pytest-with-lo.txt): 288 passed |

**Limit:** The DEV counts come from the builder's coverage report. The underlying `extract_coverage.json` and source files are not included in this checkout for an independent recount. Readability does not establish semantic completeness or correct inferred headers, as the coverage report itself states.
