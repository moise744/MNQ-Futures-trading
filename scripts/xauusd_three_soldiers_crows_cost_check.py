"""Realistic-cost check on the XAU/USD Three White Soldiers/Black Crows
candidate (v22.121, MARGINAL but with 6/6-year sign consistency and a
very high firing frequency) -- net of the corpus's own REAL bar-level
bid/ask spread (Part II Sec II.3's own XAU/USD cost-realism standard),
at the 10-minute horizon (closest to significance pooled).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_three_soldiers_crows_evidence_gathering import find_patterns, BLOCK_SIZE
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

HORIZON = 10
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def net_returns(ny: pd.DataFrame, start: str, end: str) -> np.ndarray:
    block = ny[(ny.index >= pd.Timestamp(start, tz=ny.index.tz)) & (ny.index <= pd.Timestamp(end, tz=ny.index.tz))]
    marked = find_patterns(block)
    events = marked[marked["pattern_dir"] != 0]

    close, spread = block["close"], block["spread"]
    idx_pos = {ts: i for i, ts in enumerate(block.index)}
    n = len(block)
    out = []
    for ts, row in events.iterrows():
        pos = idx_pos[ts]
        if pos + HORIZON >= n:
            continue
        entry_price, entry_spread = close.iloc[pos], spread.iloc[pos]
        fade_dir = -row["pattern_dir"]  # this candidate's own edge is REVERSAL, so trade fades the pattern
        exit_price = close.iloc[pos + HORIZON]
        net = (exit_price - entry_price) * fade_dir - entry_spread
        out.append(net)
    return np.array(out)


def report(label, net):
    res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    win_rate = (net > 0).mean()
    print(f"  {label}: n={len(net):,}, net_mean={res.point_estimate:+.4f} (price units), p={res.p_value:.4f} "
          f"[{sig}], win_rate={win_rate:.1%}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION"),
                               ("2020-01-01", "2025-12-31", "POOLED")]:
        net = net_returns(ny, start, end)
        report(label, net)


if __name__ == "__main__":
    main()
