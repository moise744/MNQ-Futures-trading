"""Phase 10 -- budget-free CPCV path-stability diagnostic on Hypothesis
KKKKK's own dev-block near-miss (mean=+1.8716pt, p=0.2133, n=514).
Matches this project's own established precedent for characterizing a
near-miss (e.g. Hypothesis XXX, YYY, RRRR) -- not a new hypothesis, not
logged against the MNQ variant budget.
"""
from __future__ import annotations

import sys
from datetime import date
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_ggggg_vix_orb import build_qualifying_dates
from scripts.phase5_hypothesis_kkkkk_vix_vwap_reversion import build_signals, DEV_END, DEV_START

N_GROUPS = 8
ALPHA = 0.05
MATERIALITY_FLOOR = 0.5


def main():
    print(f"Loading RTH-only 1-minute bars {DEV_START} -> {DEV_END} (dev block only, matching KKKKK's own "
          "Gate 1 scope)...")
    rth = build_rth_bars(DEV_START, DEV_END)
    qualifying_dates = build_qualifying_dates(rth)
    signals = build_signals(rth, qualifying_dates)
    net = signals["trade_return"].to_numpy(dtype=float)
    n = len(net)
    print(f"n={n} dev-block trades, full-sample mean={net.mean():+.4f}pt")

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
        results.append({"test_groups": test_groups, "n": len(path_net), "mean": res.point_estimate,
                        "p": res.p_value, "significant": significant, "material": material})

    results_df = pd.DataFrame(results)
    print(f"\n{len(results_df)} combinatorial paths (of C({N_GROUPS},2)={N_GROUPS*(N_GROUPS-1)//2} possible)")
    print(f"Mean of path means: {results_df['mean'].mean():+.2f}pt (full-sample: {net.mean():+.2f}pt)")
    print(f"Std of path means: {results_df['mean'].std():.2f}pt")
    print(f"Min/Max path mean: {results_df['mean'].min():+.2f} / {results_df['mean'].max():+.2f}pt")
    print(f"Fraction of paths with mean > 0: {(results_df['mean'] > 0).mean():.1%}")
    print(f"Fraction of paths individually significant (p<{ALPHA}): {results_df['significant'].mean():.1%}")
    print(f"Fraction of paths meeting BOTH significant+material: "
          f"{(results_df['significant'] & results_df['material']).mean():.1%}")

    print("\n--- Year-by-year breakdown ---")
    signals["year"] = pd.to_datetime(signals["trading_date"]).dt.year
    for yr, grp in signals.groupby("year"):
        yr_net = grp["trade_return"].to_numpy()
        if len(yr_net) < 10:
            print(f"  {yr}: n={len(yr_net)} (too few to test)")
            continue
        res_y = block_bootstrap_mean(yr_net.tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(yr_net)}, mean={res_y.point_estimate:+.2f}pt, p={res_y.p_value:.4f}")


if __name__ == "__main__":
    main()
