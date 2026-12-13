"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog entry 3 ("Momentum /
multi-touch-then-break trade," videos 1-3): "when price tests the same
support/resistance level (an EMA, a pivot point, a prior high/low)
multiple times without breaking, then finally breaks through, enter in
the direction of the break with a market order."

Genuinely distinct from the already-tested, already-closed double-top/
bottom construction (which FADES a third touch of a twice-tested level --
a reversal trade): this instead trades WITH a genuine BREAK of a
twice-tested level -- a continuation trade, the opposite direction and
the opposite mechanism (repeated failed tests exhausting one side's own
resting orders, rather than a third rejection at an already-defended
level).

Reuses double_top_bottom_evidence_gathering.py's own already-verified
`find_swings()` (a centered +/-3-bar swing-point detector, legitimate
ONLY for historical reference points -- touches 1 and 2 -- since they
are always fully resolved well before any live trading decision, per
that script's own already-documented lookahead-bias lesson) and
`valid_gap()` (>=10pt retrace, >=30min elapsed, establishing a genuine
"tested and held" level). The actual entry trigger -- the level finally
BREAKING -- is detected via a purely causal forward scan (the first bar
whose CLOSE moves beyond the level by more than LEVEL_TOLERANCE),
exactly mirroring the same lookahead-safety discipline already applied
to double_top_bottom's own touch-3 detection.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.double_top_bottom_evidence_gathering import LEVEL_TOLERANCE, MIN_GAP_MINUTES, find_swings, valid_gap
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

STOP_TARGET_PTS = 15.0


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

                # Causal forward scan for a genuine BREAK (not merely a touch) of the
                # twice-tested level, respecting a minimum elapsed-time gate so a break
                # occurring on the very next bar (not really "repeated failed tests")
                # doesn't qualify.
                break_idx = None
                for idx3 in range(i2 + 1, len(day_bars)):
                    time_gap_min = (day_bars.index[idx3] - day_bars.index[i2]).total_seconds() / 60.0
                    if time_gap_min < MIN_GAP_MINUTES:
                        continue
                    close_px = day_bars["close"].iloc[idx3]
                    if kind == "high" and close_px > l2 + LEVEL_TOLERANCE:
                        break_idx = idx3
                        break
                    if kind == "low" and close_px < l2 - LEVEL_TOLERANCE:
                        break_idx = idx3
                        break
                if break_idx is None:
                    continue
                i3 = break_idx
                used.update([i1, i2])

                direction = 1 if kind == "high" else -1  # trade WITH the break (continuation)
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
    n = 100
    idx = pd.date_range("2023-01-03 09:30", periods=n, freq="min")
    base = [100.0] * n
    # Two touches of a resistance level (100.5) with the required retrace/gap, then a
    # clean break above it on bar 70.
    base[10] = 100.5   # touch 1 (high)
    for k in range(11, 45):
        base[k] = 90.0  # deep retrace, satisfies MIN_RETRACE
    base[45] = 100.5   # touch 2 (>=30min after touch 1, within tolerance)
    for k in range(46, 70):
        base[k] = 100.4
    for k in range(70, n):
        base[k] = 105.0  # genuine break clearly beyond 100.5 + LEVEL_TOLERANCE (3.0)
    highs = [c + 0.1 for c in base]
    lows = [c - 0.1 for c in base]
    closes = base
    opens = [closes[0]] + closes[:-1]
    df = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes}, index=idx)
    df["trading_date"] = date(2023, 1, 3)
    trades = build_trades(df)
    assert len(trades) >= 1, f"expected at least one break-continuation trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == 1, "a resistance-level break should trade long"
    print("Self-test passed (multi-touch-then-break continuation construction verified).")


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

    print("\nBy level kind:")
    for label, val in [("resistance break (long)", "high"), ("support break (short)", "low")]:
        sub = trades[trades["kind"] == val]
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
