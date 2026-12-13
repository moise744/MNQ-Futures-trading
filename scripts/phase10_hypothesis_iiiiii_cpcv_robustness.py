"""Phase 10 -- Hypothesis IIIIII (H_CCCCCC's own signal, top-tercile
overshoot, executed with H_FFFFFF's own stop/hold design -- the largest-
magnitude result this project's MNQ track has produced): budget-free CPCV
path-stability + leave-one-month-out check on the already-computed
dev+validation trade series. Especially important given the disclosed
thin validation sample (n=75). NOT a new hypothesis test, NOT logged
against the MNQ variant budget -- reuses IIIIII's own already-frozen
construction exactly as specified, matching the same convention already
used for H_AAAAAA/H_FFFFFF/H_HHHHHH.
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_aaaaaa_zzzzz_magnitude_filtered_execution import build_daily_atr
from scripts.phase5_hypothesis_iiiiii_top_tercile_overshoot_execution import (
    DEV_END, DEV_START, VALID_END, VALID_START, build_trades, top_tercile_touches,
)

N_GROUPS_POOLED = 8
N_GROUPS_VALID = 4  # smaller -- n=75 in the validation subset alone is thin
ALPHA = 0.05


def rebuild_trades():
    print("Rebuilding H_IIIIII's own already-frozen dev-block trades...")
    dev_rth, dev_top, frozen_threshold = top_tercile_touches(DEV_START, DEV_END, None)
    dev_atr = build_daily_atr(dev_rth)
    dev_trades = build_trades(dev_rth, dev_top, dev_atr)
    print(f"  n={len(dev_trades)} (matches H_IIIIII's own already-reported dev-block count)")

    print("Rebuilding H_IIIIII's own already-frozen VALIDATION-block trades...")
    valid_rth, valid_top, _ = top_tercile_touches(VALID_START, VALID_END, frozen_threshold)
    valid_atr = build_daily_atr(valid_rth)
    valid_trades = build_trades(valid_rth, valid_top, valid_atr)
    print(f"  n={len(valid_trades)} (matches H_IIIIII's own already-reported validation-block count)")

    return (dev_trades.sort_values("date").reset_index(drop=True),
            valid_trades.sort_values("date").reset_index(drop=True))


def cpcv_check(returns: np.ndarray, n_groups: int, label: str):
    n = len(returns)
    print(f"\n{'='*80}\n{label} -- {n_groups} chronological groups, "
          f"C({n_groups},2) combinatorial 2-group paths\n{'='*80}")
    group_ids = np.array_split(np.arange(n), n_groups)
    full = block_bootstrap_mean(returns.tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Full-sample estimate: mean={full.point_estimate:+.4f}pt  p={full.p_value:.4f}")
    results = []
    for test_groups in combinations(range(n_groups), 2):
        idx = np.concatenate([group_ids[g] for g in test_groups])
        if len(idx) < 8:
            continue
        sub_returns = returns[idx]
        gate = block_bootstrap_mean(sub_returns.tolist(), block_size=1, n_bootstrap=1000, seed=0)
        results.append({"test_groups": test_groups, "n": len(idx), "mean": gate.point_estimate,
                         "p": gate.p_value, "correctly_signed": gate.point_estimate > 0,
                         "significant_and_correct": (gate.point_estimate > 0) and (gate.p_value < ALPHA)})
    results_df = pd.DataFrame(results)
    print(f"  {len(results_df)} combinatorial paths (of C({n_groups},2)={n_groups*(n_groups-1)//2} possible)")
    print(f"  Mean of path means: {results_df['mean'].mean():+.2f}pt  (std: {results_df['mean'].std():.2f})")
    print(f"  Min/Max path mean: {results_df['mean'].min():+.2f}pt / {results_df['mean'].max():+.2f}pt")
    print(f"  Fraction of paths correctly signed (mean>0): {results_df['correctly_signed'].mean():.1%}")
    print(f"  Fraction of paths BOTH significant AND correctly signed: "
          f"{results_df['significant_and_correct'].mean():.1%}")
    return results_df


def leave_one_month_out(trades: pd.DataFrame, label: str):
    print(f"\n{'='*80}\nLeave-one-month-out -- {label}\n{'='*80}")
    df = trades.copy()
    df["month"] = pd.to_datetime(df["date"]).dt.to_period("M")
    months = sorted(df["month"].unique())
    print(f"  {len(months)} distinct calendar months present")
    n_sign_flip = 0
    n_sig = 0
    for m in months:
        sub = df[df["month"] != m]
        if len(sub) < 10:
            continue
        gate = block_bootstrap_mean(sub["trade_return"].tolist(), block_size=1, n_bootstrap=1000, seed=0)
        flag = "" if gate.point_estimate > 0 else "  <-- SIGN FLIP"
        if gate.point_estimate <= 0:
            n_sign_flip += 1
        if gate.point_estimate > 0 and gate.p_value < ALPHA:
            n_sig += 1
        print(f"  excluding {m}: n={len(sub)}  mean={gate.point_estimate:+.2f}pt  p={gate.p_value:.4f}{flag}")
    print(f"\n  {len(months) - n_sign_flip}/{len(months)} exclusions stay correctly signed; "
          f"{n_sig}/{len(months)} stay independently significant")


def main():
    dev_trades, valid_trades = rebuild_trades()

    print(f"\n{'#'*80}\nPART A -- POOLED dev+validation (n={len(dev_trades)+len(valid_trades)})\n{'#'*80}")
    pooled = pd.concat([dev_trades, valid_trades], ignore_index=True).sort_values("date").reset_index(drop=True)
    cpcv_check(pooled["trade_return"].to_numpy(), N_GROUPS_POOLED, "POOLED dev+validation CPCV")
    leave_one_month_out(pooled, "POOLED dev+validation")

    print(f"\n{'#'*80}\nPART B -- VALIDATION-ONLY (n={len(valid_trades)}) -- the disclosed thin subset\n{'#'*80}")
    cpcv_check(valid_trades["trade_return"].to_numpy(), N_GROUPS_VALID, "VALIDATION-ONLY CPCV")
    leave_one_month_out(valid_trades, "VALIDATION-ONLY")


if __name__ == "__main__":
    main()
