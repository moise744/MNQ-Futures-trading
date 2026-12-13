"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): a dual-regime "box" construction inspired by the
Kathy Lien Research Foundation corpus's own "BK dots" box/triangle system
(a session-range box whose own subsequent price behavior -- re-entry after
exit predicts mean reversion, holding outside predicts continuation --
RESEARCH_RULES.md 0.25, inspiration only, an original, independently-specified
construction here, not a reimplementation).

Genuinely distinct from every already-closed MNQ construction:
- H_C (opening-range breakout, already closed) tests BREAKOUT CONTINUATION
  through the opening range's own boundary directly -- a single-stage rule.
  This tests a TWO-STAGE rule: what happens AFTER a breakout, conditioned on
  whether price re-enters the range or not, predicting opposite outcomes
  for the two branches.
- H_GGGGG (VIX-conditioned opening-range breakout) conditions the same
  breakout-continuation idea on VIX, not on subsequent re-entry behavior.
- No Bollinger/efficiency-ratio/VWAP construction in this project's history
  uses a discrete session-range BOX with a re-entry/no-re-entry branch.

Mechanism (RESEARCH_RULES.md 0.6): a breakout that quickly reverses and re-enters
the opening range reveals the initial move was a stop-hunt/liquidity sweep,
not genuine directional interest -- the resulting unwind should continue
back through the range (reversion). A breakout that holds outside the range
without re-entering reveals genuine directional participation absorbed the
opposing side -- the move should continue (continuation). Named losers:
a trader chasing a breakout that is actually a sweep (loses on reversion),
and a trader fading a breakout that actually holds (loses on continuation).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched

BOX_START = time(9, 30)
BOX_END = time(10, 0)          # opening 30-minute range defines the box
MONITOR_END = time(10, 15)     # 15-minute window after the box closes to detect
                                 # the first breakout and check for re-entry
FORWARD_MINUTES = 30            # forward horizon from the classification bar


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        box_bars = day_bars[(day_bars["ny_time"] >= BOX_START) & (day_bars["ny_time"] < BOX_END)]
        if box_bars.empty:
            continue
        box_high = box_bars["high"].max()
        box_low = box_bars["low"].min()

        monitor_bars = day_bars[(day_bars["ny_time"] >= BOX_END) & (day_bars["ny_time"] < MONITOR_END)].reset_index(drop=True)
        if monitor_bars.empty:
            continue

        # Find the first breakout bar (close outside the box) within the monitor window.
        breakout_idx = None
        breakout_dir = 0
        for i, r in monitor_bars.iterrows():
            if r["close"] > box_high:
                breakout_idx, breakout_dir = i, 1
                break
            if r["close"] < box_low:
                breakout_idx, breakout_dir = i, -1
                break
        if breakout_idx is None:
            continue  # no breakout this day -- not a qualifying day

        # Check for re-entry (a close back inside [box_low, box_high]) in the
        # bars strictly AFTER the breakout bar, still within the monitor window.
        after_breakout = monitor_bars.iloc[breakout_idx + 1:]
        reentry_bars = after_breakout[(after_breakout["close"] >= box_low) & (after_breakout["close"] <= box_high)]

        if not reentry_bars.empty:
            regime = "reentry"
            classify_time = reentry_bars.iloc[0]["ny_time"]
            classify_close = reentry_bars.iloc[0]["close"]
        else:
            regime = "hold_outside"
            classify_time = monitor_bars.iloc[-1]["ny_time"]
            classify_close = monitor_bars.iloc[-1]["close"]

        # Forward return: from the classification bar's own close, FORWARD_MINUTES
        # later (nearest available bar at or after that clock time), aligned to
        # breakout_dir (predicted reversion for "reentry", continuation for
        # "hold_outside" -- i.e. the SAME breakout_dir sign convention, the
        # comparison of the two regimes' own aligned forward move is the test).
        classify_minutes = classify_time.hour * 60 + classify_time.minute
        target_minutes = classify_minutes + FORWARD_MINUTES
        target_bars = day_bars[
            (day_bars["ny_time"].apply(lambda t: t.hour * 60 + t.minute) >= target_minutes)
        ]
        if target_bars.empty:
            continue
        forward_close = target_bars.iloc[0]["close"]
        forward_move = forward_close - classify_close
        aligned_move = breakout_dir * forward_move  # positive = continuation-direction move realized

        rows.append({
            "date": d, "regime": regime, "breakout_dir": breakout_dir,
            "aligned_move": aligned_move,
        })
    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary case: one day breaks out and re-enters (should show
    a NEGATIVE aligned move on reversion), one day breaks out and holds
    outside (should show a POSITIVE aligned move on continuation)."""
    rows = []

    # Day 1: box 100-102, breaks out to 105 at 10:05, re-enters to 101 at
    # 10:10, then reverses hard to 90 by 10:45 (a genuine reversion).
    d1 = date(2024, 1, 2)
    schedule1 = {
        time(9, 30): 100.0, time(9, 45): 102.0, time(9, 59): 101.0,
        time(10, 0): 101.5, time(10, 5): 105.0, time(10, 10): 101.0,
        time(10, 40): 90.0,
    }
    for t, price in schedule1.items():
        rows.append({"trading_date": d1, "ny_time": t, "open": price, "high": price + 0.3,
                     "low": price - 0.3, "close": price})

    # Day 2: box 100-102, breaks out to 105 at 10:05, holds outside (never
    # re-enters), continues to 115 by 10:45 (a genuine continuation).
    d2 = date(2024, 1, 3)
    schedule2 = {
        time(9, 30): 100.0, time(9, 45): 102.0, time(9, 59): 101.0,
        time(10, 0): 101.5, time(10, 5): 105.0, time(10, 10): 106.0,
        time(10, 14): 107.0, time(10, 45): 115.0,
    }
    for t, price in schedule2.items():
        rows.append({"trading_date": d2, "ny_time": t, "open": price, "high": price + 0.3,
                     "low": price - 0.3, "close": price})

    rth = pd.DataFrame(rows)
    panel = build_panel(rth)
    assert len(panel) == 2, f"expected 2 qualifying days, got {len(panel)}\n{panel}"
    r1 = panel[panel["date"] == d1].iloc[0]
    r2 = panel[panel["date"] == d2].iloc[0]
    assert r1["regime"] == "reentry", r1["regime"]
    assert r1["aligned_move"] < 0, r1["aligned_move"]  # reversion realized
    assert r2["regime"] == "hold_outside", r2["regime"]
    assert r2["aligned_move"] > 0, r2["aligned_move"]  # continuation realized
    print("Self-test passed: reentry->reversion and hold_outside->continuation both measured correctly.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    panel = build_panel(rth)
    print(f"  n = {len(panel)} qualifying days (a breakout of the opening 30-min box occurred within 15 min)")
    print(f"  regime counts: {panel['regime'].value_counts().to_dict()}")

    print(f"\n{'='*90}\nDoes REGIME (reentry vs. hold_outside) predict opposite-signed forward outcomes?\n{'='*90}")
    reentry = panel[panel["regime"] == "reentry"]["aligned_move"]
    hold = panel[panel["regime"] == "hold_outside"]["aligned_move"]
    t_re, p_re = stats.ttest_1samp(reentry, 0)
    t_ho, p_ho = stats.ttest_1samp(hold, 0)
    print(f"  reentry      (n={len(reentry)}): mean aligned_move={reentry.mean():+.4f}pt  p={p_re:.4f}  (predicted NEGATIVE)")
    print(f"  hold_outside (n={len(hold)}): mean aligned_move={hold.mean():+.4f}pt  p={p_ho:.4f}  (predicted POSITIVE)")
    t_diff, p_diff = stats.ttest_ind(hold, reentry)
    print(f"  difference (hold_outside - reentry): t={t_diff:+.4f}  p={p_diff:.4f}")

    print(f"\n{'='*90}\nYear-by-year robustness\n{'='*90}")
    panel["year"] = pd.to_datetime(panel["date"]).dt.year
    for yr, grp in panel.groupby("year"):
        re_yr = grp[grp["regime"] == "reentry"]["aligned_move"]
        ho_yr = grp[grp["regime"] == "hold_outside"]["aligned_move"]
        print(f"  {yr}: reentry n={len(re_yr)} mean={re_yr.mean():+.2f}  |  hold_outside n={len(ho_yr)} mean={ho_yr.mean():+.2f}")


if __name__ == "__main__":
    main()
