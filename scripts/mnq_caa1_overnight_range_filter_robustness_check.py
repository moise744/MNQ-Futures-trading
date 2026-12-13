"""Parameter-robustness check (Part I Sec 11 / Part II Sec II.7's own
threshold-artifact-risk discipline) on the overnight-range entry filter
for MNQ_CAA1 (v22.206): does the finding depend on the exact bottom
-tercile cutoff, or hold under reasonable perturbation (bottom 25%,
40%, 50%)? Mirrors the already-established precedent for the base
candidate's own parameter grid (v22.9) and the expanding-wedge
candidate's own K-sweep (v22.182).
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
CUTOFFS = [0.25, 1 / 3, 0.40, 0.50]
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth_full: pd.DataFrame, orange_ratio: pd.Series, start: str, end: str, label: str):
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    block = find_absorption_tests(raw_block, vol_thresh)
    events = block[block["test_dir"] != 0].copy()
    events["trade_date"] = pd.to_datetime(events.index.date)
    events["orange_ratio"] = events["trade_date"].map(orange_ratio)
    events = events.dropna(subset=["orange_ratio"])

    log_close = np.log(rth_full["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close

    for cutoff in CUTOFFS:
        threshold = events["orange_ratio"].quantile(cutoff)
        low = events[events["orange_ratio"] <= threshold]
        sub_fwd = fwd.reindex(low.index).dropna()
        e = low.loc[sub_fwd.index]
        if len(sub_fwd) < 30:
            print(f"  cutoff={cutoff:.2f} {label}: too few events")
            continue
        signed = (sub_fwd * e["test_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "CONTINUATION" if res.point_estimate > 0 else "FADE"
        print(f"  cutoff={cutoff:.2f} {label:<10} n={len(signed):>4}  mean={res.point_estimate:+.6f}  "
              f"p={res.p_value:.4f}  {lean} {sig}")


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

    print(f"\n{'=' * 78}\nDEVELOPMENT\n{'=' * 78}")
    run_block(rth, orange_ratio, DEV_START, DEV_END, "DEV")
    print(f"\n{'=' * 78}\nVALIDATION\n{'=' * 78}")
    run_block(rth, orange_ratio, VAL_START, VAL_END, "VALIDATION")


if __name__ == "__main__":
    main()
