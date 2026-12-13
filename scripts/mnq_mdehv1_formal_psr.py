"""One-off PSR computation for the MNQ_MDEHV1 formal pre-registration
(multi-day extreme-move reversal, HIGH-volume-conditioned, 3-day hold),
using real point-value returns per event ("bet") -- RESEARCH_RULES.md Sec II.5's
own "report PSR first" standard. Not a new Discovery-phase screen;
reuses the exact frozen construction from v22.128-135 unmodified
(3-day z-scored extreme move, top/bottom decile; HIGH-volume tercile of
accompanying 3-day volume, computed within each block separately,
exactly as originally tested; 3-day hold; fade the extreme move's own
direction).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import probabilistic_sharpe_ratio, sharpe_ratio
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import (
    EXTREME_DECILE, build_daily_closes, build_signal,
)
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import (
    build_daily_volume, build_volume_zscore,
)

HOLD_DAYS = 3
ASSUMED_ROUNDTURN_COST_POINTS = 1.5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def point_returns_for_block(signal: pd.DataFrame, vol_z: pd.Series, daily_hilo: pd.DataFrame,
                             start: str, end: str) -> np.ndarray:
    block_mask = (signal.index >= pd.Timestamp(start)) & (signal.index <= pd.Timestamp(end))
    valid = signal.loc[block_mask].dropna(subset=["z"])
    lo = valid["z"].quantile(EXTREME_DECILE)
    hi = valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])

    vol_hi = events["vol_z"].quantile(2 / 3)
    high_vol_events = events[events["vol_z"] >= vol_hi]

    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)
    pts = []
    for ts, row in high_vol_events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HOLD_DAYS >= n:
            continue
        fade_dir = -row["direction"]
        entry_price = daily_hilo["close"].iloc[pos]
        exit_price = daily_hilo["close"].iloc[pos + HOLD_DAYS]
        pts.append((exit_price - entry_price) * fade_dir)
    return np.array(pts)


def report(label, pts):
    net = pts - ASSUMED_ROUNDTURN_COST_POINTS
    sr_gross = sharpe_ratio(pts.tolist())
    sr_net = sharpe_ratio(net.tolist())
    psr_gross = probabilistic_sharpe_ratio(pts.tolist(), benchmark_sharpe=0.0)
    psr_net = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"\n{label} (n={len(pts)}):")
    print(f"  gross mean={pts.mean():+.2f}pt, net mean={net.mean():+.2f}pt")
    print(f"  GROSS: per-bet Sharpe={sr_gross:.4f}, skew={psr_gross.skewness:.3f}, "
          f"kurt(excess)={psr_gross.kurtosis:.3f}, PSR(vs 0)={psr_gross.psr:.4f}")
    print(f"  NET  : per-bet Sharpe={sr_net:.4f}, skew={psr_net.skewness:.3f}, "
          f"kurt(excess)={psr_net.kurtosis:.3f}, PSR(vs 0)={psr_net.psr:.4f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION"),
                               ("2020-01-01", "2025-12-31", "POOLED (reference)")]:
        pts = point_returns_for_block(signal, vol_z, daily_hilo, start, end)
        report(label, pts)


if __name__ == "__main__":
    main()
