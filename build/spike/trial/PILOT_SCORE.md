# Part E paid trial score

Mode: **live**. Observed trial responses, conditional on selected cr-06 packs. Completed 200 of 200 planned calls.

| Model or stratum | Correct value + citation | Correct value, wrong citation | Wrong value | Abstain | Invalid output |
|---|---:|---:|---:|---:|---:|
| preparer_a | 96 | 0 | 4 | 0 | 0 |
| preparer_a / manufacturing / AGGREGATE | 20 | 0 | 0 | 0 | 0 |
| preparer_a / manufacturing / ARITHMETIC | 20 | 0 | 0 | 0 | 0 |
| preparer_a / manufacturing / COPY | 20 | 0 | 0 | 0 | 0 |
| preparer_a / staffing_services / AGGREGATE | 16 | 0 | 4 | 0 | 0 |
| preparer_a / staffing_services / COPY | 20 | 0 | 0 | 0 | 0 |
| preparer_b | 35 | 1 | 17 | 22 | 25 |
| preparer_b / manufacturing / AGGREGATE | 11 | 0 | 7 | 0 | 2 |
| preparer_b / manufacturing / ARITHMETIC | 2 | 1 | 6 | 0 | 11 |
| preparer_b / manufacturing / COPY | 6 | 0 | 0 | 14 | 0 |
| preparer_b / staffing_services / AGGREGATE | 4 | 0 | 4 | 0 | 12 |
| preparer_b / staffing_services / COPY | 12 | 0 | 0 | 8 | 0 |

Usable wrong drafts: 21 of 200 scored calls. Only WRONG_VALUE counts; ABSTAIN and INVALID_OUTPUT remain in the denominator.

The runner sees only displayed packs. Gold values and required record IDs stay in `private/PART_E_TRIAL_GOLD.jsonl` and are read only by this scorer. Fake-mode outcomes must not be used to estimate preparer error rates.
