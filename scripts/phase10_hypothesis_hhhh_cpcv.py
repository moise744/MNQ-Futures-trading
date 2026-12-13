"""Phase 10 -- Hypothesis HHHH (MBO large single-trade "block"
continuation): budget-free CPCV path-stability + PSR check on the
already-computed dev-block signal. NOT a new hypothesis test and NOT
logged against the MNQ variant budget -- reuses HHHH's own already-
frozen, already-closed construction exactly as specified, to check
whether its near-miss dev-block result (mean=+0.9463pt, p=0.1680,
n=456) is driven by a stable pattern or a handful of outlier trades --
directly relevant given Hypothesis IIII's own stop-widening follow-up
collapsed the same signal's edge to zero, matching the precedent
already established for XXX (phase10_hypothesis_xxx_cpcv.py) and YYY
(phase10_hypothesis_yyy_cpcv.py).
"""
from __future__ import annotations

from datetime import date
from itertools import combinations

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import probabilistic_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_hhhh_mbo_large_trade_continuation import build_block

N_GROUPS = 8
ALPHA = 0.05
MATERIALITY_FLOOR = 0.5


def main():
    print("Rebuilding HHHH's own already-frozen dev-block signal (unchanged construction, 2020 full year)...")
    dev = build_block(date(2020, 1, 1), date(2020, 12, 31), "DEV BLOCK (2020 full year)")
    threshold = dev["size"].quantile(0.99)
    subset = dev[dev["size"] >= threshold].sort_values("trade_ts").reset_index(drop=True)
    net = subset["trade_return"].to_numpy()
    n = len(net)
    print(f"n={n} qualifying large-trade candidates (threshold={threshold:.1f} contracts, "
          f"matches HHHH's own already-reported count)")

    print("\n" + "=" * 70)
    print("1. PSR -- is the dev-block Sharpe distinguishable from zero?")
    print("=" * 70)
    sr = sharpe_ratio(net.tolist())
    psr = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"  Per-trade Sharpe: {sr:+.4f}")
    print(f"  PSR (vs benchmark SR=0): {psr.psr:.4f}")

    print("\n" + "=" * 70)
    print(f"2. CPCV PATH-STABILITY -- {N_GROUPS} chronological groups, C({N_GROUPS},2) combinatorial 2-group paths")
    print("=" * 70)
    group_ids = np.array_split(np.arange(n), N_GROUPS)
    results = []
    for test_groups in combinations(range(N_GROUPS), 2):
        idx = np.concatenate([group_ids[g] for g in test_groups])
        path_net = net[idx]
        if len(path_net) < 5:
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

    print("\n" + "=" * 70)
    print("3. OUTLIER SENSITIVITY -- effect of dropping the single largest-magnitude trade")
    print("=" * 70)
    full_mean = net.mean()
    abs_idx = np.argsort(-np.abs(net))
    drop1 = np.delete(net, abs_idx[0])
    drop3 = np.delete(net, abs_idx[:3])
    print(f"  Full sample (n={n}): mean={full_mean:+.4f}pt")
    print(f"  Drop largest 1 trade (n={n-1}): mean={drop1.mean():+.4f}pt")
    print(f"  Drop largest 3 trades (n={n-3}): mean={drop3.mean():+.4f}pt")


if __name__ == "__main__":
    main()
