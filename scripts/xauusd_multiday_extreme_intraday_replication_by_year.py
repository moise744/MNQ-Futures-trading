"""Year-by-year replication check on the XAU/USD multi-day-extreme
intraday-hold screen -- required escalation per Part I Sec 10 given the
pooled result's own suspicious shape (development not significant,
validation significant, same sign).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_multiday_extreme_intraday_reversal_evidence_gathering import build_daily_panel

EXTREME_DECILE = 0.10
BLOCK_SIZE = 5


def main():
    print("Loading XAU/USD 1-minute Dukascopy corpus...")
    full = load_range("2019-10-01", "2026-01-01")
    ny = build_ny_session(full)
    daily_full = build_daily_panel(ny)

    print(f"\n{'=' * 90}\nYear-by-year replication (REVERSAL direction)\n{'=' * 90}")
    for year in range(2020, 2026):
        block = daily_full[daily_full.index.year == year]
        if len(block) < 50:
            print(f"  {year}: too few days ({len(block)}), skipping")
            continue
        lo = block["trigger_z"].quantile(EXTREME_DECILE)
        hi = block["trigger_z"].quantile(1 - EXTREME_DECILE)
        extreme = block[(block["trigger_z"] <= lo) | (block["trigger_z"] >= hi)]
        signed = (extreme["today_ret"] * -np.sign(extreme["trigger_z"])).tolist()
        if len(signed) < 10:
            print(f"  {year}: too few events ({len(signed)}), skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "REVERSAL" if res.point_estimate > 0 else "CONTINUATION"
        print(f"  {year}: n={len(signed):>3} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
