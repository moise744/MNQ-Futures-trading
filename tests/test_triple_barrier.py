import numpy as np
import pandas as pd

from engine.features.triple_barrier import triple_barrier_labels

IDX = pd.date_range("2024-01-01", periods=10, freq="D")


def _flat_series(prices, highs=None, lows=None):
    close = pd.Series(prices, index=IDX[: len(prices)])
    high = pd.Series(highs if highs is not None else prices, index=close.index)
    low = pd.Series(lows if lows is not None else prices, index=close.index)
    return high, low, close


def test_upper_barrier_touched_first_labels_plus_one():
    prices = [100, 101, 103, 108, 109, 109, 109, 109, 109, 109]  # rises past a ~5% barrier by bar 3
    high, low, close = _flat_series(prices)
    vol = pd.Series([0.02] * len(prices), index=close.index)  # 2% -> barrier ~ 100*exp(0.05)=105.1

    labels = triple_barrier_labels(high, low, close, close.index[:1], vol,
                                    pt_mult=2.5, sl_mult=2.5, max_holding_bars=8)
    assert len(labels) == 1
    lb = labels[0]
    assert lb.label == 1
    assert lb.touch_ts == close.index[3]  # first bar where price (108) clears ~105.1
    assert lb.horizon_bars == 3


def test_lower_barrier_touched_first_labels_minus_one():
    prices = [100, 99, 97, 92, 91, 91, 91, 91, 91, 91]
    high, low, close = _flat_series(prices)
    vol = pd.Series([0.02] * len(prices), index=close.index)

    labels = triple_barrier_labels(high, low, close, close.index[:1], vol,
                                    pt_mult=2.5, sl_mult=2.5, max_holding_bars=8)
    lb = labels[0]
    assert lb.label == -1
    assert lb.touch_ts == close.index[3]


def test_neither_barrier_touched_labels_zero_at_vertical_barrier():
    prices = [100, 100.2, 99.9, 100.1, 100.0, 100.1, 99.95, 100.05, 100.0, 100.0]
    high, low, close = _flat_series(prices)
    vol = pd.Series([0.02] * len(prices), index=close.index)  # wide barriers, never touched

    labels = triple_barrier_labels(high, low, close, close.index[:1], vol,
                                    pt_mult=2.5, sl_mult=2.5, max_holding_bars=5)
    lb = labels[0]
    assert lb.label == 0
    assert lb.horizon_bars == 5
    assert lb.touch_ts == close.index[5]


def test_intrabar_high_low_touch_detected_even_when_close_reverts():
    """The specific bug found and fixed before trusting this module: an
    upper-barrier touch that happened intrabar (visible only in HIGH) but
    reverted before that bar's close must still be detected."""
    close_prices = [100, 100.5, 100.2, 100.1, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0]
    highs = [100, 100.5, 106.0, 100.1, 100.0, 100.0, 100.0, 100.0, 100.0, 100.0]  # spike at bar 2
    high, low, close = _flat_series(close_prices, highs=highs)
    vol = pd.Series([0.02] * len(close_prices), index=close.index)  # barrier ~ 105.1

    labels = triple_barrier_labels(high, low, close, close.index[:1], vol,
                                    pt_mult=2.5, sl_mult=2.5, max_holding_bars=8)
    lb = labels[0]
    assert lb.label == 1
    assert lb.touch_ts == close.index[2]  # detected at the spike, not missed because close reverted


def test_right_censored_event_returns_none_not_a_fabricated_zero():
    prices = list(range(100, 110))  # flat-ish, 10 bars total
    high, low, close = _flat_series(prices)
    vol = pd.Series([0.02] * len(prices), index=close.index)

    # Event on the 9th bar (index 8) with max_holding_bars=5 -- only 1 bar of future data exists.
    labels = triple_barrier_labels(high, low, close, close.index[8:9], vol,
                                    pt_mult=2.5, sl_mult=2.5, max_holding_bars=5)
    lb = labels[0]
    assert lb.label is None
    assert lb.touch_ts is None
    assert lb.realized_log_return is None


def test_nan_or_nonpositive_volatility_returns_none():
    prices = [100] * 10
    high, low, close = _flat_series(prices)
    vol = pd.Series([np.nan] + [0.02] * 9, index=close.index)

    labels = triple_barrier_labels(high, low, close, close.index[:1], vol,
                                    pt_mult=2.5, sl_mult=2.5, max_holding_bars=5)
    assert labels[0].label is None


def test_both_barriers_touched_same_bar_resolved_by_stated_close_tiebreak_not_silently():
    prices = [100, 100, 100, 100, 100, 100, 100, 100, 100, 100]
    highs = [100, 106, 100, 100, 100, 100, 100, 100, 100, 100]
    lows = [100, 94, 100, 100, 100, 100, 100, 100, 100, 100]
    close_prices = [100, 102, 100, 100, 100, 100, 100, 100, 100, 100]  # closes up on the collision bar
    high, low, close = _flat_series(close_prices, highs=highs, lows=lows)
    vol = pd.Series([0.02] * len(prices), index=close.index)

    labels = triple_barrier_labels(high, low, close, close.index[:1], vol,
                                    pt_mult=2.5, sl_mult=2.5, max_holding_bars=8)
    lb = labels[0]
    assert lb.touch_ts == close.index[1]
    assert lb.label == 1  # close (102) >= p0 (100) -> the stated tie-break convention
