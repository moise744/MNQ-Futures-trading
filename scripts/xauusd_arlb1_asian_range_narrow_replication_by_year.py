"""Year-by-year replication check on the NARROW-Asian-range-filtered
XAUUSD_ARLB1 subgroup (v22.207+), matching the diligence standard
already applied to the base candidate itself.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_arlb1_asian_range_conditioning_evidence_gathering import build_asian_range_ratio
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
BLOCK_SIZE = 30
YEARS = list(range(2020, 2026))


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)
    asian_ratio = build_asian_range_ratio(labeled)
    log_close = np.log(labeled["close"])
    fwd = log_close.shift(-HORIZON) - log_close

    print(f"\nYear-by-year replication, {HORIZON}-minute horizon, NARROW-Asian-range subgroup only:")
    print(f"{'Year':<6}{'n':>6}{'mean_signed':>16}{'p':>10}  Lean")
    for year in YEARS:
        block = labeled[labeled.index.year == year]
        events = find_breakouts(block)
        events = events[events["break_dir"] != 0].copy()
        events["asian_ratio"] = events["utc_date"].map(lambda d: asian_ratio.get(pd.Timestamp(d), np.nan))
        events = events.dropna(subset=["asian_ratio"])
        if len(events) < 20:
            print(f"{year:<6}{len(events):>6}  too few events, skipping")
            continue
        threshold_lo = events["asian_ratio"].quantile(1 / 3)
        narrow = events[events["asian_ratio"] <= threshold_lo]
        sub_fwd = fwd.reindex(narrow.index).dropna()
        e = narrow.loc[sub_fwd.index]
        if len(sub_fwd) < 20:
            print(f"{year:<6}{len(sub_fwd):>6}  too few usable events, skipping")
            continue
        signed = (sub_fwd * (-e["break_dir"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "FADE" if res.point_estimate > 0 else "BREAKOUT-CONTINUES"
        print(f"{year:<6}{len(signed):>6}{res.point_estimate:>16.6f}{res.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
