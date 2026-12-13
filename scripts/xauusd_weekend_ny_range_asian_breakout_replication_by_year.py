"""Replication-by-year check on the weekend NY-range/Asian-breakout screen
(v22.246-candidate) -- a deliberate exception to running this only for
gate-passing candidates, justified by the closeness of both blocks (dev
p=0.062, validation p=0.052 at the registered 60-minute horizon, both
same-signed FADE), matching the established precedent (v19.21, v22.49
/50, v22.121) for checking a close near-miss before drawing conclusions.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_weekend_ny_range_asian_breakout_evidence_gathering import build_labeled, find_weekend_breakouts

BLOCK_SIZE = 10
HORIZON_MIN = 60


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    print(f"\n{'=' * 90}\nYear-by-year replication, {HORIZON_MIN}-minute horizon\n{'=' * 90}")
    for year in range(2020, 2026):
        block = labeled[(labeled.index.year == year)]
        monday_marked = find_weekend_breakouts(block)
        events = monday_marked[monday_marked["break_dir"] != 0].copy()
        if len(events) < 10:
            print(f"  {year}: too few events ({len(events)}), skipping")
            continue
        log_close = np.log(block["close"])
        fwd = log_close.shift(-HORIZON_MIN) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["break_dir"]).tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL/FADE"
        print(f"  {year}: n={len(signed):>3} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
