import random

import pytest

from engine.features.markout import PendingMarkout
from engine.features.significance import (
    block_bootstrap_correlation,
    block_bootstrap_difference,
    block_bootstrap_mean,
    ordered_values_for_horizon,
)
from engine.canonical import CanonicalSide


def test_block_bootstrap_mean_point_estimate_matches_simple_mean():
    values = [1.0, 2.0, 3.0, 4.0, 5.0]
    result = block_bootstrap_mean(values, block_size=2, n_bootstrap=500)
    assert result.point_estimate == sum(values) / len(values)


def test_block_bootstrap_mean_rejects_null_for_a_clear_signal():
    rng = random.Random(42)
    # true mean 10, small noise -- an unambiguous, strongly nonzero signal
    values = [10.0 + rng.gauss(0, 0.5) for _ in range(200)]
    result = block_bootstrap_mean(values, block_size=5, n_bootstrap=1000)
    assert result.significant_at_05
    assert result.ci_low > 0  # CI shouldn't even come close to containing 0


def test_block_bootstrap_mean_does_not_reject_null_for_exactly_symmetric_data():
    # deterministic, exact mean 0.0 -- no randomness in the input data at
    # all, so the bootstrap distribution must be centered exactly at 0
    # and cannot reject H0: mean=0 (avoids relying on a random draw
    # happening to be "not significant," which would make the test flaky).
    values = [-1.0, 1.0] * 100
    result = block_bootstrap_mean(values, block_size=4, n_bootstrap=1000)
    assert result.point_estimate == 0.0
    assert not result.significant_at_05
    assert result.ci_low <= 0.0 <= result.ci_high


def test_block_bootstrap_mean_is_reproducible_with_fixed_seed():
    values = [1.0, 5.0, 2.0, 8.0, 3.0, 9.0, 4.0, 7.0] * 10
    r1 = block_bootstrap_mean(values, block_size=3, n_bootstrap=500, seed=7)
    r2 = block_bootstrap_mean(values, block_size=3, n_bootstrap=500, seed=7)
    assert r1.ci_low == r2.ci_low
    assert r1.ci_high == r2.ci_high
    assert r1.p_value == r2.p_value


def test_block_bootstrap_mean_rejects_invalid_block_size():
    with pytest.raises(ValueError):
        block_bootstrap_mean([1.0, 2.0], block_size=0)


def test_block_bootstrap_mean_rejects_empty_input():
    with pytest.raises(ValueError):
        block_bootstrap_mean([], block_size=1)


def test_block_bootstrap_mean_handles_block_size_larger_than_sample():
    # should clamp rather than error -- a small real sample (e.g. the
    # sticky cohort in reports/PHASE5_H22_QUEUE_PROMOTION_RESULTS.md, N~165)
    # with a block size chosen for a much larger cohort must still work.
    values = [1.0, 2.0, 3.0]
    result = block_bootstrap_mean(values, block_size=100, n_bootstrap=200)
    assert result.block_size == 3
    assert result.point_estimate == 2.0


def test_block_bootstrap_difference_detects_a_clear_gap():
    rng = random.Random(1)
    a = [5.0 + rng.gauss(0, 0.5) for _ in range(150)]   # e.g. "sticky" cohort
    b = [-3.0 + rng.gauss(0, 0.5) for _ in range(150)]  # e.g. "pulled" cohort
    result = block_bootstrap_difference(a, b, block_size_a=5, block_size_b=5, n_bootstrap=1000)
    assert result.point_estimate == pytest.approx(8.0, abs=1.0)
    assert result.significant_at_05
    assert result.ci_low > 0


def test_block_bootstrap_difference_does_not_reject_when_samples_are_identical():
    values = [-1.0, 1.0] * 50
    result = block_bootstrap_difference(values, values, block_size_a=4, block_size_b=4, n_bootstrap=500)
    assert result.point_estimate == 0.0
    assert not result.significant_at_05


def test_block_bootstrap_correlation_detects_a_clear_relationship():
    rng = random.Random(3)
    xs = [rng.gauss(0, 1) for _ in range(200)]
    ys = [x * 2.0 + rng.gauss(0, 0.2) for x in xs]  # strong, near-linear relationship
    result = block_bootstrap_correlation(xs, ys, block_size=5, n_bootstrap=1000)
    assert result.point_estimate > 0.9
    assert result.significant_at_05
    assert result.ci_low > 0


def test_block_bootstrap_correlation_does_not_reject_null_for_unrelated_series():
    rng = random.Random(4)
    xs = [rng.gauss(0, 1) for _ in range(200)]
    ys = [rng.gauss(0, 1) for _ in range(200)]  # independently drawn, no relationship
    result = block_bootstrap_correlation(xs, ys, block_size=5, n_bootstrap=1000)
    assert abs(result.point_estimate) < 0.3
    assert not result.significant_at_05


def test_block_bootstrap_correlation_preserves_pairing_not_marginals():
    # a perfectly matched pair (x, y=x) block-shuffled together must
    # still show correlation ~1.0 -- the SAME block starts are applied to
    # both series, so the pairing survives resampling
    xs = [float(i % 7) for i in range(140)]
    ys = list(xs)
    result = block_bootstrap_correlation(xs, ys, block_size=6, n_bootstrap=500)
    assert result.point_estimate == pytest.approx(1.0)
    for c in [result.ci_low, result.ci_high]:
        assert c == pytest.approx(1.0, abs=1e-6)


def test_block_bootstrap_correlation_is_reproducible_with_fixed_seed():
    xs = [1.0, 5.0, 2.0, 8.0, 3.0, 9.0, 4.0, 7.0] * 10
    ys = [8.0, 1.0, 6.0, 2.0, 7.0, 3.0, 5.0, 4.0] * 10
    r1 = block_bootstrap_correlation(xs, ys, block_size=3, n_bootstrap=500, seed=7)
    r2 = block_bootstrap_correlation(xs, ys, block_size=3, n_bootstrap=500, seed=7)
    assert r1.ci_low == r2.ci_low
    assert r1.ci_high == r2.ci_high
    assert r1.p_value == r2.p_value


def test_block_bootstrap_correlation_rejects_mismatched_lengths():
    with pytest.raises(ValueError):
        block_bootstrap_correlation([1.0, 2.0], [1.0], block_size=1)


def test_block_bootstrap_correlation_rejects_constant_series():
    with pytest.raises(ValueError):
        block_bootstrap_correlation([1.0, 1.0, 1.0], [1.0, 2.0, 3.0], block_size=1)


def test_block_bootstrap_correlation_rejects_invalid_block_size():
    with pytest.raises(ValueError):
        block_bootstrap_correlation([1.0, 2.0], [3.0, 4.0], block_size=0)


def _pm(fill_ts, value, label="1s"):
    pm = PendingMarkout(fill_ts=fill_ts, fill_price=100.0, side=CanonicalSide.BID, instrument_id=1)
    pm.results[label] = value
    return pm


def test_ordered_values_for_horizon_sorts_by_fill_ts_and_skips_unresolved():
    pool = [_pm(300, 3.0), _pm(100, 1.0), _pm(200, 2.0), _pm(400, None)]
    pool[3].results["1s"] = None
    values = ordered_values_for_horizon(pool, "1s")
    assert values == [1.0, 2.0, 3.0]
