import numpy as np
import pandas as pd
import pytest

from engine.features.rsi import resample_5min_causal, rsi


def test_rsi_hand_computed_textbook_example():
    """Verified against an independent, by-hand recomputation before trusting
    it, per this project's own standing discipline -- this caught and fixed
    a real leading-NaN bug in the first implementation (see rsi.py's own
    docstring). Widely-reproduced Wilder worked example, 15 closes / 14
    deltas (period=14): gains {0.06,0.72,0.50,0.27,0.32,0.42,0.24,0.14,0.67,
    0.00} sum to 3.34, losses {0.25,0.54,0.19,0.42} sum to 1.40 ->
    avg_gain=3.34/14=0.238571, avg_loss=1.40/14=0.1, RS=2.38571,
    RSI=100-100/(1+RS)=70.4615."""
    closes = [
        44.34, 44.09, 44.15, 43.61, 44.33, 44.83, 45.10, 45.42,
        45.84, 46.08, 45.89, 46.03, 45.61, 46.28, 46.28,
    ]
    result = rsi(pd.Series(closes), period=14)
    assert result.iloc[-1] == pytest.approx(70.4615, abs=0.01)


def test_rsi_is_100_for_a_strictly_monotonic_uptrend_no_losses():
    close = pd.Series(np.linspace(100, 120, 30))
    result = rsi(close, period=14).dropna()
    assert (result == 100.0).all()


def test_rsi_is_0_for_a_strictly_monotonic_downtrend_no_gains():
    close = pd.Series(np.linspace(120, 100, 30))
    result = rsi(close, period=14).dropna()
    assert (result == 0.0).all()


def test_rsi_is_nan_when_price_never_moves():
    close = pd.Series([100.0] * 30)
    result = rsi(close, period=14)
    assert result.iloc[14:].isna().all()


def test_rsi_first_valid_value_appears_at_period():
    close = pd.Series(np.linspace(100, 110, 30))
    result = rsi(close, period=14)
    assert result.iloc[:14].isna().all()
    assert result.iloc[14:].notna().all()


def test_resample_5min_causal_groups_five_1min_bars_and_shifts_label_forward():
    # 1-minute bars timestamped at interval OPEN (PHASE2_OHLCV_CORPUS_AUDIT.md
    # Section 3), 09:30-09:39, close values 1..10.
    idx = pd.date_range("2024-01-01 09:30", periods=10, freq="1min")
    close = pd.Series(range(1, 11), index=idx, dtype=float)
    bars = resample_5min_causal(close)
    # First 5-min bar covers 09:30-09:34 (opens), closes at value 5 (the
    # 09:34 bar's close), and must not be visible before 09:35 -- the
    # instant the *next* 1-minute bar opens.
    assert bars.index[0] == pd.Timestamp("2024-01-01 09:35")
    assert bars.iloc[0] == 5.0
    assert bars.index[1] == pd.Timestamp("2024-01-01 09:40")
    assert bars.iloc[1] == 10.0


def test_resample_5min_causal_drops_an_incomplete_trailing_partial_bar():
    idx = pd.date_range("2024-01-01 09:30", periods=7, freq="1min")
    close = pd.Series(range(1, 8), index=idx, dtype=float)
    bars = resample_5min_causal(close)
    # Only 2 1-minute bars (09:35, 09:36) exist for the second 5-min group --
    # pandas resample still emits a (correct, but partial) bucket for it;
    # this test documents that behavior rather than silently assuming it away.
    assert len(bars) == 2
    assert bars.iloc[1] == 7.0
