# Pai's R2 runner fixes for review

Date: 24 Nov 2026. Branch: `spike/p-gen-1-r2`. This records offline work only; no paid call was made.

| Review item | Change | Evidence |
| --- | --- | --- |
| R2-1, smoke limit | `--max-new-calls N` caps new reservations in one run, including retries. Repeating the flag cannot add calls; resuming the same output directory without it continues the same run ID. | `src/d4s2/part_e_runner.py`, `tests/spike/test_part_e_q4.py` (two-call pause, same-run resume, 200 unique synthetic pairs, retry boundary) |
| R2-2, HTTP handling | A non-retryable HTTP response stops the run immediately, stores its status and a body truncated to 512 characters in the durable ledger, and writes no result. The body redacts the configured API key. A pair with only non-retryable HTTP responses may be retried by a corrected new run; a pair with any earlier retryable response remains blocked across runs. Only 408, 429, and 5xx receive one retry after 20 seconds. | `src/d4s2/part_e_runner.py`, `tests/spike/test_part_e_q4.py` (400–404, 409, 408, 429, 503, mixed-error and exhausted-retry cases) |
| R2-3, ledger isolation | Fake mode refuses the live pilot ledger, including when that path is passed explicitly. The Q4 tests use temporary ledgers. | `src/d4s2/part_e_runner.py`, `tests/spike/test_part_e.py`, `tests/spike/test_part_e_q4.py` |

`Q4_R2_FIX_TEST_LOG.txt` records 25 passing focused offline tests and a clean Ruff check. The tests use synthetic data or displayed public packs. The existing scorer integration test in `tests/spike/test_part_e.py` remains available for Dat's machine; Pai did not execute it because it reads the real private answer file. The existing Q3 manifest and scorer were not changed.

R2 remains open until Dat's Q5 materials are reviewed and the gate reviewer writes the R2 pass. Dat's written GO is also required before any paid call.
