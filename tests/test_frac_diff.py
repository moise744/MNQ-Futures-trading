import numpy as np
import pandas as pd

from engine.features.frac_diff import ffd_weights, frac_diff_ffd


def test_ffd_weights_d_zero_is_the_identity_weight_only():
    weights = ffd_weights(0.0)
    assert weights.tolist() == [1.0]


def test_ffd_weights_d_one_reduces_to_first_differencing_weights():
    weights = ffd_weights(1.0)
    assert weights.tolist() == [1.0, -1.0]


def test_frac_diff_at_d_zero_returns_the_original_series_unchanged():
    series = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0])
    result = frac_diff_ffd(series, d=0.0)
    assert result.tolist() == series.tolist()


def test_frac_diff_at_d_one_reproduces_plain_first_differencing():
    series = pd.Series(np.log([100.0, 102.0, 101.0, 105.0, 103.0]))
    result = frac_diff_ffd(series, d=1.0)
    expected = series.diff()
    pd.testing.assert_series_equal(result, expected, check_names=False)


def test_frac_diff_nans_only_the_warmup_period_then_produces_real_values():
    weights = ffd_weights(0.4)
    series = pd.Series(np.log(100.0 + np.arange(len(weights) + 20, dtype=float)))
    result = frac_diff_ffd(series, d=0.4)
    assert result.iloc[: len(weights) - 1].isna().all()
    assert result.iloc[len(weights) - 1:].notna().all()


def test_frac_diff_returns_all_nan_when_series_is_shorter_than_the_window():
    series = pd.Series([1.0, 2.0, 3.0])  # shorter than d=0.4's weight window
    result = frac_diff_ffd(series, d=0.4)
    assert result.isna().all()
