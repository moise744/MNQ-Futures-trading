"""Stage 2 follow-up: catastrophic-only stop test for XAUUSD_ARLB1,
mirroring MNQ_CAA1's own successful v22.33 approach after the standard
75th-percentile stop (xauusd_arlb1_stage2_exit_comparison.py) was found
to hurt expectancy (validation loses significance under it). Tests
multiples of the dev-block's own 95th-percentile MAE as a stop set far
outside normal variation, explicitly designed to almost never fire.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_arlb1_stage2_exit_comparison import HORIZON, event_paths, stop_plus_time_exit
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
MULTIPLES = [2, 3, 4, 5]
BLOCK_SIZE = 30


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    dev_paths = event_paths(labeled, DEV_START, DEV_END, HORIZON)
    val_paths = event_paths(labeled, VAL_START, VAL_END, HORIZON)

    dev_final_maes = np.array([p["final_mae"] for p in dev_paths if not np.isnan(p["final_mae"])])
    p95 = np.percentile(dev_final_maes, 95)
    print(f"Dev-block 60-min MAE p95: {p95:.3f}\n")

    for mult in MULTIPLES:
        stop = mult * p95
        print(f"--- multiple={mult}x p95, stop={stop:.3f} ---")
        for label, paths in [("DEV", dev_paths), ("VAL", val_paths)]:
            b = stop_plus_time_exit(paths, stop, HORIZON)
            n_stopped = sum(1 for p in paths if len(p["running_mae"]) and p["running_mae"].max() >= stop)
            res = block_bootstrap_mean(b.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
            print(f"  {label}: n={len(b)}, stopped={n_stopped}, mean={res.point_estimate:+.4f}, "
                  f"p={res.p_value:.4f}, worst={b.min():.3f}")
        print()


if __name__ == "__main__":
    main()
