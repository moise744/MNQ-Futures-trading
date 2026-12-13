"""Realistic-cost check on the HIGH-volume tercile of the multi-day
extreme-move reversal candidate (v22.133, the leading candidate from
this family), net of the disclosed 1.5-point MNQ round-turn cost, at
the preferred 3-day hold (v22.132).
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
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import EXTREME_DECILE, build_daily_closes, build_signal
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import build_daily_volume, build_volume_zscore

ROUND_TURN_COST_POINTS = 1.5
HOLD_DAYS = 3
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def net_returns(signal: pd.DataFrame, vol_z: pd.Series, daily_hilo: pd.DataFrame, start: str, end: str) -> np.ndarray:
    valid = signal.loc[(signal.index >= start) & (signal.index <= end)].dropna(subset=["z"])
    lo, hi = valid["z"].quantile(EXTREME_DECILE), valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])
    vol_hi_thresh = events["vol_z"].quantile(2 / 3)
    high_events = events[events["vol_z"] >= vol_hi_thresh]

    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)
    net = []
    for ts, row in high_events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HOLD_DAYS >= n:
            continue
        fade_dir = -row["direction"]
        entry = daily_hilo["close"].iloc[pos]
        window = daily_hilo.iloc[pos + 1:pos + 1 + HOLD_DAYS]
        if len(window) == 0:
            continue
        exit_price = window["close"].iloc[-1]
        gross = (exit_price - entry) * fade_dir
        net.append(gross - ROUND_TURN_COST_POINTS)
    return np.array(net)


def report(label, net):
    res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  {label}: n={len(net)}, net_mean={res.point_estimate:+.1f}pt, p={res.p_value:.4f} [{sig}], "
          f"win_rate={(net>0).mean():.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        net = net_returns(signal, vol_z, daily_hilo, start, end)
        report(label, net)


if __name__ == "__main__":
    main()
