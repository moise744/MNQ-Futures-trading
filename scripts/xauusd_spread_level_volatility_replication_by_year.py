"""Year-by-year replication check on the spread-level/forward-volatility
classifier (v22.187+), given the decisive but mechanism-contradicting
pooled result (HIGH spread -> SMALLER forward vol, the opposite of the
pre-registered "market-maker anticipates volatility" account).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.xauusd_corpus import load_range
from xauusd_spread_spike_direction_evidence_gathering import EXTREME_DECILE, build_signal

BLOCK_SIZE = 30
HORIZON_MIN = 15
YEARS = list(range(2020, 2026))


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    signal = build_signal(full)
    log_close = np.log(signal["close"])
    fwd_ret = log_close.diff()
    signal["fwd_rv"] = fwd_ret.rolling(HORIZON_MIN).std().shift(-HORIZON_MIN)

    print(f"\nYear-by-year replication, {HORIZON_MIN}-minute horizon:")
    print(f"{'Year':<6}{'diff':>14}{'p':>10}  Lean")
    for year in YEARS:
        block = signal[signal.index.year == year].dropna(subset=["spread_z", "fwd_rv"])
        threshold_lo = block["spread_z"].quantile(1 - EXTREME_DECILE)
        threshold_hi = block["spread_z"].quantile(EXTREME_DECILE)
        low = block[block["spread_z"] <= threshold_lo]
        high = block[block["spread_z"] >= threshold_hi]
        diff = block_bootstrap_difference(high["fwd_rv"].tolist(), low["fwd_rv"].tolist(),
                                           block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if diff.p_value < 0.05 else ""
        lean = "CONFIRMS mechanism" if diff.point_estimate > 0 else "CONTRADICTS mechanism"
        print(f"{year:<6}{diff.point_estimate:>14.6f}{diff.p_value:>10.4f}  {lean} {sig}")


if __name__ == "__main__":
    main()
