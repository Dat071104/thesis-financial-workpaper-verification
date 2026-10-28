# SV2 milestone review: M2 workbook alignment and blocks

**Review date:** 2026-10-28  
**Status:** FAILED on the required 50-block audit-sheet proof. This is a proof gap, not a failing pytest result.

| Check | Finding | Evidence |
| --- | --- | --- |
| Handmade comparison cases pass | PASS | [Independent alignment tests](../tests/independent/test_stage2_alignment.py) cover added/missing rows, duplicate keys, unstable order, formulas, percent/decimal, bracketed negatives, scale, LATENT, dependencies, and deterministic labels; [full-suite output](../runs/test_v1/pytest-with-lo.txt) is green |
| Repeated output is deterministic | PASS on recorded checks | [Determinism proof](../build/DETERMINISM_PROOF_B0.json) reports identical trees of 415 artifacts; [native recalculation proof](../build/NATIVE_DETERMINISM_B0.json) reports matching uncached LibreOffice outputs on a synthetic fixture |
| Eight DEV tasks run without crashing | BUILDER-REPORTED | [READY_FOR_API](../build/READY_FOR_API.md) states that the eight-task mock run completed; its primary suite report is not present in this checkout |
| 50-block alignment audit sheet is ready | FAIL | [Audit sampler](../src/d4/analysis/audits.py) uses the configured count of 50 in [`params.yaml`](../src/d4/params.yaml), but [READY_FOR_API](../build/READY_FOR_API.md) says only 9 mock blocks were available and the actual 50-block audit awaits E2 contrasts |

**To close M2:** Produce the 50-item audit sheet when eligible E2 contrast blocks are available, then retain the packet and human match labels. The stated 95% target has not been measured here.
