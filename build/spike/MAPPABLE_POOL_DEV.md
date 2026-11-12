# P-GEN-1: how many eligible cells can be given a displayed-operand pack (DEV, by CR-06 scope)

Counts only. Part B's kept set is unchanged by this analysis. All structurally eligible cells (per-binder cap lifted) are run through the display check used for the packs (CR-03) and split by the CR-06 fiscal-year scope. "Mappable" means the declared operands are displayed under the numeric rule; the degenerate ARITHMETIC tag follows CR-04. Exactness compares formula, generator cell map and delivered cell with the world value (exact `Decimal` equality).

Binders: 20.

| Industry | Family | Eligible | In scope (CR-06) | Out of scope | In scope: mappable | In scope: mappable, not degenerate | In scope: unmapped | In scope: NO_OPERAND_RECORD | In scope: VALUE or COUNT mismatch | In scope: exactness failures | Cells kept under CR-06 | In-scope mappable-not-degenerate per binder (mean / min / max) | Binders with < 6 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| manufacturing | COPY | 3965 | 3636 | 329 | 3636 | 3636 | 0 | 0 | 0 | 0 | 60 | 363.6 / 309 / 406 | 0 |
| manufacturing | AGGREGATE | 93 | 93 | 0 | 93 | 93 | 0 | 0 | 0 | 0 | 57 | 9.3 / 4 / 15 | 2 |
| manufacturing | ARITHMETIC | 3965 | 3636 | 329 | 3636 | 3092 | 0 | 0 | 0 | 0 | 60 | 309.2 / 251 / 364 | 0 |
| staffing_services | COPY | 3772 | 3445 | 327 | 3445 | 3445 | 0 | 0 | 0 | 0 | 60 | 344.5 / 291 / 398 | 0 |
| staffing_services | AGGREGATE | 2087 | 2087 | 0 | 2087 | 2087 | 0 | 0 | 0 | 0 | 60 | 208.7 / 37 / 310 | 0 |
| staffing_services | ARITHMETIC | 3772 | 3445 | 327 | 3445 | 0 | 0 | 0 | 0 | 0 | 60 | 0 / 0 / 0 | 10 |

Out-of-scope cells (invoice date outside the audited fiscal year), for contrast:

| Industry | Family | Out of scope | Out of scope: mappable | Out of scope: unmapped | of which NO_OPERAND_RECORD |
|---|---|---:|---:|---:|---:|
| manufacturing | COPY | 329 | 329 | 0 | 0 |
| manufacturing | ARITHMETIC | 329 | 0 | 329 | 329 |
| staffing_services | COPY | 327 | 0 | 327 | 327 |
| staffing_services | ARITHMETIC | 327 | 327 | 0 | 0 |

Shortcut rate (CR-02 definition, see `PACK_FUNNEL_DEV.md`) over the mappable, not degenerate cells of the whole eligible pool:

| Industry | Family | Scope | Cells scanned | Shortcut: other record | rate | of which in a different document or sheet | rate |
|---|---|---|---:|---:|---:|---:|---:|
| manufacturing | COPY | in scope | 3636 | 3636 | 100.0% | 3636 | 100.0% |
| manufacturing | COPY | all | 3965 | 3636 | 91.7% | 3636 | 91.7% |
| manufacturing | AGGREGATE | in scope | 93 | 3 | 3.2% | 3 | 3.2% |
| manufacturing | AGGREGATE | all | 93 | 3 | 3.2% | 3 | 3.2% |
| manufacturing | ARITHMETIC | in scope | 3092 | 3092 | 100.0% | 3092 | 100.0% |
| manufacturing | ARITHMETIC | all | 3092 | 3092 | 100.0% | 3092 | 100.0% |
| staffing_services | COPY | in scope | 3445 | 2487 | 72.2% | 0 | 0.0% |
| staffing_services | COPY | all | 3445 | 2487 | 72.2% | 0 | 0.0% |
| staffing_services | AGGREGATE | in scope | 2087 | 2087 | 100.0% | 2087 | 100.0% |
| staffing_services | AGGREGATE | all | 2087 | 2087 | 100.0% | 2087 | 100.0% |
