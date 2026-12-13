import numpy as np
import pandas as pd
import pytest

from engine.features.adx import adx, wilder_smooth


def test_wilder_smooth_matches_the_recursive_definition_by_hand():
    series = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
    result = wilder_smooth(series, period=3)
    # First smoothed value = simple sum of the first `period` observations.
    assert result.iloc[2] == 1.0 + 2.0 + 3.0
    # Each subsequent value = prev - prev/period + current.
    expected_3 = result.iloc[2] - result.iloc[2] / 3 + 4.0
    assert result.iloc[3] == pytest.approx(expected_3)


def test_wilder_smooth_is_nan_before_enough_history_exists():
    series = pd.Series([1.0, 2.0])
    result = wilder_smooth(series, period=5)
    assert result.isna().all()


def test_adx_is_higher_for_a_strong_monotonic_trend_than_an_oscillating_series():
    n = 100
    trend_close = pd.Series(np.linspace(100, 200, n))
    trend_high = trend_close + 1.0
    trend_low = trend_close - 1.0

    # Deterministic, genuinely non-trending oscillation (a sine wave) -- no
    # randomness, so this comparison can never be flaky across runs/seeds.
    choppy_close = pd.Series(100 + 2 * np.sin(np.linspace(0, 20 * np.pi, n)))
    choppy_high = choppy_close + 1.0
    choppy_low = choppy_close - 1.0

    trend_adx = adx(trend_high, trend_low, trend_close, period=14).dropna()
    choppy_adx = adx(choppy_high, choppy_low, choppy_close, period=14).dropna()

    assert trend_adx.mean() > choppy_adx.mean()


def test_adx_first_valid_value_appears_at_period_minus_one():
    """Verified empirically before writing this assertion (not assumed): for
    a clean, no-upstream-NaN input, wilder_smooth's own warmup (period-1
    bars) is the only NaN-producing step here, because pandas' default
    skipna=True on the TR max() and the NaN-comparisons-are-False behavior
    of the +DM/-DM np.where conditions mean the first bar's TR/DM are not
    NaN, and wilder_smooth's nansum-based first value doesn't require a
    second full warmup pass -- so ADX's own leading-NaN count is `period-1`,
    not `2*period` as a naive reading of the docstring might suggest."""
    n = 50
    close = pd.Series(np.linspace(100, 110, n))
    result = adx(close + 1, close - 1, close, period=14)
    assert result.iloc[:13].isna().all()
    assert result.iloc[13:].notna().all()
