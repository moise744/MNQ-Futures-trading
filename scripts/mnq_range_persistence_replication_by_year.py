"""Year-by-year replication check on the range-persistence magnitude
finding (mnq_range_persistence_short_horizon_evidence_gathering.py),
per Part I Sec 11/68's own replication-across-time discipline and the
Sec 72-style "one-year concentration" caution already applied
throughout this program.

Budget-free Discovery-phase diagnostic (RESEARCH_RULES.md Part II Sec II.12).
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
from mnq_range_persistence_short_horizon_evidence_gathering import BLOCK_SIZE, EXTREME_DECILE, build_signal


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    bars = build_signal(rth)

    n_persistence, n_significant = 0, 0
    n_years = 0
    for year in range(2020, 2026):
        block = bars[(bars.index >= pd.Timestamp(f"{year}-01-01", tz="America/New_York")) &
                     (bars.index <= pd.Timestamp(f"{year}-12-31", tz="America/New_York"))]
        valid = block.dropna(subset=["range_z", "fwd_range"])
        if len(valid) < 500:
            print(f"  {year}: too little data, skipping")
            continue
        threshold = valid["range_z"].quantile(EXTREME_DECILE)
        compressed = valid.loc[valid["range_z"] <= threshold, "fwd_range"]
        others = valid.loc[valid["range_z"] > threshold, "fwd_range"]
        res = block_bootstrap_difference(compressed.tolist(), others.tolist(), block_size_a=BLOCK_SIZE,
                                          block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "persistence" if res.point_estimate < 0 else "reversion"
        if res.point_estimate < 0:
            n_persistence += 1
        if res.p_value < 0.05:
            n_significant += 1
        n_years += 1
        print(f"  {year}: n_compression={len(compressed):,}, diff={res.point_estimate:+.4f}, "
              f"p={res.p_value:.4f} [{sig}] ({lean})")

    print(f"\n{n_persistence}/{n_years} years lean persistence; {n_significant}/{n_years} individually significant.")


if __name__ == "__main__":
    main()
