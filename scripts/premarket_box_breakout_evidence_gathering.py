"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog-entries-18+ section
(video 87, Scotty, "the box trade we trade in the summer"): "consolidate
into the open, box the pre-market candle, and exploit the volume of the
first opening candle" -- genuinely distinct from the already-tested,
already-closed standard Opening Range Breakout (which boxes the
POST-open range, `torb_evidence_gathering.py` /
`regime_conditioned_orb_evidence_gathering.py`, both null): this instead
boxes the PRE-market consolidation immediately before the cash open, and
trades the first break of THAT box's own boundaries once RTH begins.

Novelty confirmed via grep across reports/ and scripts/ -- no prior
construction uses a pre-market/overnight box as the breakout reference
level (H_VVVVV, the closest related prior work, used overnight RANGE
*size* as a binary regime filter conditioning an already-separate
opening-window continuation signal -- a materially different question
from trading a breakout of the pre-market box's own literal high/low).

Operationalization (source is anecdotal, no exact window length stated --
disclosed, non-cherry-picked choice): the pre-market "candle" to box is
the final 30 minutes before the 09:30 ET cash open (09:00-09:30 ET),
mirroring the already-established 30-minute ORB convention but applied to
the window immediately BEFORE the open rather than immediately after it.
Entry: the first RTH bar whose own close breaks outside the box's own
high/low, direction = whichever level breaks first. Neutral bar-derived
stop + symmetric 1:1 target, RTH-close time exit -- the same convention
used for this session's other book/transcript-sourced candidates.
"""
from __future__ import annotations

import sys
from datetime import date, time

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month

PREMARKET_START = time(9, 0)
CASH_OPEN = time(9, 30)
CASH_CLOSE = time(16, 0)


def build_ny_frame(df: pd.DataFrame) -> pd.DataFrame:
    ny_index = df.index.tz_convert("America/New_York")
    out = df.copy()
    out["ny_time"] = ny_index.time
    out["ny_date"] = ny_index.date
    return out


def build_trades(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for ny_date, day_df in frame.groupby("ny_date"):
        premarket = day_df[(day_df["ny_time"] >= PREMARKET_START) & (day_df["ny_time"] < CASH_OPEN)]
        rth = day_df[(day_df["ny_time"] >= CASH_OPEN) & (day_df["ny_time"] <= CASH_CLOSE)].sort_index()
        if len(premarket) < 15 or len(rth) < 10:
            continue

        box_high = premarket["high"].max()
        box_low = premarket["low"].min()
        if box_high <= box_low:
            continue

        rth = rth.reset_index()
        n = len(rth)
        h, l, c = rth["high"], rth["low"], rth["close"]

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
            exit_reason = "rth_close"

        pnl = direction * (exit_price - entry_price)
        rows.append({"date": ny_date, "direction": direction, "pnl": pnl, "exit_reason": exit_reason})

    return pd.DataFrame(rows)


def _self_test():
    idx = pd.date_range("2023-01-03 08:30", periods=90, freq="min", tz="UTC")
    # Pre-market (08:30-09:29 UTC-naive local == treat as already NY-local
    # for the self-test by monkeypatching tz_convert away; simplest is to
    # build the frame directly with ny_time/ny_date columns bypassing the
    # real tz_convert call, mirroring build_ny_frame's own output shape.
    n = len(idx)
    closes = [100.0] * 30 + [100.0] * 30 + [100.0] * 30
    # Premarket (first 30 bars, 09:00-09:29 NY by construction below):
    # tight box between 99.8 and 100.2.
    for k in range(30):
        closes[k] = 100.0 + (0.15 if k % 2 == 0 else -0.15)
    # RTH bars 30-59 (09:30-09:59 NY): clean breakout above 100.2 on bar 30.
    closes[30] = 100.6
    for k in range(31, 60):
        closes[k] = 100.6 + (k - 30) * 0.02
    highs = [c + 0.05 for c in closes]
    lows = [c - 0.05 for c in closes]
    opens = [closes[0]] + closes[:-1]
    df = pd.DataFrame({"open": opens, "high": highs, "low": lows, "close": closes}, index=idx)

    ny_times = ([time(9, 0 + k // 2, (k % 2) * 30) for k in range(30)]
                if False else None)  # placeholder, real times built explicitly below
    ny_time_list = []
    for k in range(30):
        minute = k
        ny_time_list.append(time(9, minute))
    for k in range(30, 60):
        minute = k - 30
        ny_time_list.append(time(9, 30 + minute) if minute < 30 else time(10, minute - 30))
    for k in range(60, 90):
        ny_time_list.append(time(10, 30 + (k - 60)) if (k - 60) < 30 else time(11, (k - 60) - 30))
    frame = df.copy()
    frame["ny_time"] = ny_time_list
    frame["ny_date"] = [date(2023, 1, 3)] * n

    trades = build_trades(frame)
    assert len(trades) == 1, f"expected exactly 1 trade, got {len(trades)}"
    assert trades.iloc[0]["direction"] == 1, "clean upside box break should be a long trade"
    print("Self-test passed (Pre-market box breakout construction verified).")


def main():
    _self_test()

    print("\nLoading MNQ 1-minute continuous front-month series, 2020-2023 (development block)...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    frame = build_ny_frame(df)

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
