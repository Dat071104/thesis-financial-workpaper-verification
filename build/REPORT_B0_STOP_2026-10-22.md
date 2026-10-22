# Phase B0 report

1. Status: STOP_SPEC_CONFLICT before task-data admission; READY_FOR_API is not achieved.

2. Checklist:

| Item | Status | Evidence path |
| --- | --- | --- |
| Frozen preregistration hash | Done; exact match | build/STOP.md |
| Governing-document access log | Done | build/ACCESS_LOG.csv |
| Required build branch | Done | build/sol-dev branch; build/STOP.md |
| Fresh export worker | Dispatched, interrupted; not certified | build/STOP.md |
| Clean B0 export receipt | Not done/certified | Not available to builder |
| Deterministic core, arms, baselines, analysis | Not done | No src/d4 implementation |
| Tests and deterministic rerun proof | Not done | No build test output |
| Parameter and prompt snapshot | Not done | No method files written |
| READY_FOR_API | Not done | build/STOP.md |

3. Deviations: build/DEVIATIONS.md; gate-threshold source discrepancy is the STOP trigger.

4. Costs: experiment API spend $0. No network calls or installations were made by the builder. Subscription/runtime orchestration cost was not measured and is not represented as experiment spend.

5. Open question for Claude: Do the expressly superseded section 7.2 gate values count as a STOP-triggering conflict under Prompt 28? Frozen preregistration section 5.7 remains authoritative; the builder proposes no gate or threshold change. Please resolve that applicability before resumption.

6. SHA-256 manifest: build/MANIFEST_B0_STOP_2026-10-22.csv. The manifest covers the root builder's stop documents and access log, not any unverified partial export.
