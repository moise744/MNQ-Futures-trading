"""Realistic-cost check on the MNQ midday-lull breakout candidate
(v22.125, MARGINAL with 5/6-year sign consistency) -- net of the
disclosed 1.5-point round-turn cost assumption already used throughout
this program's own MNQ cost checks (Part I Sec 17), at the 5-minute
horizon (closest to pooled/replicated significance), fading the
breakout's own direction (this candidate's edge leans REVERSAL).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_midday_lull_breakout_evidence_gathering import find_breakouts, BLOCK_SIZE

HORIZON = 5
ROUND_TURN_COST_POINTS = 1.5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def net_returns(rth: pd.DataFrame, start: str, end: str) -> np.ndarray:
    block = rth[(rth.index >= pd.Timestamp(start, tz=rth.index.tz)) & (rth.index <= pd.Timestamp(end, tz=rth.index.tz))]
    marked = find_breakouts(block)
    events = marked[marked["break_dir"] != 0]

    close = block["close"]
    idx_pos = {ts: i for i, ts in enumerate(block.index)}
    n = len(block)
    out = []
    for ts, row in events.iterrows():
        pos = idx_pos[ts]
        if pos + HORIZON >= n:
            continue
        entry_price = close.iloc[pos]
        fade_dir = -row["break_dir"]  # this candidate's edge is reversal, so trade fades the breakout
        exit_price = close.iloc[pos + HORIZON]
        gross_pts = (exit_price - entry_price) * fade_dir
        out.append(gross_pts - ROUND_TURN_COST_POINTS)
    return np.array(out)


def report(label, net):
    res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    win_rate = (net > 0).mean()
    print(f"  {label}: n={len(net):,}, net_mean={res.point_estimate:+.4f}pt, p={res.p_value:.4f} "
          f"[{sig}], win_rate={win_rate:.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION"),
                               ("2020-01-01", "2025-12-31", "POOLED")]:
        net = net_returns(rth, start, end)
        report(label, net)


if __name__ == "__main__":
    main()
