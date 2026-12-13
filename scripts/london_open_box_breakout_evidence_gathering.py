"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog-entries-18+ section
(video 90, Scotty): "the thing about Europe is that it always opens in a
consolidation and then typically once it chooses a direction, it stays in
that direction, very much unlike New York... base trade [is] the 5-minute
candle immediately preceding the London open, boxed for a breakout" --
genuinely distinct from the already-closed NY pre-market box breakout
(`premarket_box_breakout_evidence_gathering.py`, null): this boxes the
pre-LONDON-open consolidation and trades the breakout during the LONDON
session specifically, testing the source's own explicit claim that Europe
persists MORE post-consolidation than New York does.

Uses `Europe/London` for session boundaries (RESEARCH_RULES.md 0.3 -- explicit,
DST-aware timezone conversion, never a fixed UTC offset). Operationalization
(source is anecdotal, no exact window given -- disclosed, non-cherry-picked
choice, mirroring the already-established 30-minute box convention): box
the 30 minutes immediately before the 08:00 London open (07:30-08:00
London-local); trade window is the following 5 hours of the London
session (08:00-13:00 London-local), a round, non-optimized choice. Entry:
first bar whose own close breaks outside the box; symmetric 1:1
target/bar-derived stop, session-window-close time exit -- the same
convention already used for this session's other transcript-sourced
candidates.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month

BOX_START = time(7, 30)
LONDON_OPEN = time(8, 0)
SESSION_END = time(13, 0)


def build_london_frame(df: pd.DataFrame) -> pd.DataFrame:
    ldn_index = df.index.tz_convert("Europe/London")
    out = df.copy()
    out["ldn_time"] = ldn_index.time
    out["ldn_date"] = ldn_index.date
    return out


def build_trades(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for ldn_date, day_df in frame.groupby("ldn_date"):
        box = day_df[(day_df["ldn_time"] >= BOX_START) & (day_df["ldn_time"] < LONDON_OPEN)]
        session = day_df[(day_df["ldn_time"] >= LONDON_OPEN) & (day_df["ldn_time"] <= SESSION_END)].sort_index()
        if len(box) < 15 or len(session) < 10:
            continue

        box_high = box["high"].max()
        box_low = box["low"].min()
        if box_high <= box_low:
            continue

        session = session.reset_index()
        n = len(session)
        h, l, c = session["high"], session["low"], session["close"]

        direction, entry_bar_idx = None, None
        for i in range(n):
            if c.iloc[i] > box_high:
                direction, entry_bar_idx = 1, i
                break
            if c.iloc[i] < box_low:
                direction, entry_bar_idx = -1, i
                break
        if direction is None or entry_bar_idx >= n - 1:
            continue

        entry_price = c.iloc[entry_bar_idx]
        stop_dist = (entry_price - box_low) if direction == 1 else (box_high - entry_price)
        if stop_dist <= 0:
            continue
        target_price = entry_price + direction * stop_dist
        stop_price = entry_price - direction * stop_dist

        exit_price, exit_reason = None, None
        for j in range(entry_bar_idx + 1, n):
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
        if exit_price is None:
            exit_price = c.iloc[-1]
            exit_reason = "session_end"

        pnl = direction * (exit_price - entry_price)
        rows.append({"date": ldn_date, "direction": direction, "pnl": pnl, "exit_reason": exit_reason})

    return pd.DataFrame(rows)


def _self_test():
    # idx starts 07:00 UTC = 07:00 London (January, GMT, no DST offset).
    # Bars 0-29 (07:00-07:29): flat lead-in, before the box window.
    # Bars 30-59 (07:30-07:59): the box itself, oscillating tightly.
    # Bar 60 (08:00, London open): clean upside breakout above the box high.
    # Bars 61+: hold above target to trigger a "target" exit.
    idx = pd.date_range("2023-01-03 07:00", periods=360, freq="min", tz="UTC")
    n = len(idx)
    closes = [100.0] * n
    for k in range(30, 60):
        closes[k] = 100.0 + (0.15 if k % 2 == 0 else -0.15)
    closes[60] = 100.6
    for k in range(61, n):
        closes[k] = 100.6 + (k - 60) * 0.02
    highs = [c + 0.05 for c in closes]
    lows = [c - 0.05 for c in closes]
    opens = [closes[0]] + closes[:-1]
    df = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes}, index=idx)
    frame = build_london_frame(df)

    trades = build_trades(frame)
    assert len(trades) == 1, f"expected exactly 1 trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == 1, "clean upside box break should be a long trade"
    print("Self-test passed (London box breakout construction verified).")


def main():
    _self_test()

    print("\nLoading MNQ 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    frame = build_london_frame(df)

    trades = build_trades(frame)
    print(f"n = {len(trades)} genuinely sequential trades (at most 1 per day)")
    if len(trades) == 0:
        print("No trades -- aborting.")
        return

    print(f"mean pnl = {trades['pnl'].mean():+.4f}pt, win_rate = {(trades['pnl'] > 0).mean():.1%}")
    print(f"t-test p = {stats.ttest_1samp(trades['pnl'], 0).pvalue:.4f}")
    print(f"exit reasons: {trades['exit_reason'].value_counts().to_dict()}")

    print("\nBy direction:")
    for label, val in [("box breaks up (long)", 1), ("box breaks down (short)", -1)]:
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
