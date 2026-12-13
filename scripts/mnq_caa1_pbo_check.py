"""PBO (Probability of Backtest Overfitting) diagnostic for MNQ_CAA1
(continuation-after-absorption), per Part II Sec II.5's own requirement
that PBO be applied as a complementary anti-overfitting check.

IMPORTANT, disclosed honestly: PBO's own classical purpose (Bailey et al.)
is to measure the overfitting risk created by SELECTING the best-looking
of several candidate variants based on in-sample performance. MNQ_CAA1's
own parameters (10% tolerance, top-tercile volume) were chosen a priori,
as reasonable defaults, BEFORE the v22.9 parameter-robustness grid was
ever run -- they were not selected by comparing the 12 grid cells'
performance and picking the best one. A literal PBO (which presumes a
selection process) therefore does not strictly apply to how MNQ_CAA1's
own parameters were actually chosen.

What this script computes instead, and reports as exactly what it is: an
"as-if" PBO using the v22.9 parameter grid (12 variants: 4 tolerance
fractions x 3 volume terciles) as the candidate set -- asking "if
parameters HAD been chosen by picking whichever grid cell looked best
in-sample, how often would that selection have been fooled by noise
out-of-sample?" This is a genuinely useful, conservative robustness
diagnostic (a high PBO would indicate the whole parameter family is
fragile to overfitting-by-selection, which would be a real concern even
though no such selection occurred for the parameters actually used) --
but it is NOT a literal measurement of the overfitting risk in
MNQ_CAA1's own actual parameter-choice process, and is not presented as
one.

Method, following this project's own established PBO pattern
(`scripts/xauusd_phase10_h43_pbo.py`): chronological block assignment
(8 equal-length date-range chunks spanning 2020-2025, applied
consistently across all 12 variants); C(8,4)=70 combinatorial IS/OOS
splits; for each split, find the IS-best variant, note its OOS rank
among the 12; convert rank to a logit; PBO = fraction of splits with
logit <= 0 (the IS-best variant performs at/below the OOS median).
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from mnq_caa1_formal_psr import ASSUMED_ROUNDTURN_COST_POINTS, HORIZON, point_returns
from mnq_continuation_after_absorption_robustness_check import (
    TOLERANCE_GRID,
    VOLUME_TERCILE_GRID,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

N_GROUPS = 8
SAMPLE_START = pd.Timestamp("2020-01-01")
SAMPLE_END = pd.Timestamp("2025-12-31")


def sharpe(returns: np.ndarray) -> float:
    if len(returns) < 3 or np.std(returns, ddof=1) == 0:
        return 0.0
    return float(np.mean(returns) / np.std(returns, ddof=1))


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)
    pooled = rth[(rth.index.date >= SAMPLE_START.date()) & (rth.index.date <= SAMPLE_END.date())]

    # Fixed chronological group boundaries, shared across all variants.
    edges = pd.date_range(SAMPLE_START, SAMPLE_END + pd.Timedelta(days=1), periods=N_GROUPS + 1)

    def group_of(ts) -> int:
        ts_naive = pd.Timestamp(ts).tz_localize(None)
        for g in range(N_GROUPS):
            if edges[g] <= ts_naive < edges[g + 1]:
                return g
        return N_GROUPS - 1

    variant_names = []
    variant_group_returns = {}  # name -> {group_id: np.array of net point returns}
    for tol_frac in TOLERANCE_GRID:
        for vol_tercile in VOLUME_TERCILE_GRID:
            name = f"tol{tol_frac:.2f}_vt{vol_tercile:.3f}"
            variant_names.append(name)
            vol_thresh = pooled["vol_ratio"].dropna().quantile(vol_tercile)
            marked = find_absorption_tests(pooled, vol_thresh, tol_frac)
            events = marked[marked["test_dir"] != 0]
            pts_net = point_returns(rth, events) - ASSUMED_ROUNDTURN_COST_POINTS
            groups = np.array([group_of(ts) for ts in events.index[:len(pts_net)]])
            variant_group_returns[name] = {g: pts_net[groups == g] for g in range(N_GROUPS)}
            print(f"  {name}: n_events={len(pts_net):,}")

    print(f"\n{'='*80}\nPBO (as-if, disclosed adaptation): C({N_GROUPS},4)={len(list(combinations(range(N_GROUPS), 4)))} "
          f"combinatorial IS/OOS splits, {len(variant_names)} variants\n{'='*80}")

    splits = list(combinations(range(N_GROUPS), 4))
    logits = []
    is_best_counts = {name: 0 for name in variant_names}
    for is_blocks in splits:
        oos_blocks = tuple(g for g in range(N_GROUPS) if g not in is_blocks)
        is_sharpes, oos_sharpes = {}, {}
        for name in variant_names:
            gr = variant_group_returns[name]
            is_returns = np.concatenate([gr[g] for g in is_blocks]) if any(len(gr[g]) for g in is_blocks) else np.array([])
            oos_returns = np.concatenate([gr[g] for g in oos_blocks]) if any(len(gr[g]) for g in oos_blocks) else np.array([])
            is_sharpes[name] = sharpe(is_returns)
            oos_sharpes[name] = sharpe(oos_returns)

        oos_ranked = sorted(variant_names, key=lambda nm: oos_sharpes[nm])
        oos_rank = {nm: i + 1 for i, nm in enumerate(oos_ranked)}

        is_best = max(variant_names, key=lambda nm: is_sharpes[nm])
        is_best_counts[is_best] += 1
        rank_pct = oos_rank[is_best] / (len(variant_names) + 1)
        rank_pct = min(max(rank_pct, 1e-6), 1 - 1e-6)
        logit = np.log(rank_pct / (1 - rank_pct))
        logits.append(logit)

    logits = np.array(logits)
    pbo = float(np.mean(logits <= 0))

    print(f"  IS-best variant frequency: {is_best_counts}")
    print(f"  Mean logit: {logits.mean():+.4f}   Median logit: {np.median(logits):+.4f}")
    print(f"  PBO (fraction of splits with logit <= 0): {pbo:.4f}  ({int(np.sum(logits <= 0))}/{len(logits)})")
    print(f"\n  Reminder: this is an AS-IF diagnostic on the parameter-grid family, not a measurement of")
    print(f"  MNQ_CAA1's own actual (a priori, non-selected) parameter choice -- see module docstring.")


if __name__ == "__main__":
    main()
