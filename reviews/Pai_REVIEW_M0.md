# SV2 milestone review: M0 setup

**Review date:** 2026-10-28  
**Status:** PASS for the technical setup proof in [guide section 6](../deliverables/partner/22d_PARTNER_BUILD_GUIDE_NO_API_2026-10-22.md).

| Check | Finding | Evidence |
| --- | --- | --- |
| Stage code and test folders exist | PASS | [`src/d4/`](../src/d4/), [`tests/fixtures/`](../tests/fixtures/), [`tests/independent/`](../tests/independent/) |
| Python and LibreOffice are usable | PASS | [Pai's test report](Pai_TEST_REPORT_B0_2026-10-28.md) records Python 3.12.10 and LibreOffice 7.4.7.2; [native recalculation proof](../build/NATIVE_DETERMINISM_B0.json) records two matching recalculations of a synthetic workbook with that runtime |
| Pytest runs with LibreOffice present | PASS | [Saved full-suite output](../runs/test_v1/pytest-with-lo.txt): 288 passed, no failures or skips reported; Pai reported exit code 0 |

**Open process items:** The repository artifacts do not prove who read each planning document or whether the one-writer agreement was made. Pai's working branch is `test/Pai_baseline`, the branch name chosen for this partner work. The optional demo folder is a later P2.4 task, not proof of the M0 test setup.
