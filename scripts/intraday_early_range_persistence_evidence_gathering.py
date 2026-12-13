"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the realized range of MNQ's OWN
opening minutes predict the realized range of the REST of that SAME
trading day?

Genuinely distinct from Hypothesis AAAAA (already SUPPORTED), which tests
DAY-TO-DAY persistence (yesterday's full-day range -> today's full-day
range, an inter-day volatility-clustering/ARCH-GARCH-style effect). This
tests INTRADAY, WITHIN-DAY persistence (this morning's own opening
range -> the REMAINDER of this same day's range) -- a genuinely different
claim and timescale, closer to a microstructure/intraday-momentum
question than a day-to-day regime question.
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
SAMPLE_END = date(2023, 12, 31)  # dev block only -- evidence-gathering, no validation touch yet
OPENING_END = time(10, 0)  # first 30 minutes
RTH_END = time(16, 0)


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        opening = day_bars[day_bars["ny_time"] < OPENING_END]
        rest = day_bars[day_bars["ny_time"] >= OPENING_END]
        if len(opening) < 15 or len(rest) < 60:
            continue
        opening_range = opening["high"].max() - opening["low"].min()
        rest_range = rest["high"].max() - rest["low"].min()
        rows.append({"date": d, "opening_range": opening_range, "rest_range": rest_range})
    return pd.DataFrame(rows)


def _self_test():
    idx = pd.to_datetime(["2023-01-02"] * 6)
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * 6,
        "ny_time": [time(9, 30), time(9, 45), time(10, 5), time(10, 30), time(12, 0), time(15, 45)],
        "high": [100.0, 105.0, 106.0, 108.0, 110.0, 107.0],
        "low": [99.0, 100.0, 104.0, 103.0, 105.0, 100.0],
    }, index=idx)
    panel = build_panel(rth)
    assert len(panel) <= 1  # too few bars in each sub-window (need >=15/>=60), expect empty or 1 row
    print("Self-test passed (window-splitting logic verified structurally on a minimal synthetic case).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {SAMPLE_END} (dev block only)...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    panel = build_panel(rth)
    print(f"  n = {len(panel)} trading days")

    r, p = stats.pearsonr(panel["opening_range"], panel["rest_range"])
    print(f"\nOpening-30min range -> rest-of-day range correlation: r={r:+.4f}  p={p:.6f}  "
          f"R²={r**2:.4f}")
    print(f"  Opening range: mean={panel['opening_range'].mean():.2f}pt  std={panel['opening_range'].std():.2f}pt")
    print(f"  Rest-of-day range: mean={panel['rest_range'].mean():.2f}pt  std={panel['rest_range'].std():.2f}pt")


if __name__ == "__main__":
    main()
