"""Realistic-cost follow-up on the MNQ Doji-cluster breakout candidate
(v22.273, MARGINAL -- a moderately-replicated continuation effect, 3 of
6 years individually significant, no dissenting significant year),
per the OHLC-refocused-search synthesis's own suggested next step
(v22.281). Net of the disclosed 1.5-point MNQ round-turn cost, at the
15-minute horizon (the strongest pooled validation cell).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_doji_cluster_breakout_evidence_gathering import find_breakout_events, BLOCK_SIZE
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

HORIZON_MIN = 15
ROUND_TURN_COST_PTS = 1.5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    marked = find_breakout_events(block)
    events = marked[marked["break_dir"] != 0].copy()

    close = marked["close"]
    fwd_pts = close.shift(-HORIZON_MIN) - close
    sub_fwd = fwd_pts.reindex(events.index).dropna()
    e = events.loc[sub_fwd.index]
    signed_gross = sub_fwd * e["break_dir"]
    signed_net = signed_gross - ROUND_TURN_COST_PTS

    n = len(signed_gross)
    gross_res = block_bootstrap_mean(signed_gross.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    net_res = block_bootstrap_mean(signed_net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    win_rate = (signed_net > 0).mean()

    print(f"  n={n:,}")
    print(f"  gross mean: {gross_res.point_estimate:+.3f} pts, p={gross_res.p_value:.4f} "
          f"[{'SIG' if gross_res.p_value < 0.05 else 'n.s.'}]")
    print(f"  net-of-cost mean: {net_res.point_estimate:+.3f} pts, p={net_res.p_value:.4f} "
          f"[{'SIG' if net_res.p_value < 0.05 else 'n.s.'}], win rate={win_rate:.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), {HORIZON_MIN}m, net of {ROUND_TURN_COST_PTS}pt cost")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END}), {HORIZON_MIN}m, net of {ROUND_TURN_COST_PTS}pt cost")


if __name__ == "__main__":
    main()
