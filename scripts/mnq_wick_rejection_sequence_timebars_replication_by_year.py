"""Immediate year-by-year replication check on the wick-rejection-sequence
screen's own time-bar result (mnq_wick_rejection_sequence_multi_representation.py),
triggered by the dev-insignificant/validation-significant same-sign asymmetry
at 3m/5m (Part I Sec 10's own standing escalation rule) -- run before any
conclusion is drawn, not after.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_wick_rejection_sequence_multi_representation import build_wick_sequence_signal

BLOCK_SIZE = 30
HORIZONS = [3, 5]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    sig = build_wick_sequence_signal(rth)
    events = sig[sig["event_dir"] != 0].copy()
    events["year"] = events.index.year

    print(f"\nYear-by-year replication, time-bar wick-rejection-sequence, horizons={HORIZONS}m\n")
    for year in range(2020, 2026):
        yr = events[events["year"] == year]
        for h in HORIZONS:
            col = f"fwd_ret_{h}b"
            sub = yr.dropna(subset=[col])
            if len(sub) < 30:
                print(f"  {year} h={h}m: too few obs (n={len(sub)}), skipping")
                continue
            signed = sub[col] * sub["event_dir"]
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig_flag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "REVERSAL" if res.point_estimate > 0 else "CONTINUATION"
            print(f"  {year} h={h}m: n={len(sub):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig_flag}] ({lean})")


if __name__ == "__main__":
    main()
