"""Year-by-year replication check on the overnight swing-density
night-to-night persistence classifier (v22.376-companion) -- per the
program's own standing split-sample discipline (Part I Sec 10/11), any
promising pooled two-block result is checked against a finer split
before being reported as encouraging.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_overnight_swing_count_rth_evidence_gathering import build_daily
from mnq_overnight_swing_density_nextday_persistence_evidence_gathering import add_next_night_density

YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus...")
    full = load_continuous_front_month(roll_adjust=True)
    daily = build_daily(full)
    daily = add_next_night_density(daily)

    print(f"\n{'=' * 90}\nYear-by-year replication: swing density -> next night's own density\n{'=' * 90}")
    for year in YEARS:
        sub = daily[(daily.index >= pd.Timestamp(f"{year}-01-01").date()) &
                    (daily.index <= pd.Timestamp(f"{year}-12-31").date())]
        terciles = sub["swing_density"].quantile([1 / 3, 2 / 3])
        low = sub[sub["swing_density"] <= terciles.iloc[0]]
        high = sub[sub["swing_density"] > terciles.iloc[1]]
        if len(low) < 15 or len(high) < 15:
            print(f"  {year}: too few obs (n_low={len(low)}, n_high={len(high)}), skipping")
            continue
        res = block_bootstrap_difference(high["next_swing_density"].tolist(), low["next_swing_density"].tolist(),
                                          block_size_a=5, block_size_b=5, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        sign = "+" if res.point_estimate > 0 else ""
        print(f"  {year}: n_low={len(low)}, n_high={len(high)}, diff={sign}{res.point_estimate:.6f}, "
              f"p={res.p_value:.4f} [{sig}]")


if __name__ == "__main__":
    main()
