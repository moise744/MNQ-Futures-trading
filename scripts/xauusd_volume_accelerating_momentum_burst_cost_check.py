"""Realistic-cost follow-up on the XAU/USD volume-accelerating momentum
burst candidate (v22.276, MARGINAL -- a decisive, fully sign-consistent
development-block REVERSAL effect at all 3 horizons, not surviving
validation), per the OHLC-refocused-search synthesis's own suggested
next step (v22.281). Net of the corpus's own real bid/ask spread
(matching XAUUSD_ARLB1's own established cost-realism convention),
5-minute horizon (the horizon with the largest gross point estimate).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_volume_accelerating_momentum_burst_evidence_gathering import find_events

HORIZON_MIN = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(ny_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = ny_full[(ny_full["trade_date"] >= pd.Timestamp(start).date()) & (ny_full["trade_date"] <= pd.Timestamp(end).date())].copy()
    marked = find_events(block)
    events = marked[marked["event_dir"] != 0].copy()

    close = marked["close"].to_numpy()
    spread = marked["spread"].to_numpy()
    idx = marked.index
    pos = pd.Series(np.arange(len(idx)), index=idx)

    gross_list, net_list, entry_spreads = [], [], []
    for ts, row in events.iterrows():
        p0 = pos.loc[ts]
        p1 = p0 + HORIZON_MIN
        if p1 >= len(idx):
            continue
        # REVERSAL direction: fade the burst's own direction (the significant sign found, v22.276)
        fade_dir = -row["event_dir"]
        gross = (close[p1] - close[p0]) * fade_dir
        entry_spread = spread[p0]
        net = gross - entry_spread
        gross_list.append(gross)
        net_list.append(net)
        entry_spreads.append(entry_spread)

    n = len(gross_list)
    gross_res = block_bootstrap_mean(gross_list, block_size=30, n_bootstrap=3000, seed=0)
    net_res = block_bootstrap_mean(net_list, block_size=30, n_bootstrap=3000, seed=0)
    win_rate = np.mean([1 if v > 0 else 0 for v in net_list])
    print(f"  n={n:,}")
    print(f"  gross mean (fade direction, price units): {gross_res.point_estimate:+.5f}, p={gross_res.p_value:.4f} "
          f"[{'SIG' if gross_res.p_value < 0.05 else 'n.s.'}]")
    print(f"  mean entry-bar spread (real): {np.mean(entry_spreads):.5f}")
    print(f"  net-of-cost mean: {net_res.point_estimate:+.5f}, p={net_res.p_value:.4f} "
          f"[{'SIG' if net_res.p_value < 0.05 else 'n.s.'}], win rate={win_rate:.1%}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    run_block(ny, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), {HORIZON_MIN}m, net of real spread")
    run_block(ny, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END}), {HORIZON_MIN}m, net of real spread")


if __name__ == "__main__":
    main()
