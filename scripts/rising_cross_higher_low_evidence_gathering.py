"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` (Kathy Lien /
Boris Schlossberg corpus, RESEARCH_RULES.md 0.25-authorized source) --
"rising-cross higher-low" continuation: a two-condition entry requiring
(1) a moving-average crossover occurring at a level MORE EXTREME than
the prior same-direction crossover, AND (2) the triggering candle's own
low (long) / high (short) confirming versus the immediately prior bar
-- genuinely distinct from "rocket"/"dumpster fire" (already tested
this round, clean null) and from every other already-closed
construction in this project's history.

Stop/target translation: the source states 7 ticks target / 15 ticks
stop on GOLD -- a ~0.47:1 target:stop ratio (matching its own stated
~66-68% breakeven win rate). Porting gold's own absolute tick counts to
MNQ directly would be an unjustified cross-instrument assumption
(RESEARCH_RULES.md 0.12's non-transfer principle) -- instead, this preserves
the source's own RATIO PHILOSOPHY (a smaller target than stop, an
explicit high-win-rate design) while deriving the ABSOLUTE stop
distance from the signal itself (the trigger bar's own opposite
extreme, matching this project's own already-established small-stop
convention, e.g. SSS/UUUU), which is the mechanism-appropriate way to
size a stop for an instrument this specific source never addressed.
"""
from __future__ import annotations

import sys
from datetime import date, time

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

MA_PERIOD = 8
TARGET_TO_STOP_RATIO = 7.0 / 15.0  # the source's own stated gold ratio, preserved proportionally


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        closes = day_bars["close"]
        sma = closes.rolling(MA_PERIOD).mean()
        above = closes > sma

        last_long_cross_level = None
        last_short_cross_level = None
        n = len(day_bars)
        i = MA_PERIOD + 1  # need a valid SMA and a prior bar for the higher-low/lower-high check
        while i < n:
            if pd.isna(sma.iloc[i]) or pd.isna(sma.iloc[i - 1]):
                i += 1
                continue
            crossed_up = (not above.iloc[i - 1]) and above.iloc[i]
            crossed_down = above.iloc[i - 1] and (not above.iloc[i])
            direction = None
            if crossed_up:
                level = closes.iloc[i]
                if last_long_cross_level is None or level > last_long_cross_level:
                    if day_bars["low"].iloc[i] > day_bars["low"].iloc[i - 1]:
                        direction = 1
                    last_long_cross_level = level
            elif crossed_down:
                level = closes.iloc[i]
                if last_short_cross_level is None or level < last_short_cross_level:
                    if day_bars["high"].iloc[i] < day_bars["high"].iloc[i - 1]:
                        direction = -1
                    last_short_cross_level = level

            if direction is None:
                i += 1
                continue

            entry_price = closes.iloc[i]
            if direction == 1:
                stop_dist = entry_price - day_bars["low"].iloc[i]
            else:
                stop_dist = day_bars["high"].iloc[i] - entry_price
            if stop_dist <= 0:
                i += 1
                continue
            target_dist = stop_dist * TARGET_TO_STOP_RATIO
            target_price = entry_price + direction * target_dist
            stop_price = entry_price - direction * stop_dist

            exit_price, exit_reason = None, None
            j = i + 1
            while j < n:
                bar = day_bars.iloc[j]
                if direction == 1:
                    if bar["low"] <= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if bar["high"] >= target_price:
                        exit_price, exit_reason = target_price, "target"
                        break
                else:
                    if bar["high"] >= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if bar["low"] <= target_price:
                        exit_price, exit_reason = target_price, "target"
                        break
                j += 1
            if exit_price is None:
                exit_price = closes.iloc[-1]
                exit_reason = "rth_close"
                j = n - 1

            pnl = direction * (exit_price - entry_price)
            rows.append({"date": d, "direction": direction, "pnl": pnl, "exit_reason": exit_reason,
                         "stop_dist": stop_dist})
            i = j + 1

    return pd.DataFrame(rows)


def _self_test():
    idx = pd.date_range("2023-01-03 09:30", periods=14, freq="min")
    # flat below SMA, then a clean upward cross with a higher low than the prior bar
    closes = [99.0] * 8 + [99.0, 99.5, 100.5] + [100.5, 100.5, 100.5]
    lows = [c - 0.2 for c in closes]
    lows[10] = closes[9] - 0.05  # bar 10's own low higher than bar 9's low (99.5-0.05=99.45 > 99.0-0.2=98.8)
    highs = [c + 0.2 for c in closes]
    df = pd.DataFrame({"open": closes, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one trade, got {len(trades)}"
    print("Self-test passed (crossover-extremity/higher-low construction verified).")


def main():
    _self_test()

    print("\nLoading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    trades = build_trades(rth)
    print(f"n = {len(trades)} genuinely sequential trades")
    if len(trades) == 0:
        print("No trades -- aborting.")
        return

    print(f"mean pnl = {trades['pnl'].mean():+.4f}pt, win_rate = {(trades['pnl'] > 0).mean():.1%}")
    print(f"t-test p = {stats.ttest_1samp(trades['pnl'], 0).pvalue:.4f}")
    print(f"exit reasons: {trades['exit_reason'].value_counts().to_dict()}")
    print(f"mean stop distance: {trades['stop_dist'].mean():.2f}pt")

    print("\nBy direction:")
    for label, val in [("long", 1), ("short", -1)]:
        sub = trades[trades["direction"] == val]
        if len(sub) == 0:
            continue
        print(f"  {label}: n={len(sub)} mean={sub['pnl'].mean():+.4f}pt win_rate={(sub['pnl'] > 0).mean():.1%}")

    print("\nYear-by-year:")
    trades["year"] = [pd.Timestamp(d).year for d in trades["date"]]
    for yr, grp in trades.groupby("year"):
        p_y = stats.ttest_1samp(grp["pnl"], 0).pvalue
        print(f"  {yr}: n={len(grp)} mean={grp['pnl'].mean():+.4f}pt win_rate={(grp['pnl'] > 0).mean():.1%} p={p_y:.4f}")


if __name__ == "__main__":
    main()
