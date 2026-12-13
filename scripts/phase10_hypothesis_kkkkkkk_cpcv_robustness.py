"""Phase 10 -- Hypothesis KKKKKKK (H_WWW's own Bollinger reversion signal,
restricted to fast-approach touches, top tercile): budget-free CPCV
path-stability + leave-one-month-out robustness check on the already-
computed pooled dev+validation series. NOT a new hypothesis test and NOT
logged against the MNQ variant budget -- reuses KKKKKKK's own already-
frozen construction exactly as specified (RESEARCH_RULES.md 0.7/0.20 -- a
robustness characterization, not a re-test), matching the same
established convention already used for XXX's own comparable near-miss
(`phase10_hypothesis_xxx_cpcv.py`) and for RRRRRR/GGGGGGG/TTTTTT/
AAAAAAA/BBBBBBB elsewhere this session.

Directly motivated by KKKKKKK's own disclosed validation-block shortfall
(Gate 3: mean=+0.3729pt, p=0.3068, n=1,345 -- correctly signed, retaining
~60% of the dev-block magnitude, not a collapse or reversal) -- this
diagnostic asks whether the underlying relationship is genuinely stable
across the FULL combined 2020-2024 history, or concentrated in a
fragile subset the way, e.g., the DFII10 family's own already-documented
CPCV check on USD/JPY's Hypothesis A found (only 10.7% of combinatorial
paths both significant and correctly signed there).
"""
from __future__ import annotations

import sys
from datetime import date
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import probabilistic_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_kkkkkkk_www_fast_approach_bollinger import SPEED_THRESHOLD
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.www_speed_of_approach_evidence_gathering import build_signals_with_speed

N_GROUPS = 8
ALPHA = 0.05
MATERIALITY_FLOOR = 0.5


def main():
    print("Loading pooled dev+validation (2020-2024) RTH-only 1-minute bars...")
    rth = build_rth_bars(date(2020, 1, 1), date(2024, 12, 31))
    print("Rebuilding KKKKKKK's own already-frozen fast-approach signal (unchanged construction)...")
    signals = build_signals_with_speed(rth)
    fast = signals[signals["speed"] >= SPEED_THRESHOLD].sort_values(["trading_date", "signal_bar"])
    net = fast["trade_return"].to_numpy()
    n = len(net)
    print(f"n={n} sequential fast-approach trades (2020-2024 combined)")

    print("\n" + "=" * 78)
    print("1. PSR -- is the pooled Sharpe distinguishable from zero?")
    print("=" * 78)
    sr = sharpe_ratio(net.tolist())
    psr = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"  Per-trade Sharpe: {sr:+.4f}")
    print(f"  PSR (vs benchmark SR=0): {psr.psr:.4f}")
    full_res = block_bootstrap_mean(net.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  Full-sample mean={full_res.point_estimate:+.4f}pt p={full_res.p_value:.4f}")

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
    print(f"  Fraction of paths with mean > 0: {(results_df['mean'] > 0).mean():.1%}")
    print(f"  Fraction of paths individually significant (p<{ALPHA}): {results_df['significant'].mean():.1%}")
    print(f"  Fraction of paths meeting BOTH significant+material (>{MATERIALITY_FLOOR}pt): "
          f"{(results_df['significant'] & results_df['material']).mean():.1%}")

    print("\n" + "=" * 78)
    print("3. LEAVE-ONE-CALENDAR-MONTH-OUT (pooled 2020-2024)")
    print("=" * 78)
    fast = fast.copy()
    fast["ym"] = pd.to_datetime(fast["trading_date"]).dt.to_period("M")
    months = sorted(fast["ym"].unique())
    print(f"  {len(months)} distinct months present")
    loo_means, loo_sig = [], 0
    for m in months:
        remaining = fast[fast["ym"] != m]["trade_return"].to_numpy()
        if len(remaining) < 20:
            continue
        r = block_bootstrap_mean(remaining.tolist(), block_size=1, n_bootstrap=1000, seed=0)
        loo_means.append(r.point_estimate)
        if r.p_value < ALPHA and r.point_estimate > 0:
            loo_sig += 1
    loo_means = np.array(loo_means)
    print(f"  All {len(loo_means)} leave-one-month-out estimates: "
          f"{(loo_means > 0).mean():.1%} stay positive; "
          f"{loo_sig}/{len(loo_means)} ({loo_sig/len(loo_means):.1%}) stay significant")
    print(f"  Range: [{loo_means.min():+.4f}, {loo_means.max():+.4f}] pts (full-sample: {net.mean():+.4f}pt)")


if __name__ == "__main__":
    main()
