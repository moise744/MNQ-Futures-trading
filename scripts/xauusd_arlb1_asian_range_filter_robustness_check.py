"""Parameter-robustness check (Part I Sec 11 / Part II Sec II.7's own
threshold-artifact-risk discipline) on the Asian-range entry filter for
XAUUSD_ARLB1 (v22.208): does the finding depend on the exact bottom
-tercile cutoff, or hold under reasonable perturbation (bottom 25%,
40%, 50%)? Mirrors the already-established precedent for the analogous
MNQ_CAA1 overnight-range filter (v22.207).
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
CUTOFFS = [0.25, 1 / 3, 0.40, 0.50]
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(full: pd.DataFrame, asian_ratio: pd.Series, start: str, end: str, label: str):
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    events = find_breakouts(block)
    events = events[events["break_dir"] != 0].copy()
    events["asian_ratio"] = events["utc_date"].map(lambda d: asian_ratio.get(pd.Timestamp(d), np.nan))
    events = events.dropna(subset=["asian_ratio"])

    log_close = np.log(block["close"])
    fwd = log_close.shift(-HORIZON) - log_close

    for cutoff in CUTOFFS:
        threshold = events["asian_ratio"].quantile(cutoff)
        narrow = events[events["asian_ratio"] <= threshold]
        sub_fwd = fwd.reindex(narrow.index).dropna()
        e = narrow.loc[sub_fwd.index]
        if len(sub_fwd) < 30:
            print(f"  cutoff={cutoff:.2f} {label}: too few events")
            continue
        signed = (sub_fwd * (-e["break_dir"])).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "FADE" if res.point_estimate > 0 else "CONTINUATION"
        print(f"  cutoff={cutoff:.2f} {label:<10} n={len(signed):>4}  mean={res.point_estimate:+.6f}  "
              f"p={res.p_value:.4f}  {lean} {sig}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)
    asian_ratio = build_asian_range_ratio(labeled)

    print(f"\n{'=' * 78}\nDEVELOPMENT\n{'=' * 78}")
    run_block(labeled, asian_ratio, DEV_START, DEV_END, "DEV")
    print(f"\n{'=' * 78}\nVALIDATION\n{'=' * 78}")
    run_block(labeled, asian_ratio, VAL_START, VAL_END, "VALIDATION")


if __name__ == "__main__":
    main()
