"""Regression coverage for engine/features/xauusd_cost_model.py -- had
ZERO test coverage before this file, despite underpinning every cost-
clearance check run on the XAU/USD track this session (H43-H47's own
Gate 2, and the subset-specific cost-basis refinement for H47).
"""
import pandas as pd
import pytest

from engine.features.xauusd_cost_model import (
    effective_fill_price,
    round_trip_spread_cost_points,
    spread_regime_summary,
    worst_case_fill_price,
)


def test_effective_fill_price_buy_crosses_to_the_ask():
    bid = pd.Series([2000.0])
    spread = pd.Series([0.5])
    result = effective_fill_price(bid, spread, side="buy")
    assert result.iloc[0] == pytest.approx(2000.5)


def test_effective_fill_price_sell_fills_at_the_bid_unadjusted():
    bid = pd.Series([2000.0])
    spread = pd.Series([0.5])
    result = effective_fill_price(bid, spread, side="sell")
    assert result.iloc[0] == pytest.approx(2000.0)


def test_effective_fill_price_raises_on_an_invalid_side():
    with pytest.raises(ValueError):
        effective_fill_price(pd.Series([2000.0]), pd.Series([0.5]), side="hold")


def test_worst_case_fill_price_adds_extra_slippage_on_top_of_the_spread_for_buys():
    bid = pd.Series([2000.0])
    spread = pd.Series([0.5])
    result = worst_case_fill_price(bid, spread, side="buy", extra_slippage_multiple=1.0)
    # crosses to the ask (2000.5) PLUS one more spread-width of adverse slippage (0.5)
    assert result.iloc[0] == pytest.approx(2001.0)


def test_worst_case_fill_price_subtracts_extra_slippage_for_sells():
    bid = pd.Series([2000.0])
    spread = pd.Series([0.5])
    result = worst_case_fill_price(bid, spread, side="sell", extra_slippage_multiple=1.0)
    assert result.iloc[0] == pytest.approx(1999.5)


def test_worst_case_fill_price_is_always_at_least_as_bad_as_the_effective_fill_price():
    bid = pd.Series([2000.0, 1950.0])
    spread = pd.Series([0.5, 0.3])
    for side in ("buy", "sell"):
        eff = effective_fill_price(bid, spread, side=side)
        worst = worst_case_fill_price(bid, spread, side=side, extra_slippage_multiple=1.0)
        if side == "buy":
            assert (worst >= eff).all()
        else:
            assert (worst <= eff).all()


def test_round_trip_spread_cost_points_sums_entry_and_exit_spread_without_assuming_equality():
    # RESEARCH_RULES.md 0.3: entry and exit spread are NOT assumed equal -- each
    # bar's own actual value is used, so this must genuinely add two
    # DIFFERENT numbers, not silently double one of them.
    assert round_trip_spread_cost_points(0.4, 0.6) == pytest.approx(1.0)
    assert round_trip_spread_cost_points(0.4, 0.4) == pytest.approx(0.8)


def test_spread_regime_summary_reports_the_hand_computable_statistics():
    spread = pd.Series([0.2, 0.4, 0.4, 0.6, 0.8, 1.0])
    summary = spread_regime_summary(spread)
    assert summary["min"] == pytest.approx(0.2)
    assert summary["max"] == pytest.approx(1.0)
    assert summary["median"] == pytest.approx(0.5)
    assert summary["mean"] == pytest.approx(spread.mean())
    # p95 of a 6-point series should sit near the top of the distribution,
    # between the median and the max -- not equal to either boundary case.
    assert summary["median"] < summary["p95"] <= summary["max"]
