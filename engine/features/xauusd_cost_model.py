"""XAU/USD realistic cost model -- bid/ask-crossing mechanics (RESEARCH_RULES.md 0.4).

Genuinely new, not a port of anything from the MNQ track: the MNQ corpus
never had bid/ask data, so its Phase 7 execution-cost work modeled a
limit-order-queue-position/fill-probability problem. XAU/USD's Dukascopy
corpus has real bid/ask spread on every bar (RESEARCH_RULES.md 0.3), so the
natural, data-grounded cost model is a bid/ask-crossing one instead: a
market buy realistically fills toward the ask, a market sell toward the
bid, using the ACTUAL spread on the relevant bar rather than an assumed
constant. OHLC columns in the compiled corpus are bid-close-based
(`engine.xauusd_corpus`), so `ask = bid + spread` at any point the spread
column is defined.

This module is deliberately minimal: it models spread-crossing cost only.
Slippage beyond the quoted spread, and commissions/fees for whatever
Stage-3 vehicle is eventually chosen, are separate, not-yet-decided inputs
(RESEARCH_RULES.md 0.4) -- adding them here now would smuggle in an assumption
before it's earned, exactly what RESEARCH_RULES.md 0.1 already warns against for
position sizing.
"""
from __future__ import annotations

import pandas as pd


def effective_fill_price(bid_close: pd.Series, spread: pd.Series, side: str) -> pd.Series:
    """Approximate fill price for a market order crossing the spread on
    the given bar, using that bar's own actual spread (never an assumed
    constant, per RESEARCH_RULES.md 0.3/0.4).

    `side`: 'buy' fills toward the ask (bid + spread); 'sell' fills at the
    bid (the corpus's own OHLC price, no adjustment needed).

    This is a BEST-CASE approximation (crosses exactly to the quoted
    touch, with no additional slippage) -- RESEARCH_RULES.md 0.4 requires this
    uncertainty be estimated and reported, not silently assumed away; see
    `worst_case_fill_price` for the paired bracket."""
    if side == "buy":
        return bid_close + spread
    if side == "sell":
        return bid_close
    raise ValueError(f"side must be 'buy' or 'sell', got {side!r}")


def worst_case_fill_price(bid_close: pd.Series, spread: pd.Series, side: str,
                           extra_slippage_multiple: float = 1.0) -> pd.Series:
    """Worst-case bracket partner to `effective_fill_price`: adds
    `extra_slippage_multiple` * spread of additional adverse slippage on
    top of the spread-crossing cost, modeling a fill worse than the
    quoted touch (thin liquidity, fast market). `extra_slippage_multiple`
    is a stated, documented assumption to vary in sensitivity checks, not
    a validated constant -- RESEARCH_RULES.md 0.4's best-case/worst-case bracket
    requirement, made concrete."""
    extra = spread * extra_slippage_multiple
    if side == "buy":
        return bid_close + spread + extra
    if side == "sell":
        return bid_close - extra
    raise ValueError(f"side must be 'buy' or 'sell', got {side!r}")


def round_trip_spread_cost_points(entry_spread: float, exit_spread: float) -> float:
    """Total spread-crossing cost, in price points, for a round-trip trade
    that enters on one bar's spread and exits on another's -- entry and
    exit spreads are NOT assumed equal (RESEARCH_RULES.md 0.3: spread varies by
    session and volatility regime, use each bar's own actual value)."""
    return entry_spread + exit_spread


def spread_regime_summary(spread: pd.Series) -> dict:
    """Descriptive summary of a spread series (for a session, a regime
    block, or the whole corpus) -- min/median/mean/max/p95, so a cost
    assumption can be checked against the ACTUAL distribution it will be
    applied to rather than a single point estimate."""
    return {
        "min": float(spread.min()),
        "p25": float(spread.quantile(0.25)),
        "median": float(spread.median()),
        "mean": float(spread.mean()),
        "p75": float(spread.quantile(0.75)),
        "p95": float(spread.quantile(0.95)),
        "max": float(spread.max()),
    }
