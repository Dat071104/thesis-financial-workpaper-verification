"""Offline arithmetic only; fixed hypothetical constants, no evaluation-data reads.

Run: python evidence/REDTEAM_2026-11-01/cross_review_sol/workers/measurement/recompute.py
Writes only NUMBERS.json beside this script. Python standard library only.
"""

import json
import math
from pathlib import Path


def binom_cdf(k, n, p):
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    return sum(math.comb(n, j) * p**j * (1 - p) ** (n - j) for j in range(k + 1))


def cp_upper(k, n, delta):
    """One-sided 1-delta CP upper bound: BinCDF(k; n, u)=delta."""
    if k == n:
        return 1.0
    if k == 0:
        return -math.expm1(math.log(delta) / n)
    low, high = 0.0, 1.0
    for _ in range(100):
        middle = (low + high) / 2
        if binom_cdf(k, n, middle) > delta:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def cp_lower(k, n, delta):
    return 1 - cp_upper(n - k, n, delta)


def cp_two_sided(k, n, confidence):
    tail = (1 - confidence) / 2
    return [cp_lower(k, n, tail), cp_upper(k, n, tail)]


def min_n(k, tolerance=0.10, delta=0.10):
    return next(n for n in range(max(1, k + 1), 10001) if binom_cdf(k, n, tolerance) <= delta)


def optional_crossing_probability(true_p, tolerance, delta, horizon, checkpoints=None):
    """Exact absorbing Bernoulli recursion; no Monte Carlo simulation."""
    surviving = {0: 1.0}
    crossed = 0.0
    for n in range(1, horizon + 1):
        next_surviving = {}
        for k, probability in surviving.items():
            for next_k, mass in ((k, probability * (1 - true_p)), (k + 1, probability * true_p)):
                next_surviving[next_k] = next_surviving.get(next_k, 0.0) + mass
        surviving = {}
        for k, mass in next_surviving.items():
            test_now = checkpoints is None or n in checkpoints
            if test_now and binom_cdf(k, n, tolerance) <= delta:
                crossed += mass
            else:
                surviving[k] = mass
    assert abs(crossed + sum(surviving.values()) - 1) < 1e-12
    return crossed


def main():
    threshold_52 = max(k for k in range(53) if binom_cdf(k, 52, 0.10) <= 0.10)
    output = {
        "status": "hypothetical arithmetic, not empirical findings",
        "cp_zero_harm_one_sided_90": {str(n): cp_upper(0, n, 0.10) for n in (10, 22, 45)},
        "cp_zero_10_one_sided_95": cp_upper(0, 10, 0.05),
        "cp_zero_196_one_sided_95": cp_upper(0, 196, 0.05),
        "cp_zero_150_one_sided_95": cp_upper(0, 150, 0.05),
        "cp_17_of_34_two_sided_90": cp_two_sided(17, 34, 0.90),
        "cp_23_of_34_two_sided_90": cp_two_sided(23, 34, 0.90),
        "required_repairs_tolerance_10_delta_10": {str(k): min_n(k) for k in (0, 1, 2)},
        "required_zero_repairs_tolerance_05_delta_10": min_n(0, 0.05, 0.10),
        "required_zero_repairs_12_bonferroni_tolerance_10_delta_10": min_n(0, 0.10, 0.10 / 12),
        "fixed_52_at_true_harm_025": {
            "max_allowed_harms": threshold_52,
            "certification_probability": binom_cdf(threshold_52, 52, 0.025),
        },
        "optional_cp_under_true_harm_1001": {
            "check_at_22_38_52": optional_crossing_probability(0.1001, 0.10, 0.10, 52, {22, 38, 52}),
            "check_at_every_n_to_120": optional_crossing_probability(0.1001, 0.10, 0.10, 120),
        },
        "exchangeable_identical_outcomes_counterexample": {
            "true_marginal_harm": 0.20,
            "n": 22,
            "probability_all_zero": 0.80,
            "cp_upper_if_all_zero": cp_upper(0, 22, 0.10),
        },
        "binder_uniform_vs_repair_uniform_counterexample": {
            "binder_uniform_harm": 1 / 100,
            "repair_uniform_harm": 100 / 199,
            "construction": "one binder has 100 harmful repairs; 99 binders have one safe repair each",
        },
        "hypothetical_partial_verification_fix_bound": {
            "initial_verified_errors": 34,
            "judge_flagged_fixes": 17,
            "human_confirmed_fixes": 15,
            "remaining_unverified": 17,
            "valid_cohort_identification_interval": [15 / 34, 32 / 34],
            "true_fixes_20_outside_naive_bracket": 20 / 34,
        },
        "break_even_KR_at_CR_040": {str(p): p * 0.40 / (1 - p) for p in (0.01, 0.03, 0.13)},
        "two_dates_per_stem_toy_exact_two_sided_sign_test": {
            "six_discordant_items_from_three_stems_naive_p": 2 / (2**6),
            "three_independent_discordant_stems_p": 2 / (2**3),
        },
    }
    assert min_n(0) == 22 and min_n(0, 0.05) == 45
    assert cp_upper(0, 22, 0.10) <= 0.10 < cp_upper(0, 21, 0.10)
    assert cp_lower(23, 34, 0.05) > 0.5 >= cp_lower(22, 34, 0.05)
    assert output["optional_cp_under_true_harm_1001"]["check_at_22_38_52"] > 0.10
    destination = Path(__file__).with_name("NUMBERS.json")
    destination.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
