"""MNQ Phase 10 -- robustness check on the GEX-regime-conditioned trade
split from reports/PHASE9_MNQ_TTTTTT_RRRRRR_COMBINED_STRATEGY_ASSEMBLY.md.
Not a new hypothesis, no variant-budget cost (RESEARCH_RULES.md 0.14 -- a
robustness diagnostic on an already-disclosed exploratory Stage 2 result).

Checks whether the negative/amplifying-GEX regime's own outperformance
over the positive/dampening regime (n=36 vs n=32 trades) is a broadly
distributed pattern or driven by a handful of outlier trades -- directly
addressing the limitation explicitly named in the Phase 9 report ("the
split's own sample was not CPCV-checked in this pass").
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np

from scripts.phase9_mnq_tttttt_rrrrrr_combined_strategy import (
    COST_TIERS_PTS, build_full_panel, build_gex_median_frozen, run_sequential_backtest,
)


def leave_one_out_means(trades_regime, cost_pts: float):
    net = (trades_regime["gross_pts"] - cost_pts).to_numpy()
    n = len(net)
    total = net.sum()
    return [(total - net[i]) / (n - 1) for i in range(n)]


def chronological_quartile_means(trades_regime, cost_pts: float):
    net = (trades_regime["gross_pts"] - cost_pts).to_numpy()
    n = len(net)
    q = max(1, n // 4)
    means = []
    for i in range(0, n, q):
        chunk = net[i:i + q]
        if len(chunk):
            means.append(chunk.mean())
    return means


def main():
    panel = build_full_panel()
    gex_split = build_gex_median_frozen()
    trades = run_sequential_backtest(panel, gex_split)
    cost_pts = COST_TIERS_PTS["MEDIUM"]

    neg = trades[trades["regime"] == "negative_amplifying"].reset_index(drop=True)
    pos = trades[trades["regime"] == "positive_dampening"].reset_index(drop=True)

    print(f"n(negative/amplifying)={len(neg)}  n(positive/dampening)={len(pos)}")

    print("\n--- Leave-one-trade-out mean net points/trade ---")
    for label, sub in [("negative/amplifying", neg), ("positive/dampening", pos)]:
        loo = leave_one_out_means(sub, cost_pts)
        print(f"  {label}: full-sample mean={((sub['gross_pts']-cost_pts).mean()):+.2f}  "
              f"LOO range=[{min(loo):+.2f}, {max(loo):+.2f}]  "
              f"all-positive={all(v > 0 for v in loo)}")

    print("\n--- Chronological quartile means (net pts/trade) ---")
    for label, sub in [("negative/amplifying", neg), ("positive/dampening", pos)]:
        qmeans = chronological_quartile_means(sub, cost_pts)
        qstr = ", ".join(f"{v:+.1f}" for v in qmeans)
        print(f"  {label}: quartile means = [{qstr}]  all-positive={all(v > 0 for v in qmeans)}")

    print("\n--- Win rate by chronological half (checks the split isn't a single-era artifact) ---")
    for label, sub in [("negative/amplifying", neg), ("positive/dampening", pos)]:
        half = len(sub) // 2
        first_half = sub.iloc[:half]
        second_half = sub.iloc[half:]
        wr1 = ((first_half["gross_pts"] - cost_pts) > 0).mean() if len(first_half) else float("nan")
        wr2 = ((second_half["gross_pts"] - cost_pts) > 0).mean() if len(second_half) else float("nan")
        print(f"  {label}: first-half win rate={wr1:.2f} (n={len(first_half)})  "
              f"second-half win rate={wr2:.2f} (n={len(second_half)})")


if __name__ == "__main__":
    main()
