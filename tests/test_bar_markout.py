import pandas as pd

from engine.features.bar_markout import compute_bar_markouts


def test_markout_is_signed_favorably_for_the_signals_own_side():
    idx = pd.date_range("2024-01-01", periods=10, freq="min")
    close = pd.Series([100.0 + i for i in range(10)], index=idx)  # steadily rising
    signal_idx = idx[[0]]
    long_side = pd.Series([1], index=signal_idx)
    short_side = pd.Series([-1], index=signal_idx)

    long_pm = compute_bar_markouts(signal_idx, long_side, close, {"5m": 5})
    short_pm = compute_bar_markouts(signal_idx, short_side, close, {"5m": 5})

    assert long_pm[0].results["5m"] == 5.0    # price rose 5 points -- favorable for a long
    assert short_pm[0].results["5m"] == -5.0  # the same rise is unfavorable for a short


def test_markout_is_none_when_the_horizon_extends_past_available_data():
    idx = pd.date_range("2024-01-01", periods=5, freq="min")
    close = pd.Series([100.0, 101.0, 102.0, 103.0, 104.0], index=idx)
    signal_idx = idx[[4]]  # the last bar -- no room for a forward horizon
    side = pd.Series([1], index=signal_idx)

    pm = compute_bar_markouts(signal_idx, side, close, {"5m": 5})
    assert pm[0].results["5m"] is None  # right-censored, never fabricated


def test_signal_timestamps_not_present_in_the_close_series_are_silently_skipped():
    idx = pd.date_range("2024-01-01", periods=5, freq="min")
    close = pd.Series([100.0, 101.0, 102.0, 103.0, 104.0], index=idx)
    bogus_idx = pd.DatetimeIndex(["2024-06-01"])
    side = pd.Series([1], index=bogus_idx)

    pm = compute_bar_markouts(bogus_idx, side, close, {"1m": 1})
    assert pm == []
