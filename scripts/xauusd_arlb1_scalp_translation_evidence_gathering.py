"""XAUUSD_ARLB1 Phase 4 (per owner instruction, RESEARCH_RULES.md v22.105+):
investigate translating the registered mechanism into a precise
lower-timeframe/intraday scalp implementation, with a research-derived
stop and realistic transaction costs.

XAUUSD_ARLB1's own registered hypothesis (Trial #1: entry event, fade
direction, London-open Asian-range breakout) is entirely UNMODIFIED --
this is pure Stage 2 execution engineering (Part II Sec II.2/II.9): the
SAME frozen entry population and direction, testing shorter holding
periods and a horizon-appropriate research-derived stop, exactly the
same kind of exit-method engineering already applied to the registered
60-minute version (v22.9x Stage 2 work) and to MNQ_CAA1 (v22.15-22.33).

Step 1: horizon curve -- net-of-real-spread mean return at
5/10/15/20/30/45/60-minute holds, both blocks, to see how much of the
60-minute edge a genuinely shorter "scalp" hold already captures.

Step 2: at the shortest horizon that captures most of the edge, derive
a stop from the DEV block's own MAE distribution at THAT horizon
(matching the catastrophic-only philosophy already validated for both
XAUUSD_ARLB1's own 60-min version and MNQ_CAA1 -- a standard
tighter-percentile stop was shown to hurt expectancy for both), frozen,
applied unchanged to validation.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_arlb1_stage2_exit_comparison import event_paths, baseline_time_exit, stop_plus_time_exit
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
HORIZONS = [5, 10, 15, 20, 30, 45, 60]
BLOCK_SIZE = 30
CATASTROPHIC_MULTIPLES = [2, 3, 4, 5]


def horizon_curve(paths_60, horizons):
    """paths_60 built at horizon=60; slice each path down to shorter horizons."""
    out = {}
    for h in horizons:
        net = []
        for p in paths_60:
            pnl = p["close_pnl"]
            if len(pnl) < h:
                continue
            net.append(pnl[h - 1] - p["entry_spread"])
        out[h] = np.array(net)
    return out


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    dev_paths = event_paths(labeled, DEV_START, DEV_END, 60)
    val_paths = event_paths(labeled, VAL_START, VAL_END, 60)

    print(f"\n{'=' * 90}\nStep 1: horizon curve (net of real spread, SAME frozen entry/direction)\n{'=' * 90}")
    print(f"{'horizon':>8} {'n_dev':>7} {'dev_mean':>9} {'dev_p':>8} {'n_val':>7} {'val_mean':>9} {'val_p':>8}")
    dev_curve = horizon_curve(dev_paths, HORIZONS)
    val_curve = horizon_curve(val_paths, HORIZONS)
    for h in HORIZONS:
        dnet, vnet = dev_curve[h], val_curve[h]
        dres = block_bootstrap_mean(dnet.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        vres = block_bootstrap_mean(vnet.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        print(f"{h:>8} {len(dnet):>7,} {dres.point_estimate:>9.4f} {dres.p_value:>8.4f} "
              f"{len(vnet):>7,} {vres.point_estimate:>9.4f} {vres.p_value:>8.4f}")

    print(f"\n{'=' * 90}\nStep 2: research-derived stop at the selected scalp horizon\n{'=' * 90}")
    for h in [15, 30]:
        print(f"\n--- Candidate scalp horizon: {h} minutes ---")
        dev_paths_h = event_paths(labeled, DEV_START, DEV_END, h)
        val_paths_h = event_paths(labeled, VAL_START, VAL_END, h)
        dev_final_maes = np.array([p["final_mae"] for p in dev_paths_h if not np.isnan(p["final_mae"])])
        p95 = np.percentile(dev_final_maes, 95)
        print(f"  Dev-block {h}-min MAE p95: {p95:.3f} (median={np.median(dev_final_maes):.3f}, "
              f"max={dev_final_maes.max():.3f})")
        for mult in CATASTROPHIC_MULTIPLES:
            stop = mult * p95
            print(f"  --- catastrophic stop = {mult}x p95 = {stop:.3f} ---")
            for label, paths in [("DEV", dev_paths_h), ("VAL", val_paths_h)]:
                baseline = baseline_time_exit(paths, h)
                stopped = stop_plus_time_exit(paths, stop, h)
                n_stopped = sum(1 for p in paths if len(p["running_mae"]) and p["running_mae"].max() >= stop)
                bres = block_bootstrap_mean(baseline.tolist(), block_size=BLOCK_SIZE, n_bootstrap=1500, seed=0)
                sres = block_bootstrap_mean(stopped.tolist(), block_size=BLOCK_SIZE, n_bootstrap=1500, seed=0)
                print(f"    {label}: n={len(baseline)}, baseline_mean={bres.point_estimate:+.4f} (p={bres.p_value:.4f}) "
                      f"-> stop+time_mean={sres.point_estimate:+.4f} (p={sres.p_value:.4f}), stopped={n_stopped}, "
                      f"worst_baseline={baseline.min():.3f}, worst_stopped={stopped.min():.3f}")


if __name__ == "__main__":
    main()
