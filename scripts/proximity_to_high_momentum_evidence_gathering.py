"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does MNQ's own closing proximity to its
recent (20-trading-day) rolling HIGH predict CONTINUATION (not reversion)
into the next day -- the classic "52-week-high effect" documented in the
academic momentum literature (George & Hwang 2004, and a substantial
subsequent literature), tested here at a much shorter (20-day, not
52-week) rolling window appropriate to this project's own intraday/
scalping-oriented horizon.

Genuinely distinct from every already-closed construction:
- H_XXXXX (consecutive same-direction-DAY streak length) counts how many
  CONSECUTIVE days in a row moved the same direction. This measures
  distance from a rolling PRICE LEVEL (a 20-day high) -- a market can sit
  very close to its own recent high after a choppy, non-monotonic path
  (many up-and-down days that never broke below the recent range), a
  genuinely different condition from a clean directional streak.
- H_WWWWW (close vs. own single-day VWAP) is a WITHIN-day, volume-weighted
  measure, one trading day only. This is a 20-TRADING-DAY rolling PRICE
  extreme, no volume involved at all.
- OOOO/PPPP (efficiency ratio -- net move / total path length, a
  choppiness measure feeding a REVERSION signal) measure path SMOOTHNESS.
  This measures distance from a rolling EXTREME level, feeding the
  opposite (continuation/momentum) prediction the literature actually
  documents for this specific anomaly.
- The already-closed AR(1)/streak/VWAP tests in this project all predict
  REVERSION as their primary finding so far; this candidate is
  deliberately sourced from a well-documented academic anomaly whose own
  literature finds CONTINUATION, a genuinely different a priori direction,
  not chosen after seeing any of this session's own results.

Mechanism (0.6), per George & Hwang's own original account: a price near
its own recent high anchors market participants' attention and reference
points (an availability/anchoring bias) such that good news is
under-reacted to near a recent high (investors reluctant to buy
"expensively" at a fresh extreme) and the resulting slow information
diffusion produces genuine forward continuation once the anchoring bias
resolves. Named loser: a reference-point-anchored participant declining to
extend a position near a recent extreme purely because of the price level
itself, not genuine information, leaving a real continuation opportunity
for participants willing to buy strength.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
ROLLING_WINDOW = 20


def build_daily_closes(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        rows.append({
            "date": d,
            "rth_open": day_bars["open"].iloc[0],
            "rth_close": day_bars["close"].iloc[-1],
        })
    daily = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    daily["rth_move"] = daily["rth_close"] - daily["rth_open"]
    return daily


def build_panel(daily: pd.DataFrame) -> pd.DataFrame:
    """For each day D: proximity of D-1's own close to the rolling 20-day
    high computed using closes strictly BEFORE D-1's own close is included
    (a trailing high over the ROLLING_WINDOW days up to and including
    D-1), predicting day D's own forward move -- strictly causal."""
    daily = daily.sort_values("date").reset_index(drop=True)
    daily["rolling_high"] = daily["rth_close"].rolling(ROLLING_WINDOW).max()
    daily["pct_from_high"] = (daily["rth_close"] - daily["rolling_high"]) / daily["rolling_high"]
    daily["prior_pct_from_high"] = daily["pct_from_high"].shift(1)
    panel = daily.dropna(subset=["prior_pct_from_high"]).reset_index(drop=True)
    return panel[["date", "prior_pct_from_high", "rth_move"]]


def _self_test():
    # A rising sequence of closes -- the rolling high tracks the most recent close closely, so
    # pct_from_high should be small in magnitude (near 0) throughout.
    n = 25
    closes = np.linspace(100.0, 125.0, n)
    daily = pd.DataFrame({
        "date": pd.date_range("2023-01-02", periods=n, freq="B").date,
        "rth_open": closes - 0.5,
        "rth_close": closes,
    })
    daily["rth_move"] = daily["rth_close"] - daily["rth_open"]
    panel = build_panel(daily)
    assert len(panel) > 0, panel
    # For a monotonically rising series, every day's own close IS the rolling high itself ->
    # pct_from_high should be essentially exactly 0 (at its own high) throughout.
    assert (panel["prior_pct_from_high"].abs() < 1e-9).all(), panel["prior_pct_from_high"].describe()

    # A sequence that rises then pulls back sharply -- the final days should show a materially
    # negative pct_from_high (well below the rolling high set earlier in the window).
    closes2 = np.concatenate([np.linspace(100.0, 130.0, 15), np.linspace(129.0, 110.0, 10)])
    daily2 = pd.DataFrame({
        "date": pd.date_range("2023-01-02", periods=25, freq="B").date,
        "rth_open": closes2 - 0.5,
        "rth_close": closes2,
    })
    daily2["rth_move"] = daily2["rth_close"] - daily2["rth_open"]
    panel2 = build_panel(daily2)
    assert panel2["prior_pct_from_high"].iloc[-1] < -0.05, panel2["prior_pct_from_high"].iloc[-1]

    print("Self-test passed (rolling-high proximity construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_closes(rth)
    panel = build_panel(daily)
    print(f"  n = {len(panel)} trading days")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE): prior_pct_from_high -> today's rth_move (predicted POSITIVE, continuation)\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["prior_pct_from_high"], panel["rth_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["prior_pct_from_high"], grp["rth_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")

    print(f"\n{'='*90}\nExtreme subsets (top/bottom decile, for reference only)\n{'='*90}")
    hi = panel[panel["prior_pct_from_high"] >= panel["prior_pct_from_high"].quantile(0.9)]
    lo = panel[panel["prior_pct_from_high"] <= panel["prior_pct_from_high"].quantile(0.1)]
    print(f"  Near own 20-day high (n={len(hi)}): mean next rth_move={hi['rth_move'].mean():+.4f}pt")
    print(f"  Far below own 20-day high (n={len(lo)}): mean next rth_move={lo['rth_move'].mean():+.4f}pt")


if __name__ == "__main__":
    main()
