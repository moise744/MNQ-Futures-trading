"""Cost/slippage sensitivity sweep for XAUUSD_ARLB1, part of the owner-
directed deployment-readiness audit. Mirrors MNQ_CAA1's own cost-
sensitivity-sweep precedent (v22.35): rather than assume a single
spread multiple, sweeps a range of spread-cost multiples (1x = the
corpus's own real historical spread, as already used; up to 4x, a
severe stress scenario) to characterize exactly how much execution-
cost headroom exists before the edge disappears -- directly useful once
a live broker's own actual typical/worst-case spread is known, without
needing to re-run anything.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
SPREAD_MULTIPLES = [1.0, 1.5, 2.0, 2.5, 3.0, 4.0]


def gross_and_spread(full: pd.DataFrame, start: str, end: str):
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_breakouts(block)
    events = marked[marked["break_dir"] != 0].copy()

    close, spread = block["close"].to_numpy(), block["spread"].to_numpy()
    idx = block.index
    pos = {t: i for i, t in enumerate(idx)}

    gross_list, spread_list = [], []
    for ts, row in events.iterrows():
        i = pos[ts]
        if i + HORIZON >= len(idx):
            continue
        entry_price, entry_spread = close[i], spread[i]
        fade_dir = -row["break_dir"]
        exit_price = close[i + HORIZON]
        gross_list.append((exit_price - entry_price) * fade_dir)
        spread_list.append(entry_spread)
    return np.array(gross_list), np.array(spread_list)


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        gross, spread = gross_and_spread(labeled, start, end)
        print(f"\n{'=' * 78}\n{label} (n={len(gross):,}, mean gross={gross.mean():+.4f}, "
              f"mean real spread={spread.mean():.4f})\n{'=' * 78}")
        for mult in SPREAD_MULTIPLES:
            net = gross - mult * spread
            res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"  {mult:.1f}x real spread: net_mean={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}]")

        # breakeven multiple: find where mean net crosses zero
        lo, hi = 0.0, 20.0
        for _ in range(40):
            mid = (lo + hi) / 2
            net_mean = (gross - mid * spread).mean()
            if net_mean > 0:
                lo = mid
            else:
                hi = mid
        print(f"  Breakeven spread multiple (mean net = 0): {lo:.2f}x real spread")


if __name__ == "__main__":
    main()
