"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): SESSION-LEVEL "inside day" containment -> next
session's own breakout-direction continuation.

Inspired by, not copied from, the Kathy Lien Research Foundation corpus
(seed #262, `reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md`): "when
one session's range is entirely contained within the prior session's range,
the NEXT session is predicted to break outside that combined range" --
RESEARCH_RULES.md 0.25's own originality mandate applied: this script independently
specifies and tests a DIRECTIONAL version of that idea (which way the
breakout goes, and whether that direction persists for the rest of the
breakout session), not a reimplementation of any named BK system.

Genuinely distinct from every already-closed MNQ construction:
- H_AAAAA (MNQ's own trailing RTH range -> forward RTH range, SUPPORTED)
  tests range MAGNITUDE persistence -- a general "big days follow big days"
  relationship. This tests a specific STRUCTURAL signature (full
  containment, not just a low range level) and a DIRECTIONAL, not
  magnitude, target.
- scripts/inside_bar_breakout_evidence_gathering.py (already closed) tests
  a single 1-MINUTE bar contained within the immediately preceding 1-minute
  bar -- an intraday microstructure-scale pattern. This tests full RTH
  SESSIONS (whole trading days) contained within the prior session -- a
  three-orders-of-magnitude-longer timescale, a different mechanism class
  entirely (multi-day order-flow equilibrium, not single-bar noise).

Mechanism (RESEARCH_RULES.md 0.6): an inside day reflects temporary order-flow
equilibrium at the session level -- neither side able to extend the prior
day's own range -- concentrating resting stop orders symmetrically just
beyond both the combined range's high and low. Whichever side is reached
first on the following (breakout) session mechanically triggers a cascade
of stop-order execution in that direction; because this is a genuine
liquidity/order-flow event (not an information update), it plausibly
persists for the remainder of that same session rather than immediately
reversing. Named loser: a trader fading the first clean break of a
multi-day consolidation range, assuming exhaustion, when the break itself
is a liquidity event that tends to keep running that same session.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)


def build_daily_ohlc(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    daily = rth.groupby("trading_date").agg(
        open=("open", "first"), high=("high", "max"), low=("low", "min"), close=("close", "last")
    ).sort_index().reset_index()
    return daily


def find_breakout_direction(rth_day: pd.DataFrame, combined_high: float, combined_low: float):
    """Scan a single day's own RTH bars in time order; return +1 if the
    combined_high is touched before combined_low, -1 if the reverse, 0 if
    neither is touched that day."""
    for _, bar in rth_day.iterrows():
        hit_high = bar["high"] > combined_high
        hit_low = bar["low"] < combined_low
        if hit_high and hit_low:
            # both touched in the same bar -- genuinely ambiguous, treat as
            # a coin-flip tie-break by which extreme is further from open
            dist_high = bar["high"] - combined_high
            dist_low = combined_low - bar["low"]
            return 1 if dist_high >= dist_low else -1
        if hit_high:
            return 1
        if hit_low:
            return -1
    return 0


def build_panel(rth: pd.DataFrame, daily: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    dates = daily["trading_date"].tolist()
    rows = []
    for i in range(1, len(dates) - 1):
        d_prev, d_inside, d_break = dates[i - 1], dates[i], dates[i + 1]
        prev_row = daily.iloc[i - 1]
        inside_row = daily.iloc[i]
        is_inside = (inside_row["high"] <= prev_row["high"]) and (inside_row["low"] >= prev_row["low"])
        if not is_inside:
            continue
        combined_high = prev_row["high"]
        combined_low = prev_row["low"]
        break_day_bars = rth[rth["trading_date"] == d_break].sort_values("ny_time" if "ny_time" in rth.columns else "trading_date")
        if break_day_bars.empty:
            continue
        direction = find_breakout_direction(break_day_bars, combined_high, combined_low)
        if direction == 0:
            continue
        break_row = daily.iloc[i + 1]
        day_return = float(break_row["close"] - break_row["open"])
        rows.append({
            "inside_day": d_inside,
            "breakout_day": d_break,
            "direction": direction,
            "day_return": day_return,
            "aligned_move": direction * day_return,
        })
    return pd.DataFrame(rows)


def _self_test():
    # Construct a small synthetic 3-day sequence: day0 wide range, day1
    # fully inside day0, day2 breaks the combined high early then keeps
    # rising -- expect direction=+1 and a positive aligned_move.
    dates = pd.date_range("2023-01-02", periods=3, freq="B")
    daily = pd.DataFrame({
        "trading_date": dates,
        "open": [100.0, 101.0, 102.0],
        "high": [110.0, 105.0, 115.0],
        "low": [90.0, 95.0, 100.0],
        "close": [101.0, 102.0, 112.0],
    })
    # Build synthetic 1-minute bars for breakout day (day2): starts at open
    # (102), first bar breaks combined_high (110) early, then continues up.
    bars = []
    ny_times = pd.date_range("2023-01-04 09:30", periods=5, freq="min")
    prices = [102.0, 112.0, 111.0, 113.0, 112.0]
    for t, p in zip(ny_times, prices):
        bars.append({
            "trading_date": pd.Timestamp("2023-01-04"),
            "ny_time": t,
            "open": p, "high": p + 0.5, "low": p - 0.5, "close": p,
        })
    rth = pd.DataFrame(bars)
    panel = build_panel(rth, daily)
    assert len(panel) == 1, panel
    row = panel.iloc[0]
    assert row["direction"] == 1, row["direction"]
    assert row["day_return"] == 112.0 - 102.0
    assert row["aligned_move"] == row["direction"] * row["day_return"]
    print("Self-test passed (inside-day detection, first-touch breakout-direction logic, and aligned-move construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {DEV_START} -> {DEV_END} (DEV BLOCK ONLY -- 2024+ deliberately untouched)...")
    rth = build_rth_bars(DEV_START, DEV_END)
    daily = build_daily_ohlc(rth)
    print(f"  {len(daily)} trading days")

    panel = build_panel(rth, daily)
    panel["year"] = pd.to_datetime(panel["breakout_day"]).dt.year
    assert panel["year"].max() <= 2023, "leaked into validation block -- aborting"
    print(f"\nn = {len(panel)} qualifying inside-day-then-breakout sequences (dev block only)")

    print(f"\n{'='*90}\nUnconditioned (DEV BLOCK ONLY): breakout direction -> same-session net return\n{'='*90}")
    mean_aligned = panel["aligned_move"].mean()
    t_stat, p_val = stats.ttest_1samp(panel["aligned_move"], 0.0)
    win_rate = (panel["aligned_move"] > 0).mean()
    print(f"  n={len(panel)}  mean_aligned={mean_aligned:+.4f}pt  p={p_val:.4f}  win_rate={win_rate:.1%}")

    print(f"\n{'='*90}\nYear-by-year (dev years only)\n{'='*90}")
    for yr, grp in panel.groupby("year"):
        if len(grp) < 10:
            print(f"  {yr}: n={len(grp)} (too few)")
            continue
        t_y, p_y = stats.ttest_1samp(grp["aligned_move"], 0.0)
        print(f"  {yr}: n={len(grp)}  mean={grp['aligned_move'].mean():+.4f}pt  p={p_y:.4f}")


if __name__ == "__main__":
    main()
