"""Stage 6 checks use invented criterion outcomes and hand calculations only."""

import pytest

from d4.analysis.inference import cluster_bootstrap, metrics, sign_flip
from d4.analysis.simulation import coverage_simulation


def test_hand_computed_small_example_matches_reported_rates():
    # Three originally wrong criteria followed by two originally correct ones.
    z0 = [0, 0, 0, 1, 1]
    zr = [0, 1, 0, 0, 1]
    zf = [1, 0, 1, 1, 1]
    zx = [1, 1, 0, 1, 1]

    result = metrics(z0, zr, zf, zx)

    assert result["FFP"] == pytest.approx(2 / 3)
    assert result["H_CR"] == pytest.approx(1 / 3)
    assert result["FSRM_count"] == 2
    assert result["G_R"] == pytest.approx(2 / 3)
    assert result["REVERT_RISK"] == 1
    assert result["KR_RECOV"] == 1


def test_same_seed_reproduces_sign_flip_and_task_bootstrap():
    # Seventeen invented tasks force the documented Monte Carlo sign-flip path.
    differences = [1, -1, 2] * 5 + [1, 2]
    exposures = [3, 2, 4] * 5 + [3, 4]
    first = sign_flip(differences, exposures)
    assert not first["exact"]
    assert first["flips"] >= 100_000
    assert first == sign_flip(differences, exposures)
    assert cluster_bootstrap(differences[:3], exposures[:3]) == cluster_bootstrap(
        differences[:3], exposures[:3]
    )


def test_exact_sign_flip_on_two_positive_tasks():
    # Of four equally likely sign patterns, only ++ reaches the observed sum.
    result = sign_flip([1, 1], [1, 1])
    assert result["p"] == pytest.approx(0.25)


@pytest.mark.parametrize(
    ("z0", "zr", "zf", "zx"),
    [
        ([1, 1], [1, 1], [1, 1], [1, 1]),  # Zero original errors.
        ([0], [0], [0], [0]),  # Tiny sample.
        ([0, 0], [1, 1], [1, 1], [1, 1]),  # Equal outcomes.
    ],
)
def test_small_and_degenerate_inputs_do_not_invent_successes(z0, zr, zf, zx):
    result = metrics(z0, zr, zf, zx)
    assert result["FSRM_count"] >= 0
    assert result["REVERT_RISK"] >= 0
    assert result["KR_RECOV"] >= 0


def test_synthetic_95_percent_interval_has_at_least_93_percent_coverage():
    result = coverage_simulation(repetitions=2000)
    assert result["coverage"] >= 0.93
