"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`books/entry-and-exit-confessions-of-a-champion-trader-...pdf` (Kevin J.
Davey), Entry #34 "Breakdown Dead Ahead", extracted verbatim from the
book's own TradeStation code (p.131) -- candidate #131-146 range, never
formally tested for MNQ.

  Var: momen(10);  -- momentum lookback, the book's own default.
  Var: mult(2);    -- ATR multiplier, the book's own default.
  myrange = truerange (per-bar true range).
  If close > close[momen]: sell short NEXT bar at close - mult*avg(myrange,3)
    STOP  -- a resting stop order, betting on a momentum breakdown/reversal
    once price moves far enough AGAINST the current positive momentum.
  If close < close[momen]: buy NEXT bar at close + mult*avg(myrange,3) STOP
    -- the mirror, for negative momentum.

Genuinely distinct from every already-tested fade construction this
session (Where You At's market-order 2-bar-range fade, Percent Ranker's
percentile-threshold momentum-continuation): this is a STOP-ORDER
(not market-order) countertrend entry, requiring price to move AGAINST
the prevailing momentum by a meaningful ATR-scaled amount before
triggering at all -- a genuine "wait for real, confirmed weakness/
strength" fade, not an immediate reaction to a threshold crossing.

Operationalized as a per-bar, while-flat order-requoting rule (matching
the book's own "next bar" one-bar-ahead order convention): for each bar
while flat, if the momentum condition holds, a fresh stop order is
computed from THAT bar's own close/ATR and checked against the
immediately following bar; if not filled, the next bar re-evaluates a
fresh order (the prior level is not carried forward, since it was only
ever a next-bar order). Once filled, the position is managed with a
symmetric stop/target using the SAME mechanism-derived distance
(mult*avg(myrange,3)) in both directions -- a natural, non-arbitrary
risk-management convention reusing the entry's own defining measure,
plus an RTH-close backstop (no overnight carry, matching every other
candidate this session).
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

MOMEN = 10
MULT = 2.0
TR_AVG_WINDOW = 3


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        o, h, l, c = day_bars["open"], day_bars["high"], day_bars["low"], day_bars["close"]
        n = len(day_bars)
        if n < MOMEN + TR_AVG_WINDOW + 5:
            continue

        prev_close = c.shift(1)
        true_range = pd.concat([
            h - l,
            (h - prev_close).abs(),
            (l - prev_close).abs(),
        ], axis=1).max(axis=1)
        avg_tr3 = true_range.rolling(TR_AVG_WINDOW).mean()

        i = MOMEN
        while i < n - 1:
            if pd.isna(avg_tr3.iloc[i]):
                i += 1
                continue
            mom = c.iloc[i] - c.iloc[i - MOMEN]
            if mom == 0:
                i += 1
                continue
            direction = -1 if mom > 0 else 1  # fade: positive momentum -> short bias, negative -> long bias
            dist = MULT * avg_tr3.iloc[i]
            if dist <= 0:
                i += 1
                continue
            stop_order_level = c.iloc[i] - dist if direction == -1 else c.iloc[i] + dist

            next_i = i + 1
            triggered = (l.iloc[next_i] <= stop_order_level) if direction == -1 else (h.iloc[next_i] >= stop_order_level)
            if not triggered:
                i += 1
                continue

            entry_idx = next_i
            entry_price = stop_order_level
            # direction=1 (long): stop BELOW entry (entry-dist), target ABOVE (entry+dist).
            # direction=-1 (short): stop ABOVE entry (entry+dist), target BELOW (entry-dist).
            stop_price = entry_price - direction * dist
            target_price = entry_price + direction * dist

            exit_price, exit_reason = None, None
            j = entry_idx + 1
            while j < n:
                bar_h, bar_l = h.iloc[j], l.iloc[j]
                if direction == 1:
                    if bar_l <= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if bar_h >= target_price:
                        exit_price, exit_reason = target_price, "target"
                        break
                else:
                    if bar_h >= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if bar_l <= target_price:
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
    n = 60
    idx = pd.date_range("2023-01-03 09:30", periods=n, freq="min")
    closes = [100.0] * n
    # Build 10-bar-lookback positive momentum by bar 20 (close[20] clearly
    # above close[10]), with a modest, stable true range so avg_tr3 is small
    # and non-zero, then a sharp drop on bar 21 that clears the resulting
    # stop-order level (triggering the short fade).
    for k in range(20):
        closes[k] = 100.0 + k * 0.02
    closes[20] = 100.6
    highs = [c + 0.05 for c in closes]
    lows = [c - 0.05 for c in closes]
    # Sharp breakdown bar (bar 21) clears close[20] - 2*avg_tr3 comfortably.
    closes[21] = 99.0
    highs[21] = 100.5
    lows[21] = 98.5
    for k in range(22, n):
        closes[k] = 99.0
        highs[k] = 99.05
        lows[k] = 98.95
    opens = [closes[0]] + closes[:-1]
    df = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one breakdown-fade trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == -1, "positive momentum should trigger a short fade on breakdown"
    print("Self-test passed (Breakdown Dead Ahead construction verified).")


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
    for label, val in [("short fade (positive momentum breaks down)", -1), ("long fade (negative momentum breaks up)", 1)]:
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
