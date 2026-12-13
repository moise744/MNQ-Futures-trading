"""Trade-level MAE/MFE and realistic-cost check (Part I Sec 15/17) on the
Tweezer Top/Bottom REVERSAL finding at the 10-minute horizon (the one
horizon that cleared a genuine two-gate pass: dev p=0.0040, validation
p=0.0413, same sign; 6/6-year sign consistency; 3/4-cell robustness pass).
Real point-value entry at the fade direction, 10-minute hold, MAE/MFE over
that window, net of the disclosed 1.5-point MNQ round-turn cost.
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
from mnq_tweezer_pattern_evidence_gathering import build_signal, BLOCK_SIZE

HORIZON_MIN = 10
COST_PTS = 1.5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_mae_mfe(rth: pd.DataFrame, events: pd.DataFrame, horizon: int) -> pd.DataFrame:
    close = rth["close"].to_numpy()
    high = rth["high"].to_numpy()
    low = rth["low"].to_numpy()
    idx_pos = {ts: i for i, ts in enumerate(rth.index)}
    rows = []
    for ts, ev in events.iterrows():
        i = idx_pos[ts]
        if i + horizon >= len(rth):
            continue
        entry = close[i]
        d = int(ev["event_dir"])  # trade direction = fade direction
        window_high = high[i + 1:i + 1 + horizon]
        window_low = low[i + 1:i + 1 + horizon]
        window_close = close[i + horizon]
        if d == 1:  # long (fade a tweezer bottom, expect up)
            mfe = float(np.max(window_high) - entry)
            mae = float(entry - np.min(window_low))
            net_pts = float(window_close - entry)
        else:  # short (fade a tweezer top, expect down)
            mfe = float(entry - np.min(window_low))
            mae = float(np.max(window_high) - entry)
            net_pts = float(entry - window_close)
        rows.append((mfe, mae, net_pts))
    return pd.DataFrame(rows, columns=["mfe", "mae", "gross_pts"])


def run_block(rth: pd.DataFrame, sig: pd.DataFrame, start, end, label: str):
    block = sig[(sig.index.date >= pd.Timestamp(start).date()) & (sig.index.date <= pd.Timestamp(end).date())]
    events = block[block["tweezer_fire"] & (block["event_dir"] != 0)]
    res = compute_mae_mfe(rth, events, HORIZON_MIN)
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    print(f"  n={len(res):,}")
    if len(res) < 30:
        print("  too few, skipping")
        return
    mfe_mae_ratio = res["mfe"].mean() / res["mae"].mean() if res["mae"].mean() != 0 else float("nan")
    win_rate = (res["gross_pts"] > 0).mean()
    print(f"  mean MFE={res['mfe'].mean():.3f}pt  mean MAE={res['mae'].mean():.3f}pt  MFE/MAE ratio={mfe_mae_ratio:.3f}")
    print(f"  gross mean={res['gross_pts'].mean():+.4f}pt  win rate={win_rate:.1%}")
    gross_res = block_bootstrap_mean(res["gross_pts"].tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    print(f"  gross significance: mean={gross_res.point_estimate:+.4f}pt p={gross_res.p_value:.4f}")
    net = (res["gross_pts"] - COST_PTS).tolist()
    net_res = block_bootstrap_mean(net, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    net_sig = "SIGNIFICANT" if net_res.p_value < 0.05 else "not significant"
    print(f"  NET of {COST_PTS}pt cost: mean={net_res.point_estimate:+.4f}pt p={net_res.p_value:.4f} [{net_sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    sig = build_signal(rth)

    run_block(rth, sig, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, sig, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")


if __name__ == "__main__":
    main()
