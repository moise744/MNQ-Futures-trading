"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` (video_transcripts/,
catalog entry "double-top/bottom trade" + its video-20 addendum): a
level tested exactly twice (a "double" top/bottom), then FAILS a third
time -- fade the third test. Precise, explicit validity criteria for
the first two touches: (a) price must retrace >=10 points away from the
first high/low before the second approach, and (b) >=30 minutes must
elapse between the first and second touch.

Swing-point detection: a bar's high (low) is a local peak (trough) if
it is the max (min) within a +/-3-bar centered window -- a standard
swing-point definition. This uses bars AFTER a candidate peak only to
LABEL it as a genuine historical peak, never as information available
at the moment of the actual trading decision -- by construction, touch
3 (the only point a trade is ever entered) always occurs many bars
after touches 1 and 2 are already fully resolved, so no lookahead
reaches the entry decision itself.

Pattern formation is scoped to within a single RTH day (a disclosed,
reasonable scoping choice, matching this project's own established
same-day convention). Genuinely distinct from every already-closed
reversal-at-a-level construction (Bollinger band, prior-day-high/low
touch, round numbers, the Bounce fade-at-session-extreme tested
earlier this round) -- this is specifically a THREE-touch pattern with
explicit inter-touch validity gates, not a single-touch construction.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SWING_WINDOW = 3
LEVEL_TOLERANCE = 3.0
MIN_RETRACE = 10.0
MIN_GAP_MINUTES = 30
STOP_TARGET_PTS = 15.0


def find_swings(day_bars: pd.DataFrame) -> list[tuple[int, float, str]]:
    """Returns [(bar_index, price, 'high'|'low'), ...] for confirmed local
    extrema (a +/-SWING_WINDOW centered window), in chronological order."""
    highs = day_bars["high"].to_numpy()
    lows = day_bars["low"].to_numpy()
    n = len(day_bars)
    swings = []
    for i in range(SWING_WINDOW, n - SWING_WINDOW):
        window_hi = highs[i - SWING_WINDOW:i + SWING_WINDOW + 1]
        if highs[i] == window_hi.max() and np.sum(window_hi == highs[i]) == 1:
            swings.append((i, highs[i], "high"))
        window_lo = lows[i - SWING_WINDOW:i + SWING_WINDOW + 1]
        if lows[i] == window_lo.min() and np.sum(window_lo == lows[i]) == 1:
            swings.append((i, lows[i], "low"))
    swings.sort(key=lambda x: x[0])
    return swings


def valid_gap(day_bars: pd.DataFrame, retrace_extreme: pd.Series, i1: int, level: float, i2: int, kind: str) -> bool:
    time_gap_min = (day_bars.index[i2] - day_bars.index[i1]).total_seconds() / 60.0
    if time_gap_min < MIN_GAP_MINUTES:
        return False
    between = retrace_extreme.iloc[i1:i2 + 1]
    if kind == "high":
        retrace = level - between.min()
    else:
        retrace = between.max() - level
    return retrace >= MIN_RETRACE


def build_trades(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        swings = find_swings(day_bars)
        highs_only = [(i, p) for i, p, k in swings if k == "high"]
        lows_only = [(i, p) for i, p, k in swings if k == "low"]

        for kind, pts, retrace_series in [
            ("high", highs_only, day_bars["low"]),
            ("low", lows_only, day_bars["high"]),
        ]:
            used = set()
            for a in range(len(pts)):
                i1, l1 = pts[a]
                if i1 in used:
                    continue
                # find a valid second touch
                second = None
                for b in range(a + 1, len(pts)):
                    i2, l2 = pts[b]
                    if abs(l2 - l1) > LEVEL_TOLERANCE:
                        continue
                    if not valid_gap(day_bars, retrace_series, i1, l1, i2, kind):
                        continue
                    second = (i2, l2)
                    break
                if second is None:
                    continue
                i2, l2 = second
                # Find a valid THIRD touch -- deliberately NOT via find_swings()/the swing-point
                # list, which requires 3 FUTURE bars to confirm a point as a genuine local
                # extreme. Using that same confirmation requirement for the ENTRY trigger itself
                # would be a real lookahead bug: it would mean every recorded "touch 3" already
                # provably held for 3 bars before the trade is even logged, mechanically
                # inflating the win rate. (Caught via a suspiciously strong first free-screen
                # result -- p=0.0000, 69.6% win rate, consistent across all 4 years -- before
                # trusting it; see ROCKET_DUMPSTER_FIRE-style self-tests elsewhere this session
                # for the same "verify before trusting an unusually clean number" discipline.)
                # Touches 1 and 2 legitimately use find_swings() since they are historical
                # REFERENCE LEVELS, already fully resolved by the time touch 3 can occur (>=30
                # min later) -- only the actual entry trigger must be purely causal.
                first_scan = None
                for idx3 in range(i2 + 1, len(day_bars)):
                    price = day_bars["high"].iloc[idx3] if kind == "high" else day_bars["low"].iloc[idx3]
                    if abs(price - l2) > LEVEL_TOLERANCE:
                        continue
                    if not valid_gap(day_bars, retrace_series, i2, l2, idx3, kind):
                        continue
                    first_scan = idx3
                    break
                if first_scan is None:
                    continue
                i3 = first_scan
                used.update([i1, i2])

                direction = -1 if kind == "high" else 1
                entry_price = day_bars["close"].iloc[i3]
                target_price = entry_price + direction * STOP_TARGET_PTS
                stop_price = entry_price - direction * STOP_TARGET_PTS

                exit_price, exit_reason = None, None
                n_bars = len(day_bars)
                j = i3 + 1
                while j < n_bars:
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
                    exit_price = day_bars["close"].iloc[-1]
                    exit_reason = "rth_close"

                pnl = direction * (exit_price - entry_price)
                rows.append({"date": d, "kind": kind, "direction": direction, "pnl": pnl, "exit_reason": exit_reason})

    return pd.DataFrame(rows)


def _self_test():
    # Bars are 1-minute apart, so a bar-index gap of K directly means K minutes -- spaced to
    # satisfy the REAL, production MIN_GAP_MINUTES=30 threshold directly (no monkey-patching
    # the module global, which is fragile when a script is run as __main__ vs. imported by
    # its own dotted path -- two separate module instances, patch invisible to the other).
    n = 110
    idx = pd.date_range("2023-01-03 09:30", periods=n, freq="min")
    closes = [100.0] * n
    highs = [100.5] * n
    lows = [99.5] * n
    # touch 1: peak at bar 5 (level 105)
    highs[5] = 105.0
    closes[5] = 104.8
    # retrace below 95 between bar 5 and bar 40 (>=10pt retrace from 105)
    for k in range(10, 15):
        lows[k] = 94.0
        closes[k] = 94.5
        highs[k] = 95.0
    # touch 2: peak at bar 40 (level 105, 35 min after bar 5 -- clears the 30-min gate)
    highs[40] = 105.0
    closes[40] = 104.8
    # retrace again between bar 40 and bar 75
    for k in range(50, 55):
        lows[k] = 94.0
        closes[k] = 94.5
        highs[k] = 95.0
    # touch 3: peak at bar 75 (level 105, 35 min after bar 40 -- clears the 30-min gate, and
    # SWING_WINDOW=3 bars clear of the series end at 109 so it is confirmable as a swing point)
    highs[75] = 105.0
    closes[75] = 104.8
    df = pd.DataFrame({"open": closes, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one double-top fade trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == -1, "expected a short (fade-the-high) trade"
    print("Self-test passed (double-top three-touch construction verified).")


def main():
    _self_test()

    print("\nLoading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    trades = build_trades(rth)
    print(f"n = {len(trades)} genuinely sequential trades (within-day patterns)")
    if len(trades) == 0:
        print("No trades -- aborting.")
        return

    print(f"mean pnl = {trades['pnl'].mean():+.4f}pt, win_rate = {(trades['pnl'] > 0).mean():.1%}")
    print(f"t-test p = {stats.ttest_1samp(trades['pnl'], 0).pvalue:.4f}")
    print(f"exit reasons: {trades['exit_reason'].value_counts().to_dict()}")

    print("\nBy kind:")
    for k in ["high", "low"]:
        sub = trades[trades["kind"] == k]
        if len(sub) == 0:
            continue
        print(f"  {k}: n={len(sub)} mean={sub['pnl'].mean():+.4f}pt win_rate={(sub['pnl'] > 0).mean():.1%}")

    print("\nYear-by-year:")
    trades["year"] = [pd.Timestamp(d).year for d in trades["date"]]
    for yr, grp in trades.groupby("year"):
        p_y = stats.ttest_1samp(grp["pnl"], 0).pvalue
        print(f"  {yr}: n={len(grp)} mean={grp['pnl'].mean():+.4f}pt win_rate={(grp['pnl'] > 0).mean():.1%} p={p_y:.4f}")


if __name__ == "__main__":
    main()
