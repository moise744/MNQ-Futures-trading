"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.305+) --
immediate year-by-year replication check on the Roll-spread-spike x
clustering-ratio conditioning screen, triggered by Part I Sec 10's own
standing rule: the HIGH-clustering subset's own 15-minute cell hit the
dev-insignificant/validation-significant SAME-SIGN asymmetry that
section flags as suspicious (dev p=0.3267 reversion-leaning, validation
p=0.0147 SIGNIFICANT reversion-leaning). Checked BEFORE being reported
as encouraging, not after.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_roll_spread_spike_direction_evidence_gathering import build_signal as build_roll_signal, EXTREME_DECILE, BLOCK_SIZE
from mnq_activity_clustering_ratio_magnitude_evidence_gathering import build_signal as build_clustering_signal

HORIZON_MIN = 15
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def run_year(rth: pd.DataFrame, year: int):
    block = rth[rth.index.year == year]
    valid = block.dropna(subset=["spread_spike_z"])
    threshold = valid["spread_spike_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["spread_spike_z"] >= threshold) & (valid["bar_dir"] != 0)].dropna(subset=["clustering_ratio"])
    med = events["clustering_ratio"].median()
    high_g = events[events["clustering_ratio"] >= med]

    log_close = np.log(block["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    sub_fwd = fwd.reindex(high_g.index).dropna()
    e = high_g.loc[sub_fwd.index]
    signed = sub_fwd * e["bar_dir"]
    if len(signed) < 30:
        print(f"  {year}: too few events (n={len(signed)}), skipping")
        return
    res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "REVERSION" if res.point_estimate < 0 else "CONTINUATION"
    print(f"  {year}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    roll_sig = build_roll_signal(rth)
    clustering_sig = build_clustering_signal(rth)
    rth["spread_spike_z"] = roll_sig["spread_spike_z"]
    rth["bar_dir"] = roll_sig["bar_dir"]
    rth["clustering_ratio"] = clustering_sig["clustering_ratio"].reindex(rth.index)

    print(f"\n{'=' * 90}\nYear-by-year replication, HIGH-clustering subset, {HORIZON_MIN}-minute horizon "
          f"(escalation per Part I Sec 10)\n{'=' * 90}")
    for y in YEARS:
        run_year(rth, y)


if __name__ == "__main__":
    main()
