"""PBO (Probability of Backtest Overfitting) diagnostic for the multi-day
extreme-move reversal candidate (HIGH-volume-conditioned, 3-day hold,
v22.128-135), mirroring the already-established pattern for MNQ_CAA1
(scripts/mnq_caa1_pbo_check.py) and XAUUSD_ARLB1 (scripts/xauusd_arlb1_pbo_check.py).

IMPORTANT, disclosed honestly, per the same standard used for MNQ_CAA1's
own PBO: this candidate's own volume-conditioning cutoff (top-tercile)
was chosen a priori, as a reasonable default, before the threshold-
robustness grid (v22.153) was ever run -- it was not selected by
comparing several cutoffs' own in-sample performance and picking the
best one. A literal PBO (which presumes such a selection process) does
not strictly apply. What this script computes instead, and reports as
exactly what it is: an "as-if" PBO using the v22.153 threshold-
robustness grid (5 variants: top 50/40/33[original]/25/20% volume
cutoffs) as the candidate set -- asking "if the cutoff HAD been chosen
by picking whichever grid cell looked best in-sample, how often would
that selection have been fooled by noise out-of-sample?"

Method: the pooled 298-event population is small relative to MNQ_CAA1's
own 1,408 (which used N_GROUPS=8); following the same disclosed sample-
size adaptation already used for this candidate's own CPCV check
(v22.135, which used N_GROUPS=5), this uses N_GROUPS=6 equal-length
chronological chunks (~50 events/chunk), C(6,3)=20 combinatorial 3-in/3-
out splits; for each split, find the IS-best cutoff variant, note its
OOS rank among the 5; convert rank to a logit; PBO = fraction of splits
with logit <= 0 (the IS-best variant performs at/below the OOS median).

Budget-free Discovery-phase diagnostic (RESEARCH_RULES.md Part II Sec II.12) --
NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 2/60 used).
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_highvol_threshold_robustness import (
    CUTOFF_TOP_FRACTIONS, evaluate_cutoff,
)
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import (
    EXTREME_DECILE, build_daily_closes, build_signal,
)
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import (
    build_daily_volume, build_volume_zscore,
)

N_GROUPS = 6
POOLED_START, POOLED_END = "2020-01-01", "2025-12-31"


def sharpe(returns: np.ndarray) -> float:
    if len(returns) < 3 or np.std(returns, ddof=1) == 0:
        return 0.0
    return float(np.mean(returns) / np.std(returns, ddof=1))


def evaluate_cutoff_with_dates(events: pd.DataFrame, daily_hilo: pd.DataFrame, top_fraction: float):
    """Like evaluate_cutoff, but also returns the entry timestamp for each trade."""
    threshold = events["vol_z"].quantile(1 - top_fraction)
    sub = events[events["vol_z"] >= threshold]
    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)
    pnl_list, dates = [], []
    for ts, row in sub.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + 3 >= n:
            continue
        fade_dir = -row["direction"]
        entry_price = daily_hilo["close"].iloc[pos]
        window = daily_hilo.iloc[pos + 1:pos + 1 + 3]
        if len(window) == 0:
            continue
        exit_price = window["close"].iloc[-1]
        pnl_list.append((exit_price - entry_price) * fade_dir)
        dates.append(ts)
    return np.array(pnl_list), pd.DatetimeIndex(dates)


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    block_mask = (signal.index >= pd.Timestamp(POOLED_START)) & (signal.index <= pd.Timestamp(POOLED_END))
    valid = signal.loc[block_mask].dropna(subset=["z"])
    lo = valid["z"].quantile(EXTREME_DECILE)
    hi = valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])

    edges = pd.date_range(pd.Timestamp(POOLED_START), pd.Timestamp(POOLED_END) + pd.Timedelta(days=1), periods=N_GROUPS + 1)

    def group_of(ts) -> int:
        ts_naive = pd.Timestamp(ts).tz_localize(None)
        for g in range(N_GROUPS):
            if edges[g] <= ts_naive < edges[g + 1]:
                return g
        return N_GROUPS - 1

    variant_names = [f"top{int(f*100)}pct" for f in CUTOFF_TOP_FRACTIONS]
    variant_group_returns = {}
    for name, frac in zip(variant_names, CUTOFF_TOP_FRACTIONS):
        pnl_arr, dates = evaluate_cutoff_with_dates(events, daily_hilo, frac)
        groups = np.array([group_of(ts) for ts in dates])
        variant_group_returns[name] = {g: pnl_arr[groups == g] for g in range(N_GROUPS)}
        print(f"  {name}: n_events={len(pnl_arr):,}")

    splits = list(combinations(range(N_GROUPS), N_GROUPS // 2))
    print(f"\n{'='*80}\nPBO (as-if, disclosed adaptation): C({N_GROUPS},{N_GROUPS//2})={len(splits)} "
          f"combinatorial IS/OOS splits, {len(variant_names)} variants\n{'='*80}")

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
    print(f"\n  Reminder: this is an AS-IF diagnostic on the volume-cutoff-grid family, not a measurement")
    print(f"  of this candidate's own actual (a priori, non-selected) cutoff choice -- see module docstring.")


if __name__ == "__main__":
    main()
