"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`books/entry-and-exit-confessions-of-a-champion-trader-...pdf` (Kevin J.
Davey), Entry #41 "Filtered Entry", extracted verbatim from the book's
own TradeStation code (p.156) -- candidate #131-146 range, never
formally tested for MNQ. Uses TradeStation's own `highd`/`lowd`
(explicitly DAILY-resolution) functions for its own filter, so this
construction is tested at DAILY resolution (the timeframe the source
itself specifies for the filter component), a legitimate different
mechanism timeframe (RESEARCH_RULES.md 0.16's A/B/C layering) from this
session's other, mostly intraday, work -- disclosed explicitly, not
silently defaulted to 1-minute where the source itself uses daily data.

  barsback=25 (the book's own default).
  filter = (yesterday's daily range) < (the day-before-yesterday's daily range)
           -- i.e. a volatility-CONTRACTION precondition (the opposite
           filter direction from this book's own Entry #8, an unresolved
           internal tension within the source material itself, already
           logged in reports/PHASE1_ENTRYEXIT_NOTES.md candidate #140).
  If filter is true AND today's close == the lowest close of the last 25
    days: short next day at market open.
  If filter is true AND today's close == the highest close of the last 25
    days: long next day at market open.

No exit is specified for this Entry (the book's own modular Entry/Exit
structure) -- tested as a RAW EDGE via forward 5-trading-day return
(matching this project's own already-established convention for
daily-swing candidates, e.g. Hypothesis FFF), not an invented stop/
target.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.inside_day_breakout_direction_evidence_gathering import build_daily_ohlc
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

BARSBACK = 25
FORWARD_DAYS = 5


def build_signals(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.copy()
    daily["range"] = daily["high"] - daily["low"]
    range_yesterday = daily["range"].shift(1)
    range_2d_ago = daily["range"].shift(2)
    filt = range_yesterday < range_2d_ago

    rolling_high_close = daily["close"].rolling(BARSBACK).max()
    rolling_low_close = daily["close"].rolling(BARSBACK).min()
    is_high = daily["close"] >= rolling_high_close
    is_low = daily["close"] <= rolling_low_close

    fwd_ret = daily["close"].shift(-FORWARD_DAYS) - daily["close"]

    rows = []
    n = len(daily)
    for i in range(BARSBACK, n - FORWARD_DAYS):
        if not filt.iloc[i]:
            continue
        direction = None
        if is_high.iloc[i]:
            direction = 1
        elif is_low.iloc[i]:
            direction = -1
        if direction is None:
            continue
        rows.append({
            "date": daily["trading_date"].iloc[i], "direction": direction,
            "fwd_ret": fwd_ret.iloc[i], "aligned": direction * fwd_ret.iloc[i],
        })
    return pd.DataFrame(rows)


def _self_test():
    n = 40
    dates = pd.date_range("2023-01-02", periods=n, freq="B")
    closes = [100.0 + i * 0.1 for i in range(n)]  # steadily rising -> always new 25-day highs eventually
    highs = [c + 1.0 for c in closes]
    lows = [c - 1.0 for c in closes]
    # shrink the range on days 28, 29 relative to days 27, 28 to trigger the contraction filter at day 30
    highs[27], lows[27] = closes[27] + 3.0, closes[27] - 3.0  # wide range 2 days before signal day
    highs[28], lows[28] = closes[28] + 0.5, closes[28] - 0.5  # narrow range 1 day before signal day
    opens = closes
    daily = pd.DataFrame({
        "trading_date": dates, "open": opens, "high": highs, "low": lows, "close": closes,
    })
    sig = build_signals(daily)
    assert len(sig) >= 1, f"expected at least one filtered-entry signal, got {len(sig)}"
    print("Self-test passed (Filtered Entry daily construction verified).")


def main():
    _self_test()

    print("\nLoading MNQ 1-minute RTH bars, dev block 2020-2023, aggregating to daily...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    daily = build_daily_ohlc(rth)
    print(f"n daily bars = {len(daily)}")

    sig = build_signals(daily)
    print(f"n = {len(sig)} qualifying signals (raw, not yet made sequential)")
    if len(sig) == 0:
        print("No signals -- aborting.")
        return

    r, p = stats.pearsonr(sig["direction"], sig["fwd_ret"])
    print(f"\ndirection vs fwd_ret: r={r:+.4f} p={p:.4f}")
    print(f"aligned mean = {sig['aligned'].mean():+.4f}pt, win_rate = {(sig['aligned'] > 0).mean():.1%}, "
          f"t-test p = {stats.ttest_1samp(sig['aligned'], 0).pvalue:.4f}")

    print("\nBy direction:")
    for label, val in [("close==25d high (long)", 1), ("close==25d low (short)", -1)]:
        sub = sig[sig["direction"] == val]
        if len(sub) == 0:
            continue
        print(f"  {label}: n={len(sub)} aligned_mean={sub['aligned'].mean():+.4f}pt "
              f"win_rate={(sub['aligned'] > 0).mean():.1%}")

    print("\nYear-by-year:")
    sig["year"] = [pd.Timestamp(d).year for d in sig["date"]]
    for yr, grp in sig.groupby("year"):
        if len(grp) < 2:
            print(f"  {yr}: n={len(grp)} (too few for a t-test)")
            continue
        p_y = stats.ttest_1samp(grp["aligned"], 0).pvalue
        print(f"  {yr}: n={len(grp)} aligned_mean={grp['aligned'].mean():+.4f}pt "
              f"win_rate={(grp['aligned'] > 0).mean():.1%} p={p_y:.4f}")


if __name__ == "__main__":
    main()
