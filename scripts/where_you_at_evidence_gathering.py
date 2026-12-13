"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`books/entry-and-exit-confessions-of-a-champion-trader-...pdf` (Kevin J.
Davey), Entry #18 "Where You At?", extracted verbatim from the book's
own TradeStation code (p.74) -- candidate #131-146 range, never
formally tested for MNQ. The author's own explicit note: "It works well
in stocks and stock indices, because it basically is a mean reverting
type entry (buy weakness, sell strength)" -- a direct, above-average-
confidence endorsement for this project's own asset class.

  thresh=0.5 (the book's own default).
  ll = min(low, low[1]); hh = max(high, high[1])  -- a 2-bar range.
  position = (close - ll) / (hh - ll)
  If position >= thresh: sell short next bar at market (fade strength).
  If position <= (1-thresh): buy next bar at market (fade weakness).

The source's own time filter (exclude "early nighttime hours" on 24hr
markets, time<1600 or time>2300 exchange time) is moot for an RTH-only
test (09:30-16:00 ET already falls entirely within the excluded
window's own complement) -- disclosed rather than silently mapped to an
ambiguous timezone convention.

Genuinely distinct from every already-closed MNQ mean-reversion
construction (Bollinger band-width, VWAP-deviation, session-extreme
fade tested earlier this round) -- this uses a normalized POSITION
within a minimal 2-bar range, structurally closer to a stochastic
oscillator than any band-distance or session-extreme measure.

Stop/target: the same neutral, bar-derived-stop + symmetric 1:1 target
convention already used for this book's other candidates this round.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

THRESH = 0.5


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        o, h, l, c = day_bars["open"], day_bars["high"], day_bars["low"], day_bars["close"]
        n = len(day_bars)

        i = 1
        while i < n - 1:
            ll = min(l.iloc[i], l.iloc[i - 1])
            hh = max(h.iloc[i], h.iloc[i - 1])
            denom = hh - ll
            if denom <= 0:
                i += 1
                continue
            position = (c.iloc[i] - ll) / denom

            direction = None
            if position >= THRESH:
                direction = -1  # fade strength: short
            elif position <= (1 - THRESH):
                direction = 1  # fade weakness: long

            if direction is None:
                i += 1
                continue

            entry_price = o.iloc[i + 1]
            stop_dist = (entry_price - l.iloc[i]) if direction == 1 else (h.iloc[i] - entry_price)
            if stop_dist <= 0:
                i += 1
                continue
            target_price = entry_price + direction * stop_dist
            stop_price = entry_price - direction * stop_dist

            exit_price, exit_reason = None, None
            j = i + 2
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
                exit_price = c.iloc[-1]
                exit_reason = "rth_close"
                j = n - 1

            pnl = direction * (exit_price - entry_price)
            rows.append({"date": d, "direction": direction, "pnl": pnl, "exit_reason": exit_reason})
            i = j + 1

    return pd.DataFrame(rows)


def _self_test():
    idx = pd.date_range("2023-01-03 09:30", periods=8, freq="min")
    # bar 0: baseline. bar 1: close near the top of the 2-bar [low(1),low(0)]-[high(1),high(0)] range -> fade short
    opens = [100.0, 100.0, 100.5, 100.5, 100.5, 100.5, 100.5, 100.5]
    highs = [100.5, 101.0, 100.7, 100.7, 100.7, 100.7, 100.7, 100.7]
    lows = [99.5, 100.0, 100.3, 100.3, 100.3, 100.3, 100.3, 100.3]
    closes = [100.0, 100.95, 100.5, 100.5, 100.5, 100.5, 100.5, 100.5]
    df = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == -1, "close near range top should fade short"
    print("Self-test passed (Where You At construction verified).")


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

    print("\nBy direction:")
    for label, val in [("fade weakness (long)", 1), ("fade strength (short)", -1)]:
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
