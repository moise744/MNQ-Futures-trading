"""Deliberate year-by-year replication check on the MNQ Doji-cluster
breakout screen (v22.273), triggered per Part I Sec 10's own standing
discipline: development shows no significant cell, while validation
shows a real, significant CONTINUATION effect at 10m/15m -- the
suspicious dev-insignificant/validation-significant asymmetry that
requires immediate escalation before any conclusion is drawn. 15-minute
horizon (the strongest validation cell), one cell per year, 2020-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_doji_cluster_breakout_evidence_gathering import find_breakout_events, BLOCK_SIZE
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

HORIZON_MIN = 15


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print(f"\n{'=' * 78}\nYear-by-year replication, {HORIZON_MIN}-minute horizon\n{'=' * 78}")
    for year in range(2020, 2026):
        block = rth[rth.index.year == year].copy()
        marked = find_breakout_events(block)
        events = marked[marked["break_dir"] != 0].copy()
        log_close = np.log(marked["close"])
        fwd = log_close.shift(-HORIZON_MIN) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["break_dir"]
        if len(signed) < 30:
            print(f"  {year}: too few events ({len(signed)}), skipping")
            continue
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"  {year}: n={len(signed):5d} mean={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
