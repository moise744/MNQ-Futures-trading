"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog entry 1 ("EMA
trend/pullback trade," videos 1-3, the hosts' own stated highest-
conviction setup): a fixed 5-EMA stack (9, 15, 30, 65, 200); when
trending, wait for a pullback to the 9 or 15 EMA to enter in the trend
direction, then hold ("ride it until the cows come home") until price
closes back through the trend structure.

Novelty check: genuinely distinct in HORIZON and CONSTRUCTION from the
already-closed Hypothesis A/D (20-day breakout, daily bars) and
Hypothesis N (63/126/252-day sign-based continuation, long-lookback
daily) -- this is a specific intraday (1-minute) EMA-pullback-and-
resume signal, never before tested by this project.

Operationalization (the source's own exit rule is a "visually drawn
trendline," not a precise number -- a disclosed, principled
simplification is used here, not invented after seeing a result):
  Trend = the EMA stack's own ordering (9>15>30>65>200 for an uptrend,
    reversed for a downtrend) -- the hosts' own explicit "in order of
    strength" framing.
  Entry = a pullback bar's low (uptrend) / high (downtrend) touches the
    9 or 15 EMA, followed by the NEXT bar closing back beyond that
    touched EMA in the trend direction (a genuine touch-and-resume, not
    merely any touch).
  Stop = the pullback bar's own extreme (the level being defended) --
    a natural, mechanism-derived stop, not an arbitrary point value.
  Exit = the first subsequent bar whose close breaks the mid-stack
    trend structure (closes on the wrong side of the 30 EMA -- the
    middle of the stack, deliberately not the shortest EMAs the pullback
    itself touches nor the longest EMA that would rarely trigger), or
    the RTH close as a same-day backstop (no overnight carry, matching
    this project's established convention for every candidate this
    round).
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

EMA_SPANS = [9, 15, 30, 65, 200]


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index()
        o, h, l, c = day_bars["open"], day_bars["high"], day_bars["low"], day_bars["close"]
        n = len(day_bars)
        if n < EMA_SPANS[-1] + 20:
            continue  # need the full 200-EMA warmup within the RTH day itself

        emas = {span: c.ewm(span=span, adjust=False).mean() for span in EMA_SPANS}

        i = EMA_SPANS[-1]
        while i < n - 2:
            e9, e15, e30, e65, e200 = (emas[s].iloc[i] for s in EMA_SPANS)
            uptrend = e9 > e15 > e30 > e65 > e200
            downtrend = e9 < e15 < e30 < e65 < e200

            direction, pullback_extreme, touched_level = None, None, None
            if uptrend and (l.iloc[i] <= e9 or l.iloc[i] <= e15):
                direction, pullback_extreme = 1, l.iloc[i]
                touched_level = e9 if l.iloc[i] <= e9 else e15
            elif downtrend and (h.iloc[i] >= e9 or h.iloc[i] >= e15):
                direction, pullback_extreme = -1, h.iloc[i]
                touched_level = e9 if h.iloc[i] >= e9 else e15

            if direction is None:
                i += 1
                continue

            # Confirmation: the NEXT bar must close back beyond the touched EMA in the trend direction.
            confirm_close = c.iloc[i + 1]
            if direction == 1 and confirm_close <= touched_level:
                i += 1
                continue
            if direction == -1 and confirm_close >= touched_level:
                i += 1
                continue

            entry_idx = i + 1
            entry_price = confirm_close
            stop_price = pullback_extreme
            if direction == 1 and stop_price >= entry_price:
                i += 1
                continue
            if direction == -1 and stop_price <= entry_price:
                i += 1
                continue

            exit_price, exit_reason = None, None
            j = entry_idx + 1
            while j < n:
                bar_c = c.iloc[j]
                bar_h, bar_l = h.iloc[j], l.iloc[j]
                e30_j = emas[30].iloc[j]
                if direction == 1:
                    if bar_l <= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if bar_c < e30_j:
                        exit_price, exit_reason = bar_c, "structure_break"
                        break
                else:
                    if bar_h >= stop_price:
                        exit_price, exit_reason = stop_price, "stop"
                        break
                    if bar_c > e30_j:
                        exit_price, exit_reason = bar_c, "structure_break"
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
    import numpy as np
    n = 260
    idx = pd.date_range("2023-01-03 09:30", periods=n, freq="min")
    rng = np.random.default_rng(3)
    # A clean, sustained uptrend for the first 220 bars (so all 5 EMAs stack up
    # in the correct order well before bar 200), then a pullback to the 9/15 EMA
    # around bar 225 with a confirming resume bar at 226.
    base = 100 + np.cumsum(np.full(n, 0.05)) + rng.normal(0, 0.01, n)
    base[224] = base[223] - 1.5  # sharp pullback bar (low undercuts the fast EMAs)
    base[225] = base[224] + 1.6  # resume bar, closes back above the touched EMA
    closes = base
    highs = closes + 0.05
    lows = closes - 0.05
    lows[224] = closes[224] - 1.0  # deep low on the pullback bar specifically
    opens = np.concatenate([[closes[0]], closes[:-1]])
    df = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one EMA-pullback trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == 1, "a sustained uptrend pullback should be a long trade"
    print("Self-test passed (EMA pullback trend continuation construction verified).")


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
    for label, val in [("uptrend pullback (long)", 1), ("downtrend pullback (short)", -1)]:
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
