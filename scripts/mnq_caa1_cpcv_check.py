"""CPCV (Combinatorial Purged Cross-Validation) path-stability check for
MNQ_CAA1 (continuation-after-absorption), per Part II Sec II.5's own
requirement that CPCV be applied as a complementary check alongside the
chronological walk-forward split (never a replacement for it -- the
dev/validation two-gate result, v22.7, is unaffected regardless of what
this check finds).

Follows this project's own established CPCV pattern
(`scripts/phase10_hypothesis_aaaaaaa_bbbbbbb_cpcv_robustness.py`): pool
the full sample (dev+validation, 2020-2025) into N_GROUPS chronological
blocks, then test every combinatorial PAIR of two blocks as an
independent "path" -- reporting the fraction of paths that are both
correctly signed and independently significant. This is a genuinely
different robustness question from the parameter-perturbation check
(v22.9, which varied construction parameters on the SAME chronological
split) and the year-by-year check (v22.8, which used calendar-year
boundaries specifically) -- CPCV instead asks whether the frozen
construction's own result is robust to ARBITRARY chronological
re-partitioning, unrelated to any particular boundary choice.

Diagnostic under the already-logged MNQ_CAA1 trial (Trial #1) -- this
check does not itself consume additional variant budget (CPCV/PBO are
diagnostics that accompany a trial, not separate trials, matching this
project's own established convention for every prior CPCV/PBO script).
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_caa1_formal_psr import ASSUMED_ROUNDTURN_COST_POINTS, HORIZON, point_returns
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

N_GROUPS = 8
ALPHA = 0.05
BLOCK_SIZE = 30


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    pooled = rth[(rth.index.date >= pd.Timestamp("2020-01-01").date()) & (rth.index.date <= pd.Timestamp("2025-12-31").date())]
    vol_thresh = pooled["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(pooled, vol_thresh)
    events = marked[marked["test_dir"] != 0].sort_index()
    pts_gross = point_returns(rth, events)
    pts_net = pts_gross - ASSUMED_ROUNDTURN_COST_POINTS
    n = len(pts_net)
    print(f"Pooled MNQ_CAA1 events (2020-2025, frozen construction): n={n:,}")

    group_ids = np.array_split(np.arange(n), N_GROUPS)

    full_res = block_bootstrap_mean(pts_net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"\nFull-sample (net-of-cost) estimate: mean={full_res.point_estimate:+.4f} pts, p={full_res.p_value:.4f}")

    print(f"\n{'='*80}\nCPCV: {N_GROUPS} chronological groups, C({N_GROUPS},2) combinatorial 2-group paths\n{'='*80}")
    results = []
    for test_groups in combinations(range(N_GROUPS), 2):
        idx = np.concatenate([group_ids[g] for g in test_groups])
        if len(idx) < 20:
            continue
        sub = pts_net[idx]
        gate = block_bootstrap_mean(sub.tolist(), block_size=BLOCK_SIZE, n_bootstrap=1000, seed=0)
        results.append({
            "groups": test_groups, "n": len(idx), "mean": gate.point_estimate, "p": gate.p_value,
            "correctly_signed": gate.point_estimate > 0,
            "significant_and_correct": (gate.point_estimate > 0) and (gate.p_value < ALPHA),
        })
    results_df = pd.DataFrame(results)
    n_paths = len(results_df)
    n_correct = results_df["correctly_signed"].sum()
    n_sig_correct = results_df["significant_and_correct"].sum()

    print(f"  {n_paths} combinatorial paths (of C({N_GROUPS},2)={N_GROUPS*(N_GROUPS-1)//2} possible)")
    print(f"  Mean of path means: {results_df['mean'].mean():+.4f} pts (std: {results_df['mean'].std():.4f})")
    print(f"  Correctly signed: {n_correct}/{n_paths} ({100*n_correct/n_paths:.1f}%)")
    print(f"  Both correctly signed AND independently significant: {n_sig_correct}/{n_paths} "
          f"({100*n_sig_correct/n_paths:.1f}%)")
    print(f"\n  Worst (most negative) path: {results_df.loc[results_df['mean'].idxmin()].to_dict()}")
    print(f"  Best path: {results_df.loc[results_df['mean'].idxmax()].to_dict()}")


if __name__ == "__main__":
    main()
