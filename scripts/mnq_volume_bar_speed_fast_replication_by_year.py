"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.308+) --
immediate year-by-year replication check on the volume-bar speed
-continuation screen, triggered by Part I Sec 10's own standing rule:
the FAST subset's own 1-volume-bar horizon hit the dev-insignificant/
validation-significant SAME-SIGN asymmetry that section flags as
suspicious (dev p=0.7873 continuation-leaning, validation p=0.0007
SIGNIFICANT continuation-leaning). Checked BEFORE being reported as
encouraging, not after.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.alt_bars import build_volume_bars
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_volume_bar_speed_continuation_evidence_gathering import build_signal, SPEED_DECILE, BLOCK_SIZE

HORIZON_BARS = 1
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def run_year(sig: pd.DataFrame, year: int):
    block = sig[sig.index.year == year]
    valid = block.dropna(subset=["duration_z"])
    valid = valid[valid["direction"] != 0]
    fast_thresh = valid["duration_z"].quantile(SPEED_DECILE)
    fast_g = valid[valid["duration_z"] <= fast_thresh]

    col = f"fwd_ret_{HORIZON_BARS}b"
    sub = fast_g.dropna(subset=[col])
    if len(sub) < 30:
        print(f"  {year}: too few events (n={len(sub)}), skipping")
        return
    signed = sub[col] * sub["direction"]
    res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig_str = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"  {year}: n={len(sub):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig_str}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    vbars = build_volume_bars(rth, window_days=20, target_bars_per_day=60)
    sig = build_signal(vbars)

    print(f"\n{'=' * 90}\nYear-by-year replication, FAST subset, {HORIZON_BARS}-volume-bar horizon "
          f"(escalation per Part I Sec 10)\n{'=' * 90}")
    for y in YEARS:
        run_year(sig, y)


if __name__ == "__main__":
    main()
