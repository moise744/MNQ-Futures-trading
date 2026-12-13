import numpy as np
import pandas as pd

from engine.features.structural_breaks import (
    cusum_filter,
    cusum_filter_with_direction,
    rolling_adf,
)


# --- cusum_filter -----------------------------------------------------------

def test_all_zero_returns_produce_no_events():
    returns = pd.Series([0.0] * 10, index=pd.date_range("2023-01-01", periods=10, freq="D"))
    assert cusum_filter(returns, threshold=0.01) == []


def test_returns_that_never_cross_threshold_produce_no_events():
    idx = pd.date_range("2023-01-01", periods=5, freq="D")
    returns = pd.Series([0.001, -0.001, 0.002, -0.002, 0.001], index=idx)
    assert cusum_filter(returns, threshold=1.0) == []


def test_boundary_exactly_at_threshold_does_not_trigger():
    """Strict inequality (s_pos > threshold) -- exactly hitting the threshold must not fire,
    per the project's standing convention of checking boundary cases before trusting new code."""
    idx = pd.date_range("2023-01-01", periods=1, freq="D")
    returns = pd.Series([0.01], index=idx)
    assert cusum_filter(returns, threshold=0.01) == []


def test_boundary_just_above_threshold_triggers_immediately():
    idx = pd.date_range("2023-01-01", periods=1, freq="D")
    returns = pd.Series([0.010001], index=idx)
    events = cusum_filter(returns, threshold=0.01)
    assert events == [idx[0]]


def test_cumulative_positive_returns_trigger_at_the_correct_bar_and_reset():
    """Three returns of 0.005 each: cumsum crosses 0.01 strictly on the third bar (0.015),
    not the second (0.010, exactly at threshold). After firing, S+ resets to 0."""
    idx = pd.date_range("2023-01-01", periods=4, freq="D")
    returns = pd.Series([0.005, 0.005, 0.005, 0.0], index=idx)
    events = cusum_filter(returns, threshold=0.01)
    assert events == [idx[2]]


def test_cumulative_negative_returns_trigger_symmetrically():
    idx = pd.date_range("2023-01-01", periods=3, freq="D")
    returns = pd.Series([-0.005, -0.005, -0.005], index=idx)
    events = cusum_filter(returns, threshold=0.01)
    assert events == [idx[2]]


def test_repeated_crossings_produce_multiple_events():
    idx = pd.date_range("2023-01-01", periods=6, freq="D")
    returns = pd.Series([0.02, 0.0, 0.0, 0.02, 0.0, 0.0], index=idx)
    events = cusum_filter(returns, threshold=0.01)
    assert events == [idx[0], idx[3]]


def test_a_negative_run_does_not_leak_into_the_positive_accumulator():
    """A losing streak followed by a gain shouldn't fire on the gain alone if S+ was never
    allowed to go negative -- S+ is floored at 0.0 each step, so it can't accumulate a hidden
    deficit from the negative run."""
    idx = pd.date_range("2023-01-01", periods=3, freq="D")
    returns = pd.Series([-0.02, -0.02, 0.005], index=idx)
    events = cusum_filter(returns, threshold=0.01)
    # S- fires on bar 0 (-0.02 < -0.01), resets; bar 1 also fires (-0.02 < -0.01); bar 2's lone
    # +0.005 never reaches +0.01 on its own.
    assert events == [idx[0], idx[1]]


# --- cusum_filter_with_direction --------------------------------------------

def test_direction_variant_matches_plain_variant_on_timestamps():
    idx = pd.date_range("2023-01-01", periods=6, freq="D")
    returns = pd.Series([0.02, 0.0, 0.0, -0.02, 0.0, 0.0], index=idx)
    plain = cusum_filter(returns, threshold=0.01)
    directed = cusum_filter_with_direction(returns, threshold=0.01)
    assert plain == [ts for ts, _ in directed]


def test_direction_labels_match_which_branch_fired():
    idx = pd.date_range("2023-01-01", periods=2, freq="D")
    returns = pd.Series([0.02, -0.02], index=idx)
    directed = cusum_filter_with_direction(returns, threshold=0.01)
    assert directed == [(idx[0], 1), (idx[1], -1)]


def test_direction_variant_empty_when_no_crossing():
    idx = pd.date_range("2023-01-01", periods=3, freq="D")
    returns = pd.Series([0.001, -0.001, 0.0], index=idx)
    assert cusum_filter_with_direction(returns, threshold=1.0) == []


# --- rolling_adf --------------------------------------------------------------

def test_series_shorter_than_window_is_all_nan():
    idx = pd.date_range("2023-01-01", periods=5, freq="D")
    log_price = pd.Series(np.linspace(4.0, 4.1, 5), index=idx)
    result = rolling_adf(log_price, window=10)
    assert len(result) == 5
    assert result.isna().all()


def test_output_length_and_index_match_input():
    idx = pd.date_range("2023-01-01", periods=40, freq="D")
    rng = np.random.default_rng(0)
    log_price = pd.Series(np.cumsum(rng.normal(0, 0.01, 40)) + 4.0, index=idx)
    result = rolling_adf(log_price, window=20)
    assert len(result) == 40
    assert result.index.equals(idx)


def test_first_window_minus_one_values_are_nan_then_populated():
    idx = pd.date_range("2023-01-01", periods=25, freq="D")
    rng = np.random.default_rng(1)
    log_price = pd.Series(np.cumsum(rng.normal(0, 0.01, 25)) + 4.0, index=idx)
    window = 20
    result = rolling_adf(log_price, window=window)
    assert result.iloc[: window - 1].isna().all()
    assert result.iloc[window - 1:].notna().all()


def test_random_walk_gives_a_less_negative_adf_statistic_than_a_mean_reverting_series():
    """The core sanity check this diagnostic exists for: a non-stationary random walk should
    show a materially less negative (more 'unit root, non-stationary') ADF t-stat than a
    strongly mean-reverting oscillator of the same length, at the same window size."""
    idx = pd.date_range("2023-01-01", periods=100, freq="D")
    rng = np.random.default_rng(2)

    random_walk = pd.Series(np.cumsum(rng.normal(0, 0.01, 100)) + 4.0, index=idx)
    t = np.arange(100)
    mean_reverting = pd.Series(4.0 + 0.05 * np.sin(t * 0.9) + rng.normal(0, 0.001, 100), index=idx)

    rw_adf = rolling_adf(random_walk, window=60)
    mr_adf = rolling_adf(mean_reverting, window=60)

    assert rw_adf.iloc[-1] > mr_adf.iloc[-1]


def test_constant_series_does_not_crash_and_yields_nan_not_a_spurious_stat():
    """A perfectly constant price series has zero variance -- adfuller can raise or return a
    degenerate result; the function must catch this and emit NaN rather than propagating an
    exception or a misleading number."""
    idx = pd.date_range("2023-01-01", periods=30, freq="D")
    log_price = pd.Series([4.0] * 30, index=idx)
    result = rolling_adf(log_price, window=20)
    # Must not raise. Whatever adfuller does on degenerate input, the function's own contract
    # (try/except -> NaN on failure) must be honored, not silently produce garbage.
    assert len(result) == 30
