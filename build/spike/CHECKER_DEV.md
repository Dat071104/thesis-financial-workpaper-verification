# Part D checker assay: DEV CR-06

Cases: 1656. False support means a wrong claim was accepted; false reject means a genuine cited value was rejected.

| Checker | Wrong accepted / wrong cases | Rate | Genuine rejected / genuine cases | Rate |
|---|---:|---:|---:|---:|
| v1 | 828 / 1302 | 63.6% | 0 / 354 | 0.0% |
| v1.5 | 0 / 1302 | 0.0% | 117 / 354 | 33.1% |
| v2 | 0 / 1302 | 0.0% | 0 / 354 | 0.0% |

| Checker | Case type | Truth | Errors / cases | Rate |
|---|---|---|---:|---:|
| v1 | far_label | wrong | 237 / 237 | 100.0% |
| v1 | nearby_number | wrong | 237 / 237 | 100.0% |
| v1 | real_operand | genuine | 0 / 117 | 0.0% |
| v1 | real_support | genuine | 0 / 237 | 0.0% |
| v1 | single_input | wrong | 117 / 117 | 100.0% |
| v1 | wrong_account | wrong | 0 / 237 | 0.0% |
| v1 | wrong_column | wrong | 237 / 237 | 100.0% |
| v1 | wrong_period | wrong | 0 / 237 | 0.0% |
| v1.5 | far_label | wrong | 0 / 237 | 0.0% |
| v1.5 | nearby_number | wrong | 0 / 237 | 0.0% |
| v1.5 | real_operand | genuine | 0 / 117 | 0.0% |
| v1.5 | real_support | genuine | 117 / 237 | 49.4% |
| v1.5 | single_input | wrong | 0 / 117 | 0.0% |
| v1.5 | wrong_account | wrong | 0 / 237 | 0.0% |
| v1.5 | wrong_column | wrong | 0 / 237 | 0.0% |
| v1.5 | wrong_period | wrong | 0 / 237 | 0.0% |
| v2 | far_label | wrong | 0 / 237 | 0.0% |
| v2 | nearby_number | wrong | 0 / 237 | 0.0% |
| v2 | real_operand | genuine | 0 / 117 | 0.0% |
| v2 | real_support | genuine | 0 / 237 | 0.0% |
| v2 | single_input | wrong | 0 / 117 | 0.0% |
| v2 | wrong_account | wrong | 0 / 237 | 0.0% |
| v2 | wrong_column | wrong | 0 / 237 | 0.0% |
| v2 | wrong_period | wrong | 0 / 237 | 0.0% |

Cases are deterministic constructions from displayed eight-record packs. `real_operand` is a genuine cited operand value, not the target aggregate. `wrong_column` changes the requested column; `nearby_number` adds an adjacent decoy field with the same number; `wrong_account` and `wrong_period` alter the claim, while source period context stays fixed. `far_label` supplies the target key in distant title context around a distractor row. This measures the stated failure modes on synthetic FAB packs, not a population rate for live audit work.

v1.5 supports VALUE only; rejection of genuine COMPUTED results is counted as false rejection. v2 supports both VALUE and COMPUTED. Full cases and decisions are local under `spike_out/checker/` and are not committed.
