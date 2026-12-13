"""Year-by-year replication check on the LOW-overnight-range-filtered
MNQ_CAA1 subgroup (v22.205+), matching the diligence standard already
applied to MNQ_CAA1 itself (v22.8) before this filter's own discovery.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import HIGH_VOLUME_TERCILE, compute_vol_ratio, find_absorption_tests
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels, to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import ADR_WINDOW, build_daily_overnight_range

BLOCK_SIZE = 30
HORIZON_MIN = 15
YEARS = list(range(2020, 2026))


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    orange = build_daily_overnight_range(full, rth)
    orange["orange_avg20"] = orange["overnight_range"].shift(1).rolling(ADR_WINDOW).mean()
    orange_ratio = orange["overnight_range"] / orange["orange_avg20"]
    log_close = np.log(rth["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close

    print(f"\nYear-by-year replication, {HORIZON_MIN}-minute horizon, LOW-overnight-range subgroup only:")
    print(f"{'Year':<6}{'n':>6}{'mean_signed':>16}{'p':>10}  Lean")
    for year in YEARS:
        block = rth[rth.index.year == year]
        vol_thresh = block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
        marked = find_absorption_tests(block, vol_thresh)
        events = marked[marked["test_dir"] != 0].copy()
        events["trade_date"] = pd.to_datetime(events.index.date)
        events["orange_ratio"] = events["trade_date"].map(orange_ratio)
        events = events.dropna(subset=["orange_ratio"])
        if len(events) < 20:
            print(f"{year:<6}{len(events):>6}  too few events, skipping")
            continue
        threshold_lo = events["orange_ratio"].quantile(1 / 3)
        low = events[events["orange_ratio"] <= threshold_lo]
        sub_fwd = fwd.reindex(low.index).dropna()
        e = low.loc[sub_fwd.index]
        if len(sub_fwd) < 20:
            print(f"{year:<6}{len(sub_fwd):>6}  too few usable events, skipping")
            continue
        signed = (sub_fwd * e["test_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "CONTINUATION" if res.point_estimate > 0 else "FADE"
        print(f"{year:<6}{len(signed):>6}{res.point_estimate:>16.6f}{res.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
