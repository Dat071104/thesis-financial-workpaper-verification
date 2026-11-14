# Part D checker assay: HELD-OUT CR-06

Cases: 752. False support means a wrong claim was accepted; false reject means a genuine cited value was rejected.

| Checker | Wrong accepted / wrong cases | Rate | Genuine rejected / genuine cases | Rate |
|---|---:|---:|---:|---:|
| v1 | 376 / 594 | 63.3% | 0 / 158 | 0.0% |
| v1.5 | 0 / 594 | 0.0% | 49 / 158 | 31.0% |
| v2 | 0 / 594 | 0.0% | 0 / 158 | 0.0% |

| Checker | Case type | Truth | Errors / cases | Rate |
|---|---|---|---:|---:|
| v1 | far_label | wrong | 109 / 109 | 100.0% |
| v1 | nearby_number | wrong | 109 / 109 | 100.0% |
| v1 | real_operand | genuine | 0 / 49 | 0.0% |
| v1 | real_support | genuine | 0 / 109 | 0.0% |
| v1 | single_input | wrong | 49 / 49 | 100.0% |
| v1 | wrong_account | wrong | 0 / 109 | 0.0% |
| v1 | wrong_column | wrong | 109 / 109 | 100.0% |
| v1 | wrong_period | wrong | 0 / 109 | 0.0% |
| v1.5 | far_label | wrong | 0 / 109 | 0.0% |
| v1.5 | nearby_number | wrong | 0 / 109 | 0.0% |
| v1.5 | real_operand | genuine | 0 / 49 | 0.0% |
| v1.5 | real_support | genuine | 49 / 109 | 45.0% |
| v1.5 | single_input | wrong | 0 / 49 | 0.0% |
| v1.5 | wrong_account | wrong | 0 / 109 | 0.0% |
| v1.5 | wrong_column | wrong | 0 / 109 | 0.0% |
| v1.5 | wrong_period | wrong | 0 / 109 | 0.0% |
| v2 | far_label | wrong | 0 / 109 | 0.0% |
| v2 | nearby_number | wrong | 0 / 109 | 0.0% |
| v2 | real_operand | genuine | 0 / 49 | 0.0% |
| v2 | real_support | genuine | 0 / 109 | 0.0% |
| v2 | single_input | wrong | 0 / 49 | 0.0% |
| v2 | wrong_account | wrong | 0 / 109 | 0.0% |
| v2 | wrong_column | wrong | 0 / 109 | 0.0% |
| v2 | wrong_period | wrong | 0 / 109 | 0.0% |

Cases are deterministic constructions from displayed eight-record packs. `real_operand` is a genuine cited operand value, not the target aggregate. `wrong_column` changes the requested column; `nearby_number` adds an adjacent decoy field with the same number; `wrong_account` and `wrong_period` alter the claim, while source period context stays fixed. `far_label` supplies the target key in distant title context around a distractor row. This measures the stated failure modes on synthetic FAB packs, not a population rate for live audit work.

v1.5 supports VALUE only; rejection of genuine COMPUTED results is counted as false rejection. v2 supports both VALUE and COMPUTED. Full cases and decisions are local under `spike_out/checker/` and are not committed.
