"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`books/entry-and-exit-confessions-of-a-champion-trader-...pdf` (Kevin J.
Davey, "Entry and Exit: Confessions of a Champion Trader"), Entry #37
"New High With Consecutive Highs" -- already logged as candidate #138
in `reports/PHASE1_ENTRYEXIT_NOTES.md` (this project's own original
Phase-1 book-reading cycle, years before this session, never yet
formally tested) with the book's own explicit, targeted guidance:
"I have used it in currencies and metals. The reverse might work
really well in stocks and stock indices." -- an above-average-
confidence hint specifically for MNQ's own asset class, extracted
verbatim from the book's own TradeStation code (p.141):

  Condition1 (long momentum) = C > Highest(H,xbars)[1] AND C > C[1]
      AND C > C[3] AND C[1] > C[2]      [xbars = 10, the book's default]
  Condition2 (short momentum) = mirror image

This tests the author's own suggested REVERSAL: fade Condition1 (short
when the long-momentum signal fires) and fade Condition2 (long when the
short-momentum signal fires) -- not the original momentum direction,
which is already extensively covered by other already-closed MNQ
momentum/breakout constructions this session. Entry timing matches the
book's own stated convention exactly: at the OPEN of the NEXT bar after
all 4 conditions are met on the signal bar's own close.

Stop/target: a bar-derived stop from the signal bar's own opposite
extreme (matching this project's own established small-stop-family
convention, e.g. Hypothesis UUUU), paired with a symmetric (1:1) target
-- the book itself pairs this Entry with any of its own 11 generic Exit
techniques, none specific to this construction, so a neutral, already-
established, non-tuned exit design is used rather than inventing one.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

XBARS = 10


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        closes = day_bars["close"]
        highs = day_bars["high"]
        lows = day_bars["low"]
        highest_prior = highs.rolling(XBARS).max().shift(1)
        lowest_prior = lows.rolling(XBARS).min().shift(1)

        n = len(day_bars)
        i = XBARS + 3  # need XBARS history plus the 3-bar-ago close lookback
        while i < n - 1:  # need a next bar to enter on
            c0, c1, c2, c3 = closes.iloc[i], closes.iloc[i - 1], closes.iloc[i - 2], closes.iloc[i - 3]
            long_momentum = (
                pd.notna(highest_prior.iloc[i]) and c0 > highest_prior.iloc[i]
                and c0 > c1 and c0 > c3 and c1 > c2
            )
            short_momentum = (
                pd.notna(lowest_prior.iloc[i]) and c0 < lowest_prior.iloc[i]
                and c0 < c1 and c0 < c3 and c1 < c2
            )

            direction = None
            if long_momentum:
                direction = -1  # fade: reversal interpretation, short
            elif short_momentum:
                direction = 1  # fade: reversal interpretation, long

            if direction is None:
                i += 1
                continue

            entry_price = day_bars["open"].iloc[i + 1]
            if direction == 1:
                stop_dist = entry_price - lows.iloc[i]
            else:
                stop_dist = highs.iloc[i] - entry_price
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
                exit_price = closes.iloc[-1]
                exit_reason = "rth_close"
                j = n - 1

            pnl = direction * (exit_price - entry_price)
            rows.append({"date": d, "direction": direction, "pnl": pnl, "exit_reason": exit_reason})
            i = j + 1

    return pd.DataFrame(rows)


def _self_test():
    n = 30
    idx = pd.date_range("2023-01-03 09:30", periods=n, freq="min")
    closes = [100.0] * 14 + [100.5, 100.4, 100.5, 100.6] + [100.5] * 12
    # bars 14-17: c[14]=100.5>c[13]=100.0(prior high in window), c[14]>c[13](prev close)?
    # build a clean 4-condition long-momentum trigger at index 17:
    # c0=c[17]=100.6, c1=c[16]=100.5, c2=c[15]=100.4, c3=c[14]=100.5
    # need c0>highest_prior, c0>c1, c0>c3, c1>c2 -> 100.6>100.5(highest of last 10 as of[16]) T,
    # 100.6>100.5 T, 100.6>100.5 T, 100.5>100.4 T
    highs = [c + 0.05 for c in closes]
    lows = [c - 0.05 for c in closes]
    df = pd.DataFrame({"open": closes, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one reversal trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == -1, "long-momentum signal should trigger a FADE (short)"
    print("Self-test passed (Entry #37 reversal construction verified).")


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
    for label, val in [("fade-long-momentum (short)", -1), ("fade-short-momentum (long)", 1)]:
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
