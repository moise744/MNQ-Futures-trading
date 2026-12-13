"""Robustness check on the hourly-mark reversal candidate (v22.57): is
the effect broad-based across all six RTH hour marks (10:00-15:00 ET),
or concentrated in one or two specific hours (which would suggest a
different, hour-specific explanation -- e.g. a scheduled economic
release cluster, or a lunchtime-liquidity artifact -- rather than a
genuine "any round clock hour" phenomenon)? Per Part I Sec 11/Part II
Sec II.7's own threshold-artifact-risk discipline, applied here to the
construction's own implicit "parameter" (which hour marks are pooled
together).

Budget-free Discovery-phase robustness work (RESEARCH_RULES.md Part II Sec
II.12) -- no additional variant budget consumed. Pooled 2020-2025 (this
is a stability check across hours, not a fresh dev/validation claim).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_hourly_mark_reversal_evidence_gathering import HOUR_MARKS
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

HORIZON_MIN = 15  # the horizon with the strongest pooled development effect
BLOCK_SIZE = 30


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["direction"] = np.sign(rth["close"] - rth["open"])
    log_close = np.log(rth["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close

    print(f"\n{'Hour (ET)':>10} {'n_events':>10} {'mean_signed_ret':>18} {'p-value':>10} {'Sig?':>6} {'Lean':>10}")
    print("-" * 68)
    n_reversion, n_sig = 0, 0
    for hr in sorted(HOUR_MARKS):
        mask = (rth.index.minute == 0) & (rth.index.hour == hr) & (rth["direction"] != 0)
        events = rth[mask]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["direction"]
        if len(signed) < 30:
            print(f"{hr:>10} {'(too few)':>10}")
            continue
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "YES" if res.p_value < 0.05 else "no"
        lean = "REVERSAL" if res.point_estimate < 0 else "CONTINUATION"
        if res.point_estimate < 0:
            n_reversion += 1
        if res.p_value < 0.05:
            n_sig += 1
        print(f"{hr:>10} {len(signed):>10,} {res.point_estimate:>18.6f} {res.p_value:>10.4f} {sig:>6} {lean:>10}")

    print(f"\n{n_reversion}/{len(HOUR_MARKS)} hours reversion-signed; {n_sig}/{len(HOUR_MARKS)} individually significant.")
    print(f"\n{'=' * 78}\nRobustness-check conclusion (not a new hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Checks whether the pooled hour-mark effect is broad-based across all 6 RTH hour marks, or")
    print("concentrated in one or two specific hours (a different, hour-specific explanation).")


if __name__ == "__main__":
    main()
