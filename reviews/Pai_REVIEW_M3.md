# SV2 milestone review: M3 evidence and patching

**Review date:** 2026-10-28  
**Status:** PASS for the fixture-level proof. A later user walkthrough can assess presentation clarity.

| Check | Finding | Evidence |
| --- | --- | --- |
| Good and bad VALUE, COMPUTED, and TEXT citations | PASS on handmade cases | [Evidence tests](../tests/independent/test_stage3_evidence.py) include 10 good and 10 bad cases for each type, plus a derived sum, a forged quote, forbidden expressions, and schema checks |
| Block and workbook decision rules | PASS on handmade cases | [Policy tests](../tests/independent/test_stage4_policy.py) exercise REPAIR, ACCEPT, UNRESOLVED, ESCALATE, and ACCEPT_SCOPED |
| Patch rollback and W0 immutability | PASS on handmade cases | [Patch tests](../tests/independent/test_stage4_patch.py) check a successful copied repair, `#REF!`/`#VALUE!` rollback, changes outside the approved block, and the original W0 hash |
| Full fixture chain and decision log | PASS on synthetic fixtures | [Pai's retained example](Pai_DEMO_EXAMPLE.md) records a canned evidence-supported repair with locations, before/after values, citations, unchanged W0, and a new output workbook; the [mock pipeline tests](../tests/independent/test_stage7_mock_pipeline.py) cover the conservative paths |
| Tests pass | PASS | [Full-suite output before the demo addition](../runs/test_v1/pytest-with-lo.txt): 288 passed; [targeted demo tests](../runs/test_v1/pytest-demo-final.txt): 2 passed |

**Limit:** The example uses invented evidence and a scripted mock, not a real model. The readable summary is available for Pai to inspect before presentation; no separate non-programmer usability session is recorded.
