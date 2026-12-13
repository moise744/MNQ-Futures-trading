"""Year-by-year replication check on the overnight-range -> RTH-volatility
classifier (v22.184+), mirroring the diligence already applied to the
overnight-volume version (v22.102) and the clustering-ratio classifier
(v22.1) before either was reported as decisively confirmed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import (
    ADR_WINDOW,
    build_daily_overnight_range,
)
from mnq_overnight_volume_rth_volatility_evidence_gathering import build_rth_realized_vol

BLOCK_SIZE = 5
YEARS = list(range(2020, 2026))


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    daily_orange = build_daily_overnight_range(full, rth)
    daily_orange["orange_avg20"] = daily_orange["overnight_range"].shift(1).rolling(ADR_WINDOW).mean()
    daily_orange["orange_ratio"] = daily_orange["overnight_range"] / daily_orange["orange_avg20"]
    rth_rv = build_rth_realized_vol(rth)
    panel = daily_orange.join(rth_rv.rename("rth_rv"), how="inner").dropna()

    print(f"\nYear-by-year replication:")
    print(f"{'Year':<6}{'n':>6}{'diff':>14}{'p':>10}  Lean")
    for year in YEARS:
        block = panel[panel.index.year == year]
        if len(block) < 60:
            print(f"{year:<6}{len(block):>6}  too few days, skipping")
            continue
        threshold_lo = block["orange_ratio"].quantile(1 / 3)
        threshold_hi = block["orange_ratio"].quantile(2 / 3)
        low = block[block["orange_ratio"] <= threshold_lo]
        high = block[block["orange_ratio"] >= threshold_hi]
        diff = block_bootstrap_difference(high["rth_rv"].tolist(), low["rth_rv"].tolist(),
                                           block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if diff.p_value < 0.05 else ""
        lean = "CONFIRMS" if diff.point_estimate > 0 else "CONTRADICTS"
        print(f"{year:<6}{len(block):>6}{diff.point_estimate:>14.6f}{diff.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
