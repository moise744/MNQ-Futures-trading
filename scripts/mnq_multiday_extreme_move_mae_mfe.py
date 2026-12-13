"""Trade-level MAE/MFE analysis on the MNQ multi-day extreme-move reversal
candidate (v22.128, MARGINAL but the largest-magnitude candidate found
this session) -- per Part I Sec 15, computing real point-value MAE/MFE
at the fade entry (reversal direction) over the 5-trading-day holding
period, using DAILY high/low as the intraday extremes within each day
of the hold (a reasonable approximation at daily resolution -- true
intrabar MAE/MFE would require 1-minute data over a 5-day window, not
attempted here).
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
from mnq_multiday_extreme_move_reversal_evidence_gathering import EXTREME_DECILE, build_signal

HORIZON = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_hilo(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    daily = rth.groupby("trade_date").agg(high=("high", "max"), low=("low", "min"), close=("close", "last"))
    daily.index = pd.to_datetime(daily.index)
    return daily.sort_index()


def run_block(signal: pd.DataFrame, daily_hilo: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block_mask = (signal.index >= pd.Timestamp(start)) & (signal.index <= pd.Timestamp(end))
    valid = signal.loc[block_mask].dropna(subset=["z"])
    lo = valid["z"].quantile(EXTREME_DECILE)
    hi = valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])

    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)
    mae_list, mfe_list, net_pnl_list = [], [], []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        fade_dir = -row["direction"]  # trade fades the extreme move (reversal bet)
        entry_price = daily_hilo["close"].iloc[pos]
        window = daily_hilo.iloc[pos + 1:pos + 1 + HORIZON]
        if len(window) == 0:
            continue
        if fade_dir == 1:
            mfe = window["high"].max() - entry_price
            mae = entry_price - window["low"].min()
        else:
            mfe = entry_price - window["low"].min()
            mae = window["high"].max() - entry_price
        exit_price = window["close"].iloc[-1]
        net_pnl = (exit_price - entry_price) * fade_dir
        mae_list.append(max(mae, 0.0))
        mfe_list.append(max(mfe, 0.0))
        net_pnl_list.append(net_pnl)

    mae_arr, mfe_arr, pnl_arr = np.array(mae_list), np.array(mfe_list), np.array(net_pnl_list)
    ratio = mfe_arr.mean() / mae_arr.mean() if mae_arr.mean() > 0 else float("nan")
    win_rate = (pnl_arr > 0).mean()
    res = block_bootstrap_mean(pnl_arr.tolist(), block_size=5, n_bootstrap=2000, seed=0)
    print(f"  n={len(pnl_arr)}, mean MAE={mae_arr.mean():.1f}pt, mean MFE={mfe_arr.mean():.1f}pt, "
          f"MFE/MAE ratio={ratio:.3f}")
    print(f"  mean net P&L (close-to-close, fade direction)={pnl_arr.mean():+.1f}pt "
          f"(p={res.p_value:.4f}), win_rate={win_rate:.1%}")
    print(f"  median MAE={np.median(mae_arr):.1f}pt, median MFE={np.median(mfe_arr):.1f}pt, "
          f"max single-trade MAE={mae_arr.max():.1f}pt")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_hilo = build_daily_hilo(rth)
    from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes
    daily_close = build_daily_closes(rth)
    signal = build_signal(daily_close)

    run_block(signal, daily_hilo, DEV_START, DEV_END, "DEVELOPMENT")
    run_block(signal, daily_hilo, VAL_START, VAL_END, "VALIDATION")


if __name__ == "__main__":
    main()
