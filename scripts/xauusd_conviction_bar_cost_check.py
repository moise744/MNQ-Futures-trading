"""Realistic-cost check on the XAU/USD conviction-bar reversal candidate
(v22.266-candidate, PROMISING/EXPLORATORY) -- net of the corpus's own
real bid/ask spread, matching XAUUSD_ARLB1's own established cost
-realism convention. The natural next diligence step given the small
per-bar gross effect size."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_conviction_bar_evidence_gathering import build_signal, RANGE_DECILE, CLOSE_LOCATION_THRESHOLD

BLOCK_SIZE = 30
HORIZON_MIN = 5


def run_block(ny, close_from_high, close_from_low, start, end, label):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = ny[(ny.index >= pd.Timestamp(start, tz="UTC")) & (ny.index <= pd.Timestamp(end, tz="UTC"))]
    block = block.dropna(subset=["range_ratio"])
    thresh = block["range_ratio"].quantile(RANGE_DECILE)
    large_range = block[block["range_ratio"] >= thresh]
    cfh = close_from_high.reindex(large_range.index)
    cfl = close_from_low.reindex(large_range.index)
    bullish = large_range[cfh <= CLOSE_LOCATION_THRESHOLD]
    bearish = large_range[cfl <= CLOSE_LOCATION_THRESHOLD]
    events = pd.concat([pd.Series(1, index=bullish.index), pd.Series(-1, index=bearish.index)]).sort_index()
    events = events[~events.index.duplicated(keep="first")]

    idx = ny.index
    pos = {t: i for i, t in enumerate(idx)}
    close = ny["close"].to_numpy()
    spread = ny["spread"].to_numpy()

    gross_list, cost_list, entry_spreads = [], [], []
    for ts, dirn in events.items():
        i = pos.get(ts)
        if i is None or i + HORIZON_MIN >= len(idx):
            continue
        entry_price = close[i]
        entry_spread = spread[i]
        exit_price = close[i + HORIZON_MIN]
        # REVERSAL direction: bet against the conviction bar's own direction
        net_gross = (exit_price - entry_price) * (-dirn)
        gross_list.append(net_gross)
        cost_list.append(net_gross - entry_spread)
        entry_spreads.append(entry_spread)

    gross_arr = np.array(gross_list)
    cost_arr = np.array(cost_list)
    print(f"  n trades: {len(gross_arr):,}")
    print(f"  mean gross (reversal, price units): {gross_arr.mean():+.5f}")
    print(f"  mean entry-bar spread (real): {np.mean(entry_spreads):.5f}")
    res_gross = block_bootstrap_mean(gross_arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"  GROSS significance: p={res_gross.p_value:.4f} [{'SIG' if res_gross.p_value<0.05 else 'n.s.'}]")
    res_cost = block_bootstrap_mean(cost_arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res_cost.p_value < 0.05 else "not significant"
    print(f"  NET-OF-COST mean: {res_cost.point_estimate:+.5f}, p={res_cost.p_value:.4f} [{sig}]")
    print(f"  NET-OF-COST win rate: {(cost_arr>0).mean():.1%}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    ny, close_from_high, close_from_low = build_signal(ny)

    run_block(ny, close_from_high, close_from_low, "2020-01-01", "2022-12-31", "DEVELOPMENT block (2020-01-01..2022-12-31) -- 5min REVERSAL, net of real spread")
    run_block(ny, close_from_high, close_from_low, "2023-01-01", "2025-12-31", "VALIDATION block (2023-01-01..2025-12-31) -- 5min REVERSAL, net of real spread")


if __name__ == "__main__":
    main()
