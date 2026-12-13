"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does MNQ's own intraday price REJECT
(reverse away from) the PRIOR trading day's own RTH high or low, on the
FIRST touch of that level each session -- a classic reference-level/
resting-order-clustering mechanism, distinct from every already-tested
MNQ construction (confirmed via a full keyword search of
reports/variant_budget_log.jsonl: no prior hypothesis in this project's
history uses the prior day's own RTH high/low as a reference level).
Directly inspired by, NOT a reimplementation of, the Kathy Lien Research
Foundation corpus's own "previous-day high/low as a day-trading reference
level" concept (RESEARCH_RULES.md 0.24/0.25 -- inspiration only, an original,
independently-specified construction).

Genuinely distinct from every already-closed construction in this
project's history:
- H_WWW/H_XXX (Bollinger Band touch) use a STATISTICAL band (rolling
  mean +/- std dev), not a specific price level derived from yesterday's
  own actual session extremes.
- H_BBBB (round-number touch) uses PSYCHOLOGICAL round numbers, not a
  level tied to any specific day's own price action.
- H_GGGGG / the already-closed Hypothesis C (opening-range breakout) use
  a range formed TODAY (the first 15-30 minutes), and predict BREAKOUT
  continuation, not rejection at a level formed YESTERDAY.
- H_TTT (VWAP cross momentum) uses an intraday, volume-weighted average,
  not a fixed prior-day extreme.

Mechanism (0.6): yesterday's own RTH high/low is a level where a
concentration of resting orders naturally accumulates -- stop-losses
placed just beyond it by traders who faded it yesterday, profit-taking
orders from traders who rode a move toward it, and fresh breakout/fade
orders from traders watching it today. The FIRST test of this level in a
new session is the one where that resting-order concentration is least
likely to have already been absorbed, making an initial rejection more
likely than on a level with no such memory. Named loser: a trader
assuming yesterday's high/low is just another price level with no special
significance, entering (or holding) a breakout through it on the first
approach without expecting the initial-test rejection this concentration
of resting orders tends to produce.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
HORIZON_MINUTES = 30
TOUCH_TOLERANCE = 0.0  # exact touch (bar's own high>=level or low<=level); no slack band


def build_daily_levels(rth: pd.DataFrame) -> pd.DataFrame:
    """Prior trading day's own RTH high/low, strictly causal (known before
    today's own RTH open)."""
    g = rth.groupby("trading_date")
    daily = pd.DataFrame({"high": g["high"].max(), "low": g["low"].min()}).sort_index()
    daily["prior_high"] = daily["high"].shift(1)
    daily["prior_low"] = daily["low"].shift(1)
    return daily


def find_first_touches(rth: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    """For each trading day, find the FIRST 1-minute bar (in RTH-session
    order) whose own high reaches the prior day's own high (a resistance
    touch) and, separately, the first bar whose own low reaches the prior
    day's own low (a support touch). Records the touch price and the
    subsequent HORIZON_MINUTES-ahead close for the reversion measurement."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        if d not in daily.index:
            continue
        prior_high = daily.loc[d, "prior_high"]
        prior_low = daily.loc[d, "prior_low"]
        if pd.isna(prior_high) or pd.isna(prior_low):
            continue
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        n = len(day_bars)
        if n < HORIZON_MINUTES + 2:
            continue
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        closes = day_bars["close"].to_numpy()

        # First resistance touch (bar's own high >= prior_high).
        touch_idx = np.argmax(highs >= prior_high) if (highs >= prior_high).any() else None
        if touch_idx is not None and touch_idx + HORIZON_MINUTES < n:
            touch_price = prior_high
            fwd_close = closes[touch_idx + HORIZON_MINUTES]
            # Rejection direction is DOWN from resistance -> aligned positive = reversion.
            aligned_move = touch_price - fwd_close
            rows.append({"date": d, "level_type": "resistance", "touch_bar": touch_idx,
                         "touch_price": touch_price, "aligned_move": aligned_move})

        # First support touch (bar's own low <= prior_low).
        touch_idx2 = np.argmax(lows <= prior_low) if (lows <= prior_low).any() else None
        if touch_idx2 is not None and touch_idx2 + HORIZON_MINUTES < n:
            touch_price = prior_low
            fwd_close = closes[touch_idx2 + HORIZON_MINUTES]
            # Rejection direction is UP from support -> aligned positive = reversion.
            aligned_move = fwd_close - touch_price
            rows.append({"date": d, "level_type": "support", "touch_bar": touch_idx2,
                         "touch_price": touch_price, "aligned_move": aligned_move})

    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary-case check: a day whose own bars clearly touch a
    known prior-day high and then reject downward, and a day with no touch
    at all (never approaches either level)."""
    d0, d1 = date(2024, 1, 2), date(2024, 1, 3)
    rows = []
    # Day 0 establishes the reference range: RTH high=110, low=90.
    for m in range(9 * 60 + 30, 16 * 60 + 1):
        hh, mm = divmod(m, 60)
        t = time(hh, mm)
        price = 100.0 + 10 * np.sin((m - 570) / 200)  # oscillates within [90,110] roughly
        rows.append({"trading_date": d0, "ny_time": t, "high": min(110.0, price + 1),
                     "low": max(90.0, price - 1), "close": price})
    # Day 1: price rallies up to touch 110 at minute 30 (10:00), then rejects down over next 30 min.
    base_open = 9 * 60 + 30
    for i, m in enumerate(range(base_open, 16 * 60 + 1)):
        hh, mm = divmod(m, 60)
        t = time(hh, mm)
        if i < 30:
            price = 100.0 + i * (110.0 - 100.0) / 30  # rally to 110 by bar 30
        elif i < 60:
            price = 110.0 - (i - 30) * 0.5  # reject down 15pts over next 30 bars
        else:
            price = 95.0
        rows.append({"trading_date": d1, "ny_time": t, "high": price + 0.5, "low": price - 0.5, "close": price})
    rth = pd.DataFrame(rows)

    daily = build_daily_levels(rth)
    assert abs(daily.loc[d1, "prior_high"] - 110.0) < 1.0, daily.loc[d1, "prior_high"]
    touches = find_first_touches(rth, daily)
    res_touch = touches[(touches["date"] == d1) & (touches["level_type"] == "resistance")]
    assert len(res_touch) == 1, f"expected exactly 1 resistance touch on day 1, got {len(res_touch)}"
    assert res_touch.iloc[0]["aligned_move"] > 0, "expected a positive (rejection) aligned move"
    print("Self-test passed: prior-day-high/low touch detection and reversion measurement behave correctly.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_levels(rth)
    touches = find_first_touches(rth, daily)
    print(f"  n = {len(touches)} total touch events "
          f"({(touches['level_type']=='resistance').sum()} resistance, "
          f"{(touches['level_type']=='support').sum()} support)")

    print(f"\n{'='*90}\nUnconditioned: does the first touch of yesterday's own high/low predict reversion?\n{'='*90}")
    t_stat, p_val = stats.ttest_1samp(touches["aligned_move"], 0)
    print(f"  mean aligned_move={touches['aligned_move'].mean():+.4f}pt  n={len(touches)}  "
          f"one-sample t-test vs 0: p={p_val:.4f}")

    print(f"\n{'='*90}\nBy level type\n{'='*90}")
    for lt, grp in touches.groupby("level_type"):
        t, p = stats.ttest_1samp(grp["aligned_move"], 0)
        print(f"  {lt:>10} (n={len(grp)}): mean={grp['aligned_move'].mean():+.4f}pt  p={p:.4f}")

    print(f"\n{'='*90}\nYear-by-year robustness (learned from H_WWWWW's own year-breakdown lesson)\n{'='*90}")
    touches["year"] = pd.to_datetime(touches["date"]).dt.year
    for yr, grp in touches.groupby("year"):
        if len(grp) < 10:
            print(f"  {yr}: n={len(grp)} (too few for a meaningful read)")
            continue
        t, p = stats.ttest_1samp(grp["aligned_move"], 0)
        print(f"  {yr}: n={len(grp)}  mean={grp['aligned_move'].mean():+.4f}pt  p={p:.4f}")


if __name__ == "__main__":
    main()
