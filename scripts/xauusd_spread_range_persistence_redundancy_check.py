"""Redundancy disclosure check, flagged as a reasonable next step in the
spread-level/forward-volatility follow-up (v22.189): how correlated is
the spread_z classifier with the already-validated range-persistence
classifier's own range_z (v22.166/167)? Aligned onto the same
non-overlapping 30-minute bars (mean spread_z per block vs. that
block's own causal range_z) for a fair comparison.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scipy import stats

from engine.xauusd_corpus import load_range
from xauusd_range_persistence_short_horizon_evidence_gathering import (
    WINDOW_MIN,
    build_signal as build_range_signal,
)
from xauusd_spread_spike_direction_evidence_gathering import build_signal as build_spread_signal


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")

    range_signal = build_range_signal(full)
    spread_signal = build_spread_signal(full)

    spread_mean_per_block = spread_signal["spread_z"].resample(f"{WINDOW_MIN}min", label="right", closed="left").mean()

    merged = range_signal[["range_z"]].join(spread_mean_per_block.rename("spread_z_block"), how="inner").dropna()
    import numpy as np
    merged = merged[np.isfinite(merged["spread_z_block"])]
    r, p = stats.pearsonr(merged["range_z"], merged["spread_z_block"])
    print(f"\nrange_z vs. mean spread_z per 30-min block (full 2020-2025 history, n={len(merged):,}):")
    print(f"  r={r:+.4f}, p={p:.4g}, r-squared={r**2:.4f}")


if __name__ == "__main__":
    main()
