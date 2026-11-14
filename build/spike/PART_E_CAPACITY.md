# Part E — binder time and capacity

Planning basis: the PRIMARY original selection's nondegenerate `SOLVED_MATCH` cells. CR-06 is a secondary sensitivity only. This is a mean-yield estimate, not a guarantee of future sample size.

## Seconds per successful binder

| Timing run | Industry | n | Mean s | Median s | Min–max s |
|---|---|---:|---:|---:|---:|
| original_first_run | manufacturing | 10 | 36.5 | 35.7 | 26.0–58.8 |
| original_first_run | staffing_services | 10 | 23.7 | 23.2 | 17.6–30.6 |
| warm_rerun | manufacturing | 10 | 16.0 | 15.4 | 11.7–22.1 |
| warm_rerun | staffing_services | 10 | 12.0 | 11.7 | 9.3–15.7 |

The original DEV manifest is the first-run timing record. The rerun used a warm local cache; its shorter times are shown separately. Failed attempts have no recorded duration, so timing cannot be multiplied into a complete wall-clock forecast.

## Usable cells per successful binder

Usable means a nondegenerate pack with a frozen-solver `SOLVED_MATCH` result. A selected cell with no pack or an ambiguous result is not counted.

| Selection | Industry | Binders | COPY total / mean | AGGREGATE total / mean | ARITHMETIC total / mean | Total / mean | At least six |
|---|---|---:|---:|---:|---:|---:|---:|
| primary | manufacturing | 10 | 60 / 6.0 | 57 / 5.7 | 0 / 0.0 | 117 / 11.7 | 10 / 10 |
| primary | staffing_services | 10 | 0 / 0.0 | 60 / 6.0 | 0 / 0.0 | 60 / 6.0 | 10 / 10 |
| secondary_cr06 | manufacturing | 10 | 47 / 4.7 | 57 / 5.7 | 48 / 4.8 | 152 / 15.2 | 10 / 10 |
| secondary_cr06 | staffing_services | 10 | 60 / 6.0 | 60 / 6.0 | 0 / 0.0 | 120 / 12.0 | 10 / 10 |

Per-binder, per-family counts are in `PART_E_PER_BINDER.csv`; source hashes and exact inputs are in `PART_E_CAPACITY.json`.

## Binder needs under the PRIMARY selection

The planned 60 TEST binders are interpreted as 30 per industry, each with at least six usable cells. The 2,000 training cells are allocated 1,000 per industry. These allocations are explicit planning assumptions; the roadmap does not prescribe family quotas.

| Purpose | Industry | Successful eligible binders needed | Estimated generation attempts |
|---|---|---:|---:|
| TEST | manufacturing | 30 | 32 |
| TEST | staffing_services | 30 | 32 |
| TRAIN | manufacturing | 86 | 92 |
| TRAIN | staffing_services | 167 | 178 |

Generator success fractions combine the existing 54-attempt log with the 12-attempt Part D held-out log; by industry each is 31 successes / 33 attempts. Both logs include stock PBC-validation failures. The projected counts use `ceil(target / observed yield)` and are uncertain with these small samples. The primary pool supports COPY and AGGREGATE; it has no counting ARITHMETIC cells and no staffing COPY cells. The secondary CR-06 numbers must not be used to raise the primary outcome label.
