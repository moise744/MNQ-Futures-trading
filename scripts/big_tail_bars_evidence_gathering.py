"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`books/entry-and-exit-confessions-of-a-champion-trader-...pdf` (Kevin J.
Davey), Entry #36 "Big Tail Bars", extracted verbatim from the book's
own TradeStation code (p.138) -- candidate #131-146 range, logged in
`reports/PHASE1_ENTRYEXIT_NOTES.md` (this project's own original Phase
1 cycle) but never formally tested for MNQ.

Genuinely distinct from the already-closed Hypothesis YYY (a SINGLE
1-minute bar's own dominant wick predicting continuation in the wick's
own direction, decisively WRONG-signed) -- this is a ROLLING COUNT of
"tail bars" (a specific bull/bear candle-plus-wick-plus-new-extreme
pattern) over a 10-bar window, requiring the count to clear a threshold
(5 of 10), a materially rarer, more demanding, cumulative signal.
Predicted direction (as literally stated in the source): CONTINUATION
in the majority tail-bar direction -- tested here exactly as specified,
not pre-emptively flipped because of YYY's own unrelated single-bar
result (RESEARCH_RULES.md 0.7).

  Period=10, thresh=5 (the book's own default parameters).
  Bull tail bar: close>open AND (open-low)>(close-open) AND high>high[1]
  Bear tail bar: close<open AND (high-open)>(open-close) AND low<low[1]
  BullBarTail = count of bull-tail bars in the trailing Period bars.
  BearBarTail = count of bear-tail bars in the trailing Period bars.
  If BullBarTail>BearBarTail AND BullBarTail>thresh: buy next bar at market.
  If BullBarTail<BearBarTail AND BearBarTail>thresh: sell short next bar at market.

Entry at the next bar's own open (the book's own stated convention,
matching Entry #37). Stop/target: a bar-derived stop from the signal
bar's own opposite extreme, symmetric 1:1 target -- the same neutral,
non-tuned exit design already used for Entry #37, for internal
consistency within this book's own candidate set.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

PERIOD = 10
THRESH = 5


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        o, h, l, c = day_bars["open"], day_bars["high"], day_bars["low"], day_bars["close"]
        n = len(day_bars)

        bull_tail = pd.Series(False, index=day_bars.index)
        bear_tail = pd.Series(False, index=day_bars.index)
        for k in range(1, n):
            bull_tail.iloc[k] = (
                c.iloc[k] > o.iloc[k] and (o.iloc[k] - l.iloc[k]) > (c.iloc[k] - o.iloc[k]) and h.iloc[k] > h.iloc[k - 1]
            )
            bear_tail.iloc[k] = (
                c.iloc[k] < o.iloc[k] and (h.iloc[k] - o.iloc[k]) > (o.iloc[k] - c.iloc[k]) and l.iloc[k] < l.iloc[k - 1]
            )

        bull_count = bull_tail.rolling(PERIOD).sum()
        bear_count = bear_tail.rolling(PERIOD).sum()

        i = PERIOD
        while i < n - 1:
            bc, rc = bull_count.iloc[i], bear_count.iloc[i]
            direction = None
            if bc > rc and bc > THRESH:
                direction = 1
            elif bc < rc and rc > THRESH:
                direction = -1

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
    n = 20
    idx = pd.date_range("2023-01-03 09:30", periods=n, freq="min")
    opens = [100.0] * n
    closes = [100.0] * n
    highs = [100.2] * n
    lows = [99.8] * n
    # Build 6 clean bull-tail bars (bars 1-6): close>open, long lower wick, new high each time
    base = 100.0
    for k in range(1, 8):
        opens[k] = base
        closes[k] = base + 0.5
        lows[k] = base - 2.0  # long lower wick: open-low=2.0 > close-open=0.5
        highs[k] = base + 0.6 + k * 0.1  # strictly increasing -> each beats prior bar's high
        base = closes[k]
    df = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one big-tail-bars trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == 1, "6 bull-tail bars in a 10-bar window should trigger a long"
    print("Self-test passed (Big Tail Bars construction verified).")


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
    for label, val in [("bull-tail-majority (long)", 1), ("bear-tail-majority (short)", -1)]:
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
