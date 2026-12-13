"""Year-by-year replication check on the MNQ Roll-implied-spread magnitude
classifier (v22.290, decisive two-gate pass at all 3 horizons, both
blocks p=0.0000), matching the established diligence precedent already
applied to every other magnitude classifier in this program (clustering
-ratio, range-persistence, VPIN, GVZ-level, etc.). 10-minute horizon,
one cell per year, 2020-2025.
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
from mnq_roll_implied_spread_volatility_evidence_gathering import build_panel, BLOCK_SIZE


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    panel = build_panel(rth)

    print(f"\n{'=' * 78}\nYear-by-year replication, 10-minute horizon\n{'=' * 78}")
    for year in range(2020, 2026):
        block = panel[panel.index.year == year]
        if len(block) < 100:
            print(f"  {year}: too few bars, skipping")
            continue
        lo = block["roll_spread"].quantile(1 / 3)
        hi = block["roll_spread"].quantile(2 / 3)
        low_g = block[block["roll_spread"] <= lo]["fwd_vol_10"].dropna()
        high_g = block[block["roll_spread"] >= hi]["fwd_vol_10"].dropna()
        res = block_bootstrap_difference(high_g.tolist(), low_g.tolist(),
                                          block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        print(f"  {year}: n_low={len(low_g):,} n_high={len(high_g):,} diff={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}]")


if __name__ == "__main__":
    main()
