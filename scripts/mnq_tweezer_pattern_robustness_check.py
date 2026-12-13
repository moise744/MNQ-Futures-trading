"""Parameter-robustness / threshold-artifact-risk check (Part I Sec 11 /
Part II Sec II.7) on the Tweezer Top/Bottom REVERSAL finding at the
10-minute horizon -- does the result depend on the exact tolerance
fraction (0.10x trailing average range) chosen in the primary screen?
Pooled 2020-2025, matching this program's established robustness-grid
convention (e.g. MNQ_CAA1's own 12-cell grid, v22.9).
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
from mnq_tweezer_pattern_evidence_gathering import AVG_RANGE_WINDOW_BARS, BLOCK_SIZE

HORIZON_MIN = 10
TOLERANCE_GRID = [0.05, 0.10, 0.15, 0.20]


def build_signal_with_tol(rth: pd.DataFrame, tol_frac: float) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    high = rth["high"].to_numpy()
    low = rth["low"].to_numpy()
    close = rth["close"].to_numpy()
    dates = rth["trade_date"].to_numpy()
    n = len(rth)
    rng = high - low
    avg_range = pd.Series(rng).rolling(AVG_RANGE_WINDOW_BARS, min_periods=AVG_RANGE_WINDOW_BARS).mean().shift(1).to_numpy()

    fires = np.zeros(n, dtype=bool)
    event_dir = np.zeros(n, dtype=int)

    for i in range(1, n):
        if dates[i] != dates[i - 1]:
            continue
        if np.isnan(avg_range[i]) or avg_range[i] <= 0:
            continue
        tol = tol_frac * avg_range[i]
        top_match = abs(high[i] - high[i - 1]) <= tol
        bot_match = abs(low[i] - low[i - 1]) <= tol
        if top_match and not bot_match:
            fires[i] = True
            event_dir[i] = -1
        elif bot_match and not top_match:
            fires[i] = True
            event_dir[i] = 1

    rth["tweezer_fire"] = fires
    rth["event_dir"] = event_dir
    log_close = np.log(rth["close"])
    rth[f"fwd_ret_{HORIZON_MIN}m"] = log_close.shift(-HORIZON_MIN) - log_close
    return rth


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    col = f"fwd_ret_{HORIZON_MIN}m"
    print(f"\nParameter-robustness grid (tolerance fraction), Tweezer REVERSAL, {HORIZON_MIN}-minute horizon, pooled 2020-2025")
    print("=" * 90)
    for tol_frac in TOLERANCE_GRID:
        sig = build_signal_with_tol(rth, tol_frac)
        events = sig[sig["tweezer_fire"] & (sig["event_dir"] != 0)].dropna(subset=[col])
        signed = (events[col] * events["event_dir"] * 1).to_numpy()
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig_flag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        orig = " (original)" if tol_frac == 0.10 else ""
        print(f"  tol={tol_frac:.2f}{orig}: n={len(events):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig_flag}]")


if __name__ == "__main__":
    main()
