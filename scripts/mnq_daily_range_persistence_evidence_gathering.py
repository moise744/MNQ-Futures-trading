"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.378+)
-- Track B, a genuinely fresh Question A (magnitude) construction: does a
day's own RTH range level predict the FOLLOWING day's own RTH range --
short-horizon realized-range persistence tested at DAILY resolution,
genuinely distinct from the already-validated 30-minute non-overlapping
window version (v22.166, PROMISING/EXPLORATORY, decisive two-gate pass,
6/6-year replication). Same underlying "coiled spring"/volatility-
clustering account, tested at a materially coarser timescale never
directly checked before -- does the already-confirmed intraday
phenomenon also hold one full trading day ahead, or is it specific to
the ~30-minute scale it was originally validated at?

Also distinct from the overnight-range-to-RTH-volatility family
(v22.185/186, a DIFFERENT SESSION predicting a DIFFERENT SESSION, same
calendar day) -- this tests one full RTH day predicting the immediately
FOLLOWING full RTH day, a same-session, cross-day construction.

Construction: RTH-only, pure OHLC. Daily RTH range (max high - min low)
causally normalized by a trailing 20-day rolling average (shifted, no
lookahead), terciled within each block; forward target = the FOLLOWING
trading day's own RTH range. Question A (magnitude) ONLY, no directional
claim (RESEARCH_RULES.md Sec 6).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1 entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

RANGE_WINDOW_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    grp = rth.groupby("trade_date")
    daily = grp.agg(day_high=("high", "max"), day_low=("low", "min"))
    daily["rth_range"] = daily["day_high"] - daily["day_low"]
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["trailing_avg_range"] = daily["rth_range"].rolling(RANGE_WINDOW_DAYS, min_periods=RANGE_WINDOW_DAYS).mean().shift(1)
    daily["range_ratio"] = daily["rth_range"] / daily["trailing_avg_range"]
    daily["next_day_range"] = daily["rth_range"].shift(-1)
    return daily.dropna(subset=["range_ratio", "next_day_range"])


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    lo = daily["range_ratio"].quantile(1 / 3)
    hi = daily["range_ratio"].quantile(2 / 3)
    low = daily[daily["range_ratio"] <= lo]
    high = daily[daily["range_ratio"] > hi]
    print(f"  n LOW-range days: {len(low):,}, n HIGH-range days: {len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return
    res = block_bootstrap_difference(high["next_day_range"].tolist(), low["next_day_range"].tolist(),
                                      block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  LOW mean next-day range: {low['next_day_range'].mean():.2f}pt")
    print(f"  HIGH mean next-day range: {high['next_day_range'].mean():.2f}pt")
    print(f"  diff={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = rth.copy()
    rth["trade_date"] = rth.index.date

    print("Building daily RTH-range persistence panel...")
    daily = build_daily(rth)
    print(f"Total usable trading days: {len(daily):,}")

    dev = daily[(daily.index >= DEV_START) & (daily.index <= DEV_END)]
    val = daily[(daily.index >= VAL_START) & (daily.index <= VAL_END)]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily-resolution RTH range persistence (full day -> next full day) -- tests whether the")
    print("already-validated 30-minute range-persistence phenomenon (v22.166) also holds at daily scale.")


if __name__ == "__main__":
    main()
