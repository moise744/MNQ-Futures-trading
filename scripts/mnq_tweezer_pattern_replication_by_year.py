"""Year-by-year replication check on the Tweezer Top/Bottom REVERSAL finding
(mnq_tweezer_pattern_evidence_gathering.py) at the one horizon that cleared
a genuine two-gate pass (10-minute: dev p=0.0040, validation p=0.0413, same
sign). Per Part I Sec 10/11's own standing split-sample discipline, any
two-gate-passing candidate is checked against a finer, individual-year split
before being reported as encouraging.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_tweezer_pattern_evidence_gathering import build_signal, BLOCK_SIZE

HORIZON_MIN = 10
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    sig = build_signal(rth)

    col = f"fwd_ret_{HORIZON_MIN}m"
    print(f"\nYear-by-year replication, Tweezer REVERSAL, {HORIZON_MIN}-minute horizon")
    print("=" * 90)
    for year in YEARS:
        yr = sig[(sig.index.year == year)]
        events = yr[yr["tweezer_fire"] & (yr["event_dir"] != 0)].dropna(subset=[col])
        if len(events) < 30:
            print(f"  {year}: too few events ({len(events)}), skipping")
            continue
        signed = (events[col] * events["event_dir"] * 1).to_numpy()  # REVERSAL = fade, sign=+1 per primary script convention
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig_flag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        sign_str = "+" if res.point_estimate > 0 else "-"
        print(f"  {year}: n={len(events):,}, mean={res.point_estimate:+.6f} ({sign_str}reversal), p={res.p_value:.4f} [{sig_flag}]")


if __name__ == "__main__":
    main()
