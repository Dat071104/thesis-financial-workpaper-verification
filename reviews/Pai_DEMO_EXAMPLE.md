# Pai synthetic mock demo example

**Run date:** 2026-10-28  
**Engine:** EIR with a canned synthetic `supported` mock; no API call  
**Input:** [`tests/fixtures/pairs/base.xlsx`](../tests/fixtures/pairs/base.xlsx) as W0, the paired synthetic template and fresh workbook, and [synthetic evidence](../src/d4/demo/fixtures/pai_evidence.txt)

The run completed with label `REPAIR`. Its one block contains two linked changes:

| Location | W0 before | Fresh candidate | New output | Cited synthetic source |
| --- | ---: | ---: | ---: | --- |
| `Work!B2` (Cash) | 10 | 15 | 15 | `pai_evidence.txt`, line 2: `Cash 2024 15` |
| `Work!B4` (Total) | 30 | 35 | 35 | `pai_evidence.txt`, line 3: `Total 2024 35` |

The original W0 hash was identical before and after VERIFY. The repaired workbook was written as a separate file. The [readable summary](../runs/demo/Pai_mock_demo_20261028/summary.txt), [decision log](../runs/demo/Pai_mock_demo_20261028/decisions.json), [output workbook](../runs/demo/Pai_mock_demo_20261028/workbook.xlsx), and empty [approval log](../runs/demo/Pai_mock_demo_20261028/approval_log.jsonl) are local run artifacts under the Git-ignored `runs/` directory. No human approval has been recorded for this example.

This is a demonstration of the code path with invented inputs and a scripted answer. It is not evidence of real-model accuracy or safety on audit workpapers. Run instructions are in the [demo README](../src/d4/demo/README.md).
