"""Realistic-cost check on the NARROW-Asian-range subgroup of
XAUUSD_ARLB1 (v22.207+ conditioning finding), net of the corpus's own
real bid/ask spread at entry, matching the established ARLB1 cost
-realism convention (v22.103's own cost-sensitivity sweep, xauusd_arlb1_
cost_sensitivity_sweep.py). Registered 60-minute horizon.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_arlb1_asian_range_conditioning_evidence_gathering import build_asian_range_ratio
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(full: pd.DataFrame, asian_ratio: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    events = find_breakouts(block)
    events = events[events["break_dir"] != 0].copy()
    events["asian_ratio"] = events["utc_date"].map(lambda d: asian_ratio.get(pd.Timestamp(d), np.nan))
    events = events.dropna(subset=["asian_ratio"])
    threshold_lo = events["asian_ratio"].quantile(1 / 3)
    narrow = events[events["asian_ratio"] <= threshold_lo]

    close, spread = block["close"].to_numpy(), block["spread"].to_numpy()
    high, low = block["high"].to_numpy(), block["low"].to_numpy()
    idx = block.index
    pos = {t: i for i, t in enumerate(idx)}

    gross_list, net_list, mfe_list, mae_list, entry_spread_list = [], [], [], [], []
    for ts, row in narrow.iterrows():
        i = pos[ts]
        if i + HORIZON >= len(idx):
            continue
        entry_price, entry_spread = close[i], spread[i]
        entry_spread_list.append(entry_spread)
        fade_dir = -row["break_dir"]
        exit_price = close[i + HORIZON]
        gross = (exit_price - entry_price) * fade_dir
        gross_list.append(gross)
        net_list.append(gross - entry_spread)
        window_h = high[i + 1:i + 1 + HORIZON]
        window_l = low[i + 1:i + 1 + HORIZON]
        if fade_dir > 0:
            mfe_list.append(max(window_h.max() - entry_price, 0.0))
            mae_list.append(max(entry_price - window_l.min(), 0.0))
        else:
            mfe_list.append(max(entry_price - window_l.min(), 0.0))
            mae_list.append(max(window_h.max() - entry_price, 0.0))

    gross_arr, net_arr = np.array(gross_list), np.array(net_list)
    mfe_mean, mae_mean = np.mean(mfe_list), np.mean(mae_list)
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"  n={len(gross_arr):,}: MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")
    print(f"  gross mean={gross_arr.mean():+.4f}, mean real spread={np.mean(entry_spread_list):.4f}, "
          f"net mean={net_arr.mean():+.4f}")
    res_gross = block_bootstrap_mean(gross_arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    res_net = block_bootstrap_mean(net_arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"  gross p={res_gross.p_value:.4f} [{'SIG' if res_gross.p_value < 0.05 else 'ns'}]  "
          f"net p={res_net.p_value:.4f} [{'SIG' if res_net.p_value < 0.05 else 'ns'}]")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)
    asian_ratio = build_asian_range_ratio(labeled)

    run_block(labeled, asian_ratio, DEV_START, DEV_END, f"DEVELOPMENT ({DEV_START}..{DEV_END})")
    run_block(labeled, asian_ratio, VAL_START, VAL_END, f"VALIDATION ({VAL_START}..{VAL_END})")


if __name__ == "__main__":
    main()
