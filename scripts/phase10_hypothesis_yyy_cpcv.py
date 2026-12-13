"""Phase 10 -- Hypothesis YYY (1-minute single-bar rejection-wick
reversal, wrong-signed continuation finding): budget-free CPCV
path-stability + PSR + year-breakdown check on the already-computed
dev-block signal. NOT a new hypothesis test and NOT logged against the
MNQ variant budget -- reuses YYY's own already-frozen, already-closed
construction exactly as specified, purely to check whether its
decisive wrong-signed dev-block result (mean=-0.2430pt, p=0.0090,
n=29,836) is a stable pattern across the dev block's own sub-periods,
same convention as the XXX diagnostic (phase10_hypothesis_xxx_cpcv.py).
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import probabilistic_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_yyy_1min_rejection_wick_reversal import DEV_END, DEV_START, build_signals

N_GROUPS = 8
ALPHA = 0.05
MATERIALITY_FLOOR = 0.5


def main():
    print(f"Loading dev-block ({DEV_START} -> {DEV_END}) RTH-only 1-minute bars...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Rebuilding YYY's own already-frozen dev-block signal (unchanged construction)...")
    signals = build_signals(dev_rth)
    signals_sorted = signals.sort_values(["trading_date", "signal_bar"]).copy()
    net = signals_sorted["trade_return"].to_numpy()
    n = len(net)
    print(f"n={n} sequential trades (matches YYY's own already-reported dev-block count)")

    print("\n" + "=" * 78)
    print("1. PSR -- is the dev-block Sharpe distinguishable from zero?")
    print("=" * 78)
    sr = sharpe_ratio(net.tolist())
    psr = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"  Per-trade Sharpe: {sr:+.4f}")
    print(f"  PSR (vs benchmark SR=0): {psr.psr:.4f}")

    print("\n" + "=" * 78)
    print(f"2. CPCV PATH-STABILITY -- {N_GROUPS} chronological groups, C({N_GROUPS},2) combinatorial 2-group paths")
    print("=" * 78)
    group_ids = np.array_split(np.arange(n), N_GROUPS)
    results = []
    for test_groups in combinations(range(N_GROUPS), 2):
        idx = np.concatenate([group_ids[g] for g in test_groups])
        path_net = net[idx]
        if len(path_net) < 10:
            continue
        res = block_bootstrap_mean(path_net.tolist(), block_size=1, n_bootstrap=2000, seed=0)
        # YYY's own frozen prediction was POSITIVE; the actual dev-block result is NEGATIVE.
        # "significant" here means significant IN THE OBSERVED (negative) direction, for
        # stability-checking purposes only -- this does NOT reopen or re-sign YYY's own
        # frozen (NOT SUPPORTED) decision rule, which stays exactly as closed (RESEARCH_RULES.md 0.7).
        significant_negative = res.p_value < ALPHA and res.point_estimate < 0
        material_negative = res.point_estimate < -MATERIALITY_FLOOR
        results.append({"test_groups": test_groups, "n": len(path_net),
                         "mean": res.point_estimate, "p": res.p_value,
                         "significant_negative": significant_negative, "material_negative": material_negative})

    results_df = pd.DataFrame(results)
    print(f"  {len(results_df)} combinatorial paths (of C({N_GROUPS},2)={N_GROUPS*(N_GROUPS-1)//2} possible)")
    print(f"  Mean of path means: {results_df['mean'].mean():+.4f} pts "
          f"(full-sample single-estimate: {net.mean():+.4f} pts)")
    print(f"  Std of path means: {results_df['mean'].std():.4f} pts")
    print(f"  Min/Max path mean: {results_df['mean'].min():+.4f} / {results_df['mean'].max():+.4f} pts")
    print(f"  Fraction of paths with mean < 0 (matching the observed direction): {(results_df['mean'] < 0).mean():.1%}")
    print(f"  Fraction of paths individually significant in the observed (negative) direction: "
          f"{results_df['significant_negative'].mean():.1%}")
    print(f"  Fraction of paths meeting BOTH significant AND material in that direction: "
          f"{(results_df['significant_negative'] & results_df['material_negative']).mean():.1%}")

    print("\n" + "=" * 78)
    print("3. YEAR-BY-YEAR BREAKDOWN (dev block 2020-2023)")
    print("=" * 78)
    signals_sorted["year"] = pd.to_datetime(signals_sorted["trading_date"]).dt.year
    for yr, grp in signals_sorted.groupby("year"):
        yr_res = block_bootstrap_mean(grp["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(grp):>6}  mean={yr_res.point_estimate:+.4f}pt  p={yr_res.p_value:.4f}")


if __name__ == "__main__":
    main()
