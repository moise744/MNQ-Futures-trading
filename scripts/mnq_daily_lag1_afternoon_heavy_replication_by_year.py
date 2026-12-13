"""Deliberate year-by-year replication check on the AFTERNOON-heavy
volume-timing conditioning cell of the daily lag-1 return autocorrelation
candidate (mnq_daily_lag1_return_volume_timing_evidence_gathering.py,
v22.364), justified by the established precedent (v19.21, v22.49-50,
v22.121, v22.246) of checking a candidate whose own ordering held
consistently across both blocks (even without individual validation
significance) before drawing further conclusions.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_daily_lag1_return_volume_timing_evidence_gathering import build_daily
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

BLOCK_SIZE = 5
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily = build_daily(rth)

    daily = daily.dropna(subset=["prior_dir", "session_ret", "prior_volume_skew"])
    daily = daily[daily["prior_dir"] != 0]
    # freeze the tercile boundaries once, over the full 2020-2025 sample, matching the pooled
    # convention already used elsewhere for a year-by-year check (e.g. v22.121, v22.246)
    tercile = pd.qcut(daily["prior_volume_skew"], 3, labels=["MORNING_heavy", "MID", "AFTERNOON_heavy"])
    daily = daily.assign(tercile=tercile)
    afternoon = daily[daily["tercile"] == "AFTERNOON_heavy"]

    print("\nYear-by-year replication, AFTERNOON-heavy tercile, REVERSAL account")
    print("=" * 90)
    for year in YEARS:
        yr = afternoon[afternoon.index.year == year]
        if len(yr) < 20:
            print(f"  {year}: too few events ({len(yr)}), skipping")
            continue
        signed = (yr["session_ret"] * yr["prior_dir"] * -1).to_numpy()  # REVERSAL = -1 * prior_dir
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        sign_str = "+" if res.point_estimate > 0 else "-"
        print(f"  {year}: n={len(yr):,}, mean={res.point_estimate:+.6f} ({sign_str}reversal), p={res.p_value:.4f} [{sigflag}]")


if __name__ == "__main__":
    main()
