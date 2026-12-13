"""Stage 2 follow-up on MNQ_CAA1 (continuation after absorption): a
CATASTROPHIC-ONLY stop, genuinely distinct from the two stop designs
already tested and shown to hurt expectancy (v22.15's own fixed
75th-percentile-of-MAE stop, and v22.16's own structural test-bar-range
stop). Both prior designs cut in at a distance close to "normal" adverse
excursion, which is exactly why they hurt -- per the disclosed tail-risk
finding (v22.17), MNQ_CAA1's own return distribution is heavy-tailed
enough (excess kurtosis 10.5 dev / 36.5 validation) that a stop sized to
cut typical losses short regularly interrupts trades that would otherwise
have recovered.

This screen tests a stop sized to trigger ONLY on a genuinely
catastrophic adverse excursion -- several multiples of the development
block's own 95th-percentile 15-minute MAE (92.0 points) -- explicitly
designed to almost never fire on an ordinary trade, only capping the kind
of outlier seen in validation (787.5 points, 7.9x that same p95). If this
kind of stop leaves expectancy roughly intact while still capping the
true tail, it materially changes the position-sizing conversation (v22.17)
by shrinking the tail the sizing convention has to cover in the first
place.

METHODOLOGY: identical two-gate discipline as v22.15/v22.16 -- the stop
distance is derived from the DEVELOPMENT block's own 15-minute MAE
distribution ONLY (a multiple of its own 95th percentile), frozen, and
applied UNCHANGED to validation. Reuses the exact event/path-construction
and cost-reporting infrastructure from mnq_caa1_stage2_exit_comparison.py
verbatim (Part II Sec II.8 reuse discipline).

Budget-free Stage 2 work on an already-registered Stage 1 trial (MNQ_CAA1,
MNQ-OHLC ledger, 1/60 used) -- not a new formal trial, no additional
variant budget consumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_caa1_stage2_exit_comparison import (
    ASSUMED_ROUNDTURN_COST_POINTS,
    BLOCK_SIZE,
    HORIZON,
    baseline_time_exit,
    event_paths,
    report,
    stop_plus_time_exit,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
CATASTROPHIC_MULTIPLES = [3.0, 4.0]  # multiples of the dev-block's own 95th-percentile 15-min MAE


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    def get_events(start, end):
        raw_block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
        vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
        marked = find_absorption_tests(raw_block, vol_thresh)
        return marked[marked["test_dir"] != 0]

    dev_events = get_events(DEV_START, DEV_END)
    val_events = get_events(VAL_START, VAL_END)

    dev_paths = event_paths(rth, dev_events, HORIZON)
    val_paths = event_paths(rth, val_events, HORIZON)

    dev_final_maes = np.array([p["final_mae"] for p in dev_paths if not np.isnan(p["final_mae"])])
    val_final_maes = np.array([p["final_mae"] for p in val_paths if not np.isnan(p["final_mae"])])
    dev_p95 = float(np.percentile(dev_final_maes, 95))
    print(f"Dev-block 15-min MAE p95 (frozen basis): {dev_p95:.2f} points")
    print(f"Dev-block own max MAE: {dev_final_maes.max():.2f} points ({dev_final_maes.max()/dev_p95:.2f}x p95)")
    print(f"Validation-block own max MAE: {val_final_maes.max():.2f} points ({val_final_maes.max()/dev_p95:.2f}x dev p95)")

    for mult in CATASTROPHIC_MULTIPLES:
        stop_points = mult * dev_p95
        print(f"\n{'#' * 78}\nCATASTROPHIC STOP = {mult:.0f}x dev p95 = {stop_points:.2f} points (${stop_points*2:.0f}/contract)\n{'#' * 78}")
        for label, paths in [("DEVELOPMENT", dev_paths), ("VALIDATION", val_paths)]:
            print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
            a = baseline_time_exit(paths, HORIZON)
            b = stop_plus_time_exit(paths, stop_points, HORIZON)
            stopped_out = sum(1 for p in paths if len(p["running_mae"]) and p["running_mae"].max() >= stop_points if len(p["close_pnl"]))
            print(f"  Method A (baseline, no stop):")
            report("    ", a)
            print(f"  Method B (catastrophic stop={stop_points:.1f}pt), stopped out: "
                  f"{stopped_out}/{len(paths)} ({100*stopped_out/len(paths):.2f}%):")
            report("    ", b)

    print(f"\n{'=' * 78}\nDiscovery-phase Stage 2 conclusion (not a new formal trial)")
    print("=" * 78)
    print("Stop derived from DEV-block p95 MAE only, frozen, applied unchanged to validation. If expectancy")
    print("stays intact while capping the true outlier, this reshapes the position-sizing conversation (v22.17)")
    print("by shrinking the tail the sizing convention needs to cover.")


if __name__ == "__main__":
    main()
