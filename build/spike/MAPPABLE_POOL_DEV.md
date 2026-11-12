# P-GEN-1 C1: how many eligible cells can be given a displayed-operand pack (DEV, counts only)

Information for the coordinator. Part B's kept set is unchanged. All structurally eligible cells (per-binder cap lifted) are run through the same display check as the packs. "Mappable" means the declared operands are displayed under the numeric rule (CR-03); the degenerate ARITHMETIC tag follows CR-04.

| Industry | Family | Eligible | Mappable | Mappable, not degenerate | Unmapped | NO_OPERAND_RECORD | OPERAND_VALUE_MISMATCH | OPERAND_COUNT_MISMATCH | Mappable-not-degenerate per binder (mean / min / max) | Binders with < 6 | Cells if the first six MAPPABLE per binder were kept |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| manufacturing | COPY | 3965 | 3965 | 3965 | 0 | 0 | 0 | 0 | 396.5 / 342 / 438 | 0 | 60 |
| manufacturing | ARITHMETIC | 3965 | 3636 | 3092 | 329 | 329 | 0 | 0 | 309.2 / 251 / 364 | 0 | 60 |
| manufacturing | AGGREGATE | 93 | 93 | 93 | 0 | 0 | 0 | 0 | 9.3 / 4 / 15 | 2 | 57 |
| staffing_services | COPY | 3772 | 3445 | 3445 | 327 | 327 | 0 | 0 | 344.5 / 291 / 398 | 0 | 60 |
| staffing_services | ARITHMETIC | 3772 | 3772 | 0 | 0 | 0 | 0 | 0 | 0 / 0 / 0 | 10 | 0 |
| staffing_services | AGGREGATE | 2087 | 2087 | 2087 | 0 | 0 | 0 | 0 | 208.7 / 37 / 310 | 0 | 60 |

Shortcut rate (CR-02 definition, see `PACK_FUNNEL_DEV.md`) over the mappable, not degenerate cells of the whole eligible pool:

| Industry | Family | Mappable, not degenerate | Shortcut: other record | rate | of which in a different document or sheet | rate | Shortcut: incl. operand records | rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| manufacturing | COPY | 3965 | 3636 | 91.7% | 3636 | 91.7% | 3965 | 100.0% |
| manufacturing | ARITHMETIC | 3092 | 3092 | 100.0% | 3092 | 100.0% | 3092 | 100.0% |
| manufacturing | AGGREGATE | 93 | 3 | 3.2% | 3 | 3.2% | 3 | 3.2% |
| staffing_services | COPY | 3445 | 2487 | 72.2% | 0 | 0.0% | 3445 | 100.0% |
| staffing_services | ARITHMETIC | 0 | 0 | 0.0% | 0 | 0.0% | 0 | 0.0% |
| staffing_services | AGGREGATE | 2087 | 2087 | 100.0% | 2087 | 100.0% | 2087 | 100.0% |

Unmapped revenue cells by the fiscal year of their invoice date (the register of the year ended December 31, 2025 also lists invoices dated in the prior and the next year):

| Industry | Family | Unmapped, invoice date outside the fiscal year | Unmapped, invoice date inside the fiscal year |
|---|---|---:|---:|
| manufacturing | ARITHMETIC | 329 | 0 |
| staffing_services | COPY | 327 | 0 |
