# Analysis interface

Only synthetic data were used by the builder. The later authorized analyst owns all real outcomes. The builder never consumes evaluator files.

Per-task inference accepts matched vectors `d_t` (paired difference in correction counts) and `e_t` (eligible PRE errors). KR uses paired corruption counts and eligible PRE-correct counts. Average repeated-run counts within task before inference. A zero denominator must have zero numerator; all-zero denominators yield an explicit undefined result. Criteria are not independent samples.

An analyst CSV adapter should supply `task_id, contrast, repetition, numerator_difference, eligible_denominator, endpoint`. Eligibility must already be common to the contrast; no missing outcome is imputed to zero. Task-cluster resampling preserves all instances within task. The functions accept arrays directly and perform no file discovery.

`sign_flip` returns the ratio-of-sums estimate, exact/Monte Carlo flag, number of flips and one-sided p. `inversion_ci` inverts the same sign-flip test using subset-ratio order statistics. `cluster_bootstrap` returns the percentile sensitivity interval and reports zero-denominator draws. `holm` adjusts only the explicitly supplied hypothesis family. `e4_label` applies configured MME/NIM and the later severity amendment; `h2_correction_eligible` reflects ruling14 A3-04 and ruling18 A4-03. No G2 gate is implemented.

`params.yaml` is the only method-parameter file. Its G2 entries are cited reference metadata for T0, not an executable gate. Current amendment precedence is recorded in DEVIATIONS.md. The synthetic power engine declares baseline rates, task variance, within-task repetition dependence, human-error model, route eligibility, instance count, scientific costs and severe-harm assumptions. Its synthetic illustration is not a measured power estimate for the thesis. Final v2-C planning must provide the actual allowed aggregate inputs and all family-specific alternatives; no alpha transfers between families.

Build-side audit labels use `item_id, grader_id, scope, support_label, gate_passed`; `support_label` is SUPPORTED or UNSUPPORTED. Alignment labels are MATCHED or MISMATCHED. Missing labels remain missing. The evidence packet samples REPAIR blocks as prescribed; a separate labeled rejected-block sample is needed to estimate a genuine false-reject rate. No false-reject estimate may be inferred from a repair-only sample.
