"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): does MNQ's own opening 15-minute move (09:30-09:45
ET) REVERSE, not continue, in the following 15-minute window (09:45-10:00 ET)
-- Kathy Lien Research Foundation corpus seed #20 ("opening rug pull"),
independently observed twice in that corpus (once specifically on NASDAQ: "a
repeatedly-observed post-open fake-out short that traps sellers before the
broader trend resumes"), inspiration only per RESEARCH_RULES.md 0.25 -- an original,
independently-specified construction, not a reimplementation.

Genuinely distinct from every already-closed MNQ construction touching the
opening session:
- H_FFFF (RTH opening-BAR reversal) tests the single FIRST 1-minute bar's own
  fade -- a materially noisier, tighter-range measure (87.8% stop-hit rate
  contributed to that null). This tests a full 15-minute window's own NET
  move instead.
- H_C (the already-closed opening-range breakout) tests BREAKOUT continuation
  through the opening range's own boundary, not whether the opening window's
  own net move itself reverses.
- H_QQQQ ("Golden Hour" persistence) tests a DIFFERENT window (10:15-11:15 ET)
  and a different split (first-5-min vs. remaining 55-min WITHIN one
  continuous hour), predicting persistence, not reversal.
- H_RRRR/H_SSSS (multi-timeframe trend-context reversion) test a 60-minute
  trend filter's own interaction with 1-minute counter-trend moves, not the
  opening window specifically.

Mechanism (RESEARCH_RULES.md 0.6): the first 15 minutes after the NYSE cash-equity
open are disproportionately driven by short-term positioning traps (stop
hunts, liquidity providers testing where resting orders sit) rather than the
day's genuine informational content -- a directional move established in
this window is hypothesized to trap participants who read it as the day's
real direction, producing a reversal once that trapped positioning unwinds.
Named loser: a trader who sees a clear directional move in the first 15
minutes and immediately extrapolates it as the day's trend.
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
FIRST_WINDOW_END = time(9, 45)
SECOND_WINDOW_END = time(10, 0)


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    """For each trading day: first_move = close(09:45) - open(09:30);
    second_move = close(10:00) - close(09:45). Both strictly realized,
    sequential, no lookahead."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        open_bar = day_bars[day_bars["ny_time"] == time(9, 30)]
        first_end_bar = day_bars[day_bars["ny_time"] == FIRST_WINDOW_END]
        second_end_bar = day_bars[day_bars["ny_time"] == SECOND_WINDOW_END]
        if len(open_bar) != 1 or len(first_end_bar) != 1 or len(second_end_bar) != 1:
            continue
        session_open = open_bar.iloc[0]["open"]
        first_close = first_end_bar.iloc[0]["close"]
        second_close = second_end_bar.iloc[0]["close"]
        first_move = first_close - session_open
        second_move = second_close - first_close
        rows.append({"date": d, "first_move": first_move, "second_move": second_move})
    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary case: a day with a clean +10pt move in the first
    window and a clean -6pt move in the second (a partial reversal) --
    confirms both legs are measured correctly and independently."""
    d = date(2024, 1, 2)
    rows = []
    for m in range(9 * 60 + 30, 16 * 60 + 1):
        hh, mm = divmod(m, 60)
        t = time(hh, mm)
        if m <= 9 * 60 + 45:
            price = 100.0 + (m - (9 * 60 + 30)) * (10.0 / 15.0)  # 100 -> 110 over 15 bars
        elif m <= 10 * 60:
            price = 110.0 - (m - (9 * 60 + 45)) * (6.0 / 15.0)  # 110 -> 104 over next 15 bars
        else:
            price = 104.0
        rows.append({"trading_date": d, "ny_time": t, "open": price, "high": price + 0.5,
                     "low": price - 0.5, "close": price})
    rth = pd.DataFrame(rows)
    panel = build_panel(rth)
    assert len(panel) == 1, f"expected exactly 1 day, got {len(panel)}"
    row = panel.iloc[0]
    assert abs(row["first_move"] - 10.0) < 0.6, row["first_move"]
    assert abs(row["second_move"] - (-6.0)) < 0.6, row["second_move"]
    print("Self-test passed: opening-window and follow-on-window moves measured correctly.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    panel = build_panel(rth)
    print(f"  n = {len(panel)} trading days with both windows present")

    print(f"\n{'='*90}\nUnconditioned: does the first-15-min move predict the NEXT 15-min move (reversal expected)?\n{'='*90}")
    r, p = stats.pearsonr(panel["first_move"], panel["second_move"])
    print(f"  corr(first_move, second_move) = {r:+.4f}  p={p:.4f}  n={len(panel)}")
    print(f"  mean first_move={panel['first_move'].mean():+.4f}  mean second_move={panel['second_move'].mean():+.4f}")

    print(f"\n{'='*90}\nBy magnitude of the first move (does a LARGER opening move reverse more?)\n{'='*90}")
    panel["abs_first"] = panel["first_move"].abs()
    terciles = pd.qcut(panel["abs_first"], 3, labels=["small", "medium", "large"])
    for label in ["small", "medium", "large"]:
        grp = panel[terciles == label]
        aligned = -np.sign(grp["first_move"]) * grp["second_move"]  # positive = reversal realized
        t, p = stats.ttest_1samp(aligned, 0)
        print(f"  {label:>7} (n={len(grp)}): mean reversal-aligned second_move={aligned.mean():+.4f}pt  p={p:.4f}")

    print(f"\n{'='*90}\nYear-by-year robustness\n{'='*90}")
    panel["year"] = pd.to_datetime(panel["date"]).dt.year
    for yr, grp in panel.groupby("year"):
        r, p = stats.pearsonr(grp["first_move"], grp["second_move"])
        print(f"  {yr}: n={len(grp)}  corr={r:+.4f}  p={p:.4f}")


if __name__ == "__main__":
    main()
