"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.396+)
-- Track B, a genuinely fresh Question A (magnitude) construction: does a
CALENDAR WEEK's own RTH range predict the FOLLOWING week's own RTH range
-- extends the already-validated "coiled spring"/volatility-clustering
range-persistence chain to WEEKLY resolution, the one timescale in that
chain never directly tested. The phenomenon is already confirmed at:
  - 30-minute non-overlapping windows (v22.166, PROMISING/EXPLORATORY,
    decisive two-gate pass, 6/6-year replication)
  - overnight-session range, night-to-night (v22.185/382, PROMISING/
    EXPLORATORY, decisive two-gate pass, 6/6-year replication)
  - full daily RTH range, day-to-day (v22.379, PROMISING/EXPLORATORY,
    decisive two-gate pass, 6/6-year replication)
This screen asks whether the same clustering structure survives
aggregation all the way up to a full trading week, or attenuates/
vanishes at that coarser scale (a genuinely open question -- volatility
clustering is well-documented to decay with the sampling interval in the
academic GARCH/realized-vol literature, so a null or weak result here
would itself be informative, not merely another closed screen).

Construction: RTH-only, pure OHLC. Weekly RTH range = max(daily highs)
- min(daily lows) across all RTH trading days in a single ISO calendar
week (fully known only once the week closes -- causal by construction,
no forward information used to define the CURRENT week's own range).
Causally normalized by a trailing 8-week rolling average (shifted one
week, so the current week's own reading never contaminates its own
baseline), terciled within each block; forward target = the immediately
FOLLOWING calendar week's own RTH range. Question A (magnitude) ONLY --
no directional claim (RESEARCH_RULES.md Sec 6).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1 entirely untouched.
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

TRAILING_WEEKS = 8
BLOCK_SIZE = 4  # weekly obs are already non-overlapping/independent-ish; small block for mild residual serial dep.
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_weekly(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(day_high=("high", "max"), day_low=("low", "min"))
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    # ISO calendar week key -- ties every RTH trading day to its own Mon-Sun week.
    iso = daily.index.isocalendar()
    daily["week_key"] = iso["year"].astype(str) + "-W" + iso["week"].astype(str).str.zfill(2)

    wk = daily.groupby("week_key").agg(
        week_start=("day_high", lambda s: daily.loc[s.index, :].index.min()),
        week_high=("day_high", "max"),
        week_low=("day_low", "min"),
        n_days=("day_high", "size"),
    )
    wk = wk.sort_values("week_start")
    wk = wk[wk["n_days"] >= 2]  # drop degenerate short weeks (holidays) that would distort the range measure
    wk["week_range"] = wk["week_high"] - wk["week_low"]
    wk["trailing_avg_range"] = wk["week_range"].rolling(TRAILING_WEEKS, min_periods=TRAILING_WEEKS).mean().shift(1)
    wk["range_ratio"] = wk["week_range"] / wk["trailing_avg_range"]
    wk["next_week_range"] = wk["week_range"].shift(-1)
    wk = wk.set_index("week_start")
    return wk.dropna(subset=["range_ratio", "next_week_range"])


def run_block(wk: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    lo = wk["range_ratio"].quantile(1 / 3)
    hi = wk["range_ratio"].quantile(2 / 3)
    low = wk[wk["range_ratio"] <= lo]
    high = wk[wk["range_ratio"] > hi]
    print(f"  n LOW-range weeks: {len(low):,}, n HIGH-range weeks: {len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return None
    res = block_bootstrap_difference(high["next_week_range"].tolist(), low["next_week_range"].tolist(),
                                      block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  LOW mean next-week range: {low['next_week_range'].mean():.1f}pt")
    print(f"  HIGH mean next-week range: {high['next_week_range'].mean():.1f}pt")
    print(f"  diff={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}]")
    return res


def run_year(wk: pd.DataFrame, year: int):
    sub = wk[wk.index.year == year]
    lo = sub["range_ratio"].quantile(1 / 3)
    hi = sub["range_ratio"].quantile(2 / 3)
    low = sub[sub["range_ratio"] <= lo]
    high = sub[sub["range_ratio"] > hi]
    if len(low) < 8 or len(high) < 8:
        print(f"  {year}: too few obs (low={len(low)}, high={len(high)}), skipping")
        return
    res = block_bootstrap_difference(high["next_week_range"].tolist(), low["next_week_range"].tolist(),
                                      block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0)
    sig = "SIG" if res.p_value < 0.05 else "ns"
    sign = "+" if res.point_estimate > 0 else "-"
    print(f"  {year}: n_low={len(low)} n_high={len(high)} diff={res.point_estimate:+.2f} p={res.p_value:.4f} [{sig}] sign={sign}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building weekly RTH-range persistence panel...")
    wk = build_weekly(rth)
    print(f"Total usable calendar weeks: {len(wk):,}")

    dev = wk[(wk.index >= DEV_START) & (wk.index <= DEV_END)]
    val = wk[(wk.index >= VAL_START) & (wk.index <= VAL_END)]

    dev_res = run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    val_res = run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    both_sig = (dev_res is not None and dev_res.p_value < 0.05
                and val_res is not None and val_res.p_value < 0.05)
    same_sign = (dev_res is not None and val_res is not None
                 and np.sign(dev_res.point_estimate) == np.sign(val_res.point_estimate))

    if both_sig and same_sign:
        print(f"\n{'=' * 90}\nTwo-gate PASS -- running year-by-year replication check\n{'=' * 90}")
        for year in range(2020, 2026):
            run_year(wk, year)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Weekly-resolution RTH range persistence (full week -> next full week) -- tests whether the")
    print("already-validated 30-min/overnight/daily range-persistence chain (v22.166/185/382/379) also")
    print("holds at the coarsest timescale tried, or attenuates at weekly aggregation.")


if __name__ == "__main__":
    main()
