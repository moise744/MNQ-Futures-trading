"""Parameter-robustness check (Part I Sec 11 / Part II Sec II.7's own
threshold-artifact-risk discipline) on the MNQ expanding-wedge breakout
candidate (v22.179, MARGINAL; v22.181, 6/6-year sign-consistent): does
the finding depend on the exact fractal swing-confirmation window
(K=3), or hold under reasonable perturbation (K=2, K=5)? Mirrors the
already-established precedent for the swing-structure-break candidate
(v19.7) and MNQ_CAA1 (v22.9).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_converging_triangle_breakout_evidence_gathering import detect_swings
from mnq_phaseB_swing_structure_break_evidence_gathering import to_rth

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
K_VALUES = [2, 3, 5]


def build_signal(df: pd.DataFrame, swing_k: int) -> pd.DataFrame:
    df = df.copy()
    df["log_close"] = np.log(df["close"])
    highs = df["high"].to_numpy()
    lows = df["low"].to_numpy()
    closes = df["close"].to_numpy()
    n = len(df)
    is_swing_high, is_swing_low = detect_swings(df, swing_k=swing_k)

    last2_high = [np.nan, np.nan]
    last2_low = [np.nan, np.nan]
    breakout_dir = np.zeros(n, dtype=int)
    wedge_active = False
    active_hi, active_lo = np.nan, np.nan

    for i in range(n):
        confirm_idx = i - swing_k
        if confirm_idx >= 0:
            if is_swing_high[confirm_idx]:
                last2_high = [last2_high[1], highs[confirm_idx]]
            if is_swing_low[confirm_idx]:
                last2_low = [last2_low[1], lows[confirm_idx]]

        h0, h1 = last2_high
        l0, l1 = last2_low
        expanding = (not np.isnan(h0) and not np.isnan(h1) and h1 > h0) and \
                    (not np.isnan(l0) and not np.isnan(l1) and l1 < l0)

        if expanding and not wedge_active:
            wedge_active = True
            active_hi, active_lo = h1, l1

        if wedge_active:
            if closes[i] > active_hi:
                breakout_dir[i] = 1
                wedge_active = False
            elif closes[i] < active_lo:
                breakout_dir[i] = -1
                wedge_active = False
            elif not expanding:
                wedge_active = False

    df["breakout_dir"] = breakout_dir
    for h in FORWARD_HORIZONS_MIN:
        fwd = df["log_close"].shift(-h) - df["log_close"]
        df[f"fwd_ret_signed_{h}m"] = fwd * df["breakout_dir"]
    return df


def run_block(df: pd.DataFrame, start: str, end: str, k: int, label: str):
    block = df[(df.index.date >= pd.Timestamp(start).date()) & (df.index.date <= pd.Timestamp(end).date())]
    events = block[block["breakout_dir"] != 0]
    for h in FORWARD_HORIZONS_MIN:
        col = f"fwd_ret_signed_{h}m"
        signed = events[col].dropna().tolist()
        if len(signed) < 30:
            print(f"  K={k} {label} h={h}m: too few events")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else ""
        lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
        print(f"  K={k} {label:<10} h={h:>2}m: n={len(signed):>6,}  mean={res.point_estimate:+.6f}  "
              f"p={res.p_value:.4f}  {lean} {sig}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    for k in K_VALUES:
        print(f"\n{'=' * 78}\nSWING_K = {k}\n{'=' * 78}")
        signal = build_signal(rth, swing_k=k)
        run_block(signal, DEV_START, DEV_END, k, "DEV")
        run_block(signal, VAL_START, VAL_END, k, "VALIDATION")

    print(f"\n{'=' * 78}\nRobustness conclusion (Part I Sec 11) -- checking for sign stability across the tested K range")
    print("=" * 78)


if __name__ == "__main__":
    main()
