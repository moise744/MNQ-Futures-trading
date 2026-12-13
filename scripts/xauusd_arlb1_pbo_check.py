"""PBO (Probability of Backtest Overfitting) diagnostic for XAUUSD_ARLB1
(Asian-range/London-breakout fade), per Part II Sec II.5's own
requirement that PBO be applied as a complementary anti-overfitting
check -- matching the precedent already established for MNQ_CAA1
(v22.12) and disclosed with the identical scope caveat.

IMPORTANT, disclosed honestly: PBO's own classical purpose is to measure
the overfitting risk created by SELECTING the best-looking of several
candidate variants based on in-sample performance. XAUUSD_ARLB1's own
parameters (the original session-window definition) were chosen a
priori, before the v22.69 parameter-robustness grid was ever run -- not
selected by comparing the grid's own cells and picking the best. A
literal PBO therefore does not strictly apply to how XAUUSD_ARLB1's own
parameters were actually chosen. What follows is an "as-if" diagnostic
using the v22.69 grid's 4 window-definition variants as a stand-in
candidate set.

Method, following this project's own established PBO pattern: 8 equal-
length chronological blocks (2020-2025, shared across all 4 variants);
C(8,4)=70 combinatorial in-sample/out-of-sample splits; for each split,
the in-sample-best variant's own out-of-sample rank (among the 4) is
converted to a logit; PBO = fraction of splits where that logit is <=0.
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_robustness_check import GRID, add_local_hours, find_breakouts_variant

N_GROUPS = 8
HORIZON = 60
SAMPLE_START = pd.Timestamp("2020-01-01")
SAMPLE_END = pd.Timestamp("2025-12-31")


def sharpe(returns: np.ndarray) -> float:
    if len(returns) < 3 or np.std(returns, ddof=1) == 0:
        return 0.0
    return float(np.mean(returns) / np.std(returns, ddof=1))


def point_returns_net(full: pd.DataFrame, events: pd.DataFrame) -> np.ndarray:
    close, spread = full["close"].to_numpy(), full["spread"].to_numpy()
    idx = full.index
    pos = {t: i for i, t in enumerate(idx)}
    out = []
    for ts, row in events.iterrows():
        i = pos.get(ts)
        if i is None or i + HORIZON >= len(idx):
            continue
        entry_price, entry_spread = close[i], spread[i]
        fade_dir = -row["break_dir"]
        exit_price = close[i + HORIZON]
        out.append((exit_price - entry_price) * fade_dir - entry_spread)
    return np.array(out)


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    full = add_local_hours(full)
    full = full[(full.index >= SAMPLE_START.tz_localize("UTC")) & (full.index <= SAMPLE_END.tz_localize("UTC"))]

    edges = pd.date_range(SAMPLE_START, SAMPLE_END + pd.Timedelta(days=1), periods=N_GROUPS + 1, tz="UTC")

    def group_of(ts) -> int:
        for g in range(N_GROUPS):
            if edges[g] <= ts < edges[g + 1]:
                return g
        return N_GROUPS - 1

    variant_names = []
    variant_group_returns = {}
    for t_lo, t_hi, l_lo, l_hi in GRID:
        name = f"Asia[{t_lo:02d}-{t_hi:02d}] London[{l_lo:02d}-{l_hi:02d}]"
        variant_names.append(name)
        marked = find_breakouts_variant(full, t_lo, t_hi, l_lo, l_hi)
        events = marked[marked["break_dir"] != 0]
        pts_net = point_returns_net(full, events)
        event_times = events.index[:len(pts_net)]
        groups = np.array([group_of(ts) for ts in event_times])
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
    print(f"  XAUUSD_ARLB1's own actual (a priori, non-selected) parameter choice -- see module docstring.")


if __name__ == "__main__":
    main()
