# SV2 milestone review: M4 B3 and statistics

**Review date:** 2026-10-28  
**Status:** PASS for the two numerical proof thresholds in [guide section 6](../deliverables/partner/22d_PARTNER_BUILD_GUIDE_NO_API_2026-10-22.md).

| Check | Finding | Evidence |
| --- | --- | --- |
| B3 fixes every planted arithmetic error | PASS on builder-recorded DEV run | [B3 DEV report](../build/B3_REPORT_B0.md) records 460 planted and 460 fixed across eight tasks, seed 20261009; [independent B3 tests](../tests/independent/test_stage5_b3.py) check planted and clean handmade workbooks |
| Clean workbook remains unchanged | PASS on handmade fixture; builder records clean second passes | [Independent B3 tests](../tests/independent/test_stage5_b3.py) and [B3 DEV report](../build/B3_REPORT_B0.md) |
| Nominal 95% CI coverage is at least 0.93 | PASS on synthetic data | [CI result](../build/synthetic/CI_COVERAGE.json) records 0.955 coverage over 2,000 simulations; [independent statistics tests](../tests/independent/test_stage6_statistics.py) check the threshold, repeatability, edge cases, and a hand-computed example |
| Tests pass | PASS | [Full-suite output](../runs/test_v1/pytest-with-lo.txt): 288 passed |

**Limit:** The 460/460 DEV count is a builder-produced report, not a separate SV2 rerun of its eight source tasks. CI coverage applies to the declared synthetic generator and does not estimate coverage on real thesis outcomes.
