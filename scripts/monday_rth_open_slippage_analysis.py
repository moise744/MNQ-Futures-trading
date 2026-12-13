"""Phase 10 -- Monday-RTH Effect: is the flat LOW/MEDIUM/HIGH (0.5/1.0/2.0pt
round-trip) cost convention a realistic proxy for slippage specifically at
the entry (09:30 ET) and exit (>=16:00 ET) moments, or does the open/close
carry unusually large intra-bar range/gap that the flat assumption might
understate?

This project's own MNQ corpus has no bid/ask -- there is no quoted-spread
data to measure directly. The honest, disclosed proxy used here: compare
the ENTRY bar's own (high-low) range and its gap from the immediately
preceding bar's close, against the same measures computed on a large
population of ORDINARY (non-open) RTH 1-minute bars over the identical
sample. If the entry/exit bars show materially larger range/gap than a
typical bar, that is real evidence the flat cost assumption may understate
realistic slippage at those specific moments; if comparable, that is
evidence the existing convention is already reasonable.

Budget-free Stage 2/Phase 10 diagnostic work (RESEARCH_RULES.md 0.14's own
Operational Deployment Readiness / execution-quality dimension) -- not
logged against the (already exhausted) MNQ variant budget.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.monday_rth_strategy_backtest import COST_TIERS_PT, POINT_VALUE_USD

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2025, 12, 31)
NY_TZ = "America/New_York"


def to_ny(idx: pd.DatetimeIndex) -> pd.DatetimeIndex:
    if idx.tz is None:
        idx = idx.tz_localize("UTC")
    return idx.tz_convert(NY_TZ)


def main():
    print("Loading MNQ 1-minute data, 2020-2025...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    minute = minute.copy()
    ny_time = to_ny(minute.index)
    minute["ny_date"] = ny_time.date
    minute["ny_hour"] = ny_time.hour
    minute["ny_minute"] = ny_time.minute
    minute["ny_dow"] = ny_time.dayofweek  # Monday=0
    minute["bar_range"] = minute["high"] - minute["low"]
    minute["prior_close"] = minute["close"].shift(1)
    minute["gap"] = (minute["open"] - minute["prior_close"]).abs()

    rth = minute[(minute["ny_hour"] >= 9) & ((minute["ny_hour"] < 16) |
                 ((minute["ny_hour"] == 9) & (minute["ny_minute"] >= 30)))].copy()
    # Precisely: 09:30-15:59 inclusive (the RTH window this strategy trades within).
    rth = rth[~((rth["ny_hour"] == 9) & (rth["ny_minute"] < 30))]
    rth = rth[rth["ny_hour"] < 16]

    monday_rth = rth[rth["ny_dow"] == 0]
    print(f"Total RTH 1-minute bars, 2020-2025 (all weekdays): {len(rth):,}")
    print(f"Monday RTH 1-minute bars: {len(monday_rth):,}")

    # ---- Entry bars: the exact 09:30 bar on every Monday. ----
    entry_bars = monday_rth[(monday_rth["ny_hour"] == 9) & (monday_rth["ny_minute"] == 30)].copy()
    # ---- Exit bars: reuse the same robust >=16:00 logic as the fixed Pine script -- the
    #      first bar at/after 16:00 ET on each Monday (from the FULL minute data, since RTH
    #      here is defined as <16:00; the exit bar itself is technically the first post-RTH bar). ----
    post_rth_monday = minute[(minute["ny_dow"] == 0) & (minute["ny_hour"] >= 16)].copy()
    exit_bars = post_rth_monday.sort_index().groupby("ny_date", as_index=False).first()

    # ---- Comparison population: ordinary (non-open, non-exit) Monday RTH bars. ----
    ordinary = monday_rth[~((monday_rth["ny_hour"] == 9) & (monday_rth["ny_minute"] == 30))].copy()

    def summarize(df: pd.DataFrame, col: str, label: str) -> dict:
        vals = df[col].dropna().to_numpy()
        return {"label": label, "n": len(vals), "mean": vals.mean(), "median": np.median(vals),
                "p90": np.percentile(vals, 90), "p99": np.percentile(vals, 99), "max": vals.max()}

    print("\n" + "=" * 100)
    print("1. BAR RANGE (high-low, points) -- entry/exit bars vs. an ordinary RTH bar")
    print("=" * 100)
    rows = [
        summarize(entry_bars, "bar_range", "Entry bar (09:30 ET, n=Mondays)"),
        summarize(exit_bars, "bar_range", "Exit bar (first bar >=16:00 ET)"),
        summarize(ordinary, "bar_range", "Ordinary Monday RTH bar (all other minutes)"),
        summarize(rth, "bar_range", "Ordinary bar, ALL weekdays (largest reference population)"),
    ]
    for r in rows:
        print(f"  {r['label']:<52} n={r['n']:<6} mean={r['mean']:6.2f}  median={r['median']:6.2f}  "
              f"p90={r['p90']:6.2f}  p99={r['p99']:6.2f}  max={r['max']:7.2f}")

    print("\n" + "=" * 100)
    print("2. OPEN-VS-PRIOR-BAR-CLOSE GAP (points) -- entry/exit bars vs. an ordinary RTH bar")
    print("=" * 100)
    rows = [
        summarize(entry_bars, "gap", "Entry bar (09:30 ET)"),
        summarize(exit_bars, "gap", "Exit bar (first bar >=16:00 ET)"),
        summarize(ordinary, "gap", "Ordinary Monday RTH bar"),
        summarize(rth, "gap", "Ordinary bar, ALL weekdays"),
    ]
    for r in rows:
        print(f"  {r['label']:<52} n={r['n']:<6} mean={r['mean']:6.2f}  median={r['median']:6.2f}  "
              f"p90={r['p90']:6.2f}  p99={r['p99']:6.2f}  max={r['max']:7.2f}")

    print("\n" + "=" * 100)
    print("3. WHAT FRACTION OF THE ENTRY/EXIT BAR'S OWN RANGE EXCEEDS THE ASSUMED HALF-COST PER LEG")
    print("=" * 100)
    for tier, pt in COST_TIERS_PT.items():
        half = pt / 2.0
        entry_exceed = (entry_bars["bar_range"] > half).mean()
        exit_exceed = (exit_bars["bar_range"] > half).mean()
        ordinary_exceed = (ordinary["bar_range"] > half).mean()
        print(f"  {tier:<8} (half-cost/leg = {half:.2f}pt): entry bar range exceeds it on "
              f"{entry_exceed:.1%} of Mondays; exit bar on {exit_exceed:.1%}; an ordinary bar on "
              f"{ordinary_exceed:.1%} of minutes")

    print("\n" + "=" * 100)
    print("4. DOLLAR-TERMS SUMMARY")
    print("=" * 100)
    print(f"  Point value: ${POINT_VALUE_USD:.2f}/pt   Cost tiers (RT): "
          f"{ {k: f'{v}pt (${v*POINT_VALUE_USD:.2f})' for k, v in COST_TIERS_PT.items()} }")
    entry_mean_range_usd = entry_bars["bar_range"].mean() * POINT_VALUE_USD
    print(f"  Entry bar's own mean range in dollar terms: ${entry_mean_range_usd:.2f} "
          f"(for reference against the assumed MEDIUM round-trip cost of "
          f"${COST_TIERS_PT['MEDIUM'] * POINT_VALUE_USD:.2f})")

    print("\nBudget-free Phase 10 diagnostic. Not logged against the MNQ variant budget.")


if __name__ == "__main__":
    main()
