# Part E trial dry-run score

Mode: **fake**. Plumbing only; not a preparer error estimate. Completed 200 of 200 planned calls.

| Model or stratum | Correct value + citation | Correct value, wrong citation | Wrong value | Abstain | Invalid output |
|---|---:|---:|---:|---:|---:|
| preparer_a | 0 | 0 | 0 | 100 | 0 |
| preparer_a / manufacturing / AGGREGATE | 0 | 0 | 0 | 33 | 0 |
| preparer_a / manufacturing / COPY | 0 | 0 | 0 | 34 | 0 |
| preparer_a / staffing_services / AGGREGATE | 0 | 0 | 0 | 33 | 0 |
| preparer_b | 0 | 0 | 0 | 100 | 0 |
| preparer_b / manufacturing / AGGREGATE | 0 | 0 | 0 | 33 | 0 |
| preparer_b / manufacturing / COPY | 0 | 0 | 0 | 34 | 0 |
| preparer_b / staffing_services / AGGREGATE | 0 | 0 | 0 | 33 | 0 |

The runner sees only displayed packs. Gold values and required record IDs stay in `private/PART_E_TRIAL_GOLD.jsonl` and are read only by this scorer. Fake-mode outcomes must not be used to estimate preparer error rates.
