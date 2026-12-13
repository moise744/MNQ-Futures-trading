"""Phase 10 -- Hypothesis XXX/WWW (1-minute Bollinger touch reversion,
ATR-derived stop): budget-free CPCV path-stability + PSR robustness
check on the already-computed dev-block signal. NOT a new hypothesis
test and NOT logged against the MNQ variant budget -- this reuses XXX's
own already-frozen, already-closed construction exactly as specified,
purely to check whether its near-miss dev-block result (mean=+0.4928pt,
p=0.0030, n=14,149) is a stable pattern across the dev block's own
sub-periods or concentrated in a narrow slice (same convention as
H_S's and Monday-RTH's own budget-free CPCV/PBO diagnostics, e.g.
phase10_hypothesis_s_cpcv_corrected.py, phase10_monday_rth_effect_full_validation.py).
"""
from __future__ import annotations

from itertools import combinations

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import probabilistic_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_xxx_bollinger_atr_stop import DEV_END, DEV_START, MATERIALITY_FLOOR, build_signals

N_GROUPS = 8
ALPHA = 0.05


def main():
    print(f"Loading dev-block ({DEV_START} -> {DEV_END}) RTH-only 1-minute bars...")
    dev_rth = build_rth_bars(DEV_START, DEV_END)
    print("Rebuilding XXX's own already-frozen dev-block signal (unchanged construction)...")
    signals = build_signals(dev_rth)
    net = signals.sort_values(["trading_date", "signal_bar"])["trade_return"].to_numpy()
    n = len(net)
    print(f"n={n} sequential trades (matches XXX's own already-reported dev-block count)")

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
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        results.append({"test_groups": test_groups, "n": len(path_net),
                         "mean": res.point_estimate, "p": res.p_value,
                         "significant": significant, "material": material})

    results_df = pd.DataFrame(results)
    print(f"  {len(results_df)} combinatorial paths (of C({N_GROUPS},2)={N_GROUPS*(N_GROUPS-1)//2} possible)")
    print(f"  Mean of path means: {results_df['mean'].mean():+.4f} pts "
          f"(full-sample single-estimate: {net.mean():+.4f} pts)")
    print(f"  Std of path means: {results_df['mean'].std():.4f} pts")
    print(f"  Min/Max path mean: {results_df['mean'].min():+.4f} / {results_df['mean'].max():+.4f} pts")
    print(f"  Fraction of paths with mean > 0: {(results_df['mean'] > 0).mean():.1%}")
    print(f"  Fraction of paths individually significant (p<{ALPHA}): {results_df['significant'].mean():.1%}")
    print(f"  Fraction of paths meeting BOTH significant+material (>{MATERIALITY_FLOOR}pt): "
          f"{(results_df['significant'] & results_df['material']).mean():.1%}")

    print("\n" + "=" * 78)
    print("3. YEAR-BY-YEAR BREAKDOWN (dev block 2020-2023)")
    print("=" * 78)
    signals_sorted = signals.sort_values(["trading_date", "signal_bar"]).copy()
    signals_sorted["year"] = pd.to_datetime(signals_sorted["trading_date"]).dt.year
    for yr, grp in signals_sorted.groupby("year"):
        yr_res = block_bootstrap_mean(grp["trade_return"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(grp):>6}  mean={yr_res.point_estimate:+.4f}pt  p={yr_res.p_value:.4f}")


if __name__ == "__main__":
    main()
