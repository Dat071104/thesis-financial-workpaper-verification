# T0-R2: Tied optimal R+/R− completions in G2 (2026-10-29)

> **Written by:** Claude (plan owner), 2026-10-29, before any G2 data exists. **Applies to:** T0 run `runs\FAB_D4_T0_2026-10-29\`.
> **Status:** clarification of PREREG `23` §5.6 step 3 ("UNRESOLVED or missing labels never create GO evidence"; R+ and R− decisions differ → INCONCLUSIVE). Not an amendment: no threshold, estimator, CI, weight or route changes.
> **Trigger:** R-VERIFY found that several completions can attain the same optimal point estimate (R+ or R−) yet give different LB80 / gate decisions.

## Rule

1. **Irrelevant ties.** Tied completions that give every item the same (n_i, e_i) (n = d for R-M, f for R-MR) give identical estimates and CIs. Break them deterministically: choose the lexicographically smallest 0/1 tuple (z0, zR, zF) per item, items in sorted (task_id, criterion_id) order.
2. **Relevant ties.** If tied optimal completions differ in some item's (n_i, e_i), the decision of that scenario (R+ or R−) is evaluated over the tied set:
   - if the number of distinct per-task (n̂_t, ê_t) vectors in the tied set is ≤ 4096, evaluate the **full gate** (point estimate, CI of §5.5 with its registered seed and replicates, §5.7 conditions) on every one;
   - otherwise evaluate it on two deterministic extremes: **max-e** (break each tie toward larger e_i, then larger n_i) and **min-e** (toward smaller e_i, then smaller n_i).
3. **Decision.** All evaluated completions give the same gate decision → that is the scenario's decision. They differ → treat as "R+ and R− decisions differ" under §5.6 step 3 → the route is **INCONCLUSIVE** (never GO).
4. **Reporting.** Report per route and scenario: λ* (the optimal ratio), number of items with relevant ties, number of completions evaluated, and whether the tie rule changed any decision.
5. **Verification.** R-VERIFY applies the same rule independently, before reading R-EVAL's gate numbers.

## Note (INFERENCE)

Relevant ties can arise only when λ* equals the contribution ratio of a tied per-item choice, i.e. essentially λ* ∈ {−1, 0, 1}. At λ* = 0 the point condition Ĥ_CR / Ĝ_R ≥ 0.05 already fails in every tied completion, so the decision cannot change. The rule exists for completeness and for the rare λ* = ±1 case.
