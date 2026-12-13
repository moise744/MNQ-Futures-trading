"""Formal PSR computation for MNQ_SMBR1 (streak monotonic-body reversal),
RESEARCH_RULES.md v22.94's own formal Gate1/Gate2 pre-registration -- owner-
directed. Not a new Discovery-phase screen; reuses the exact frozen
construction from v22.76-v22.82 (mnq_streak_acceleration_deceleration
_evidence_gathering.py's own build_streak_events, pooled accelerating+
decelerating population, 15-minute horizon, fade/reversal entry)
unmodified. Per RESEARCH_RULES.md Part II Sec II.5's own "report PSR first"
standard, using real point-value, net-of-cost returns per event ("bet").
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
from mnq_streak_acceleration_deceleration_evidence_gathering import build_streak_events

HORIZON = 15
ASSUMED_ROUNDTURN_COST_POINTS = 1.5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def point_returns(rth_full: pd.DataFrame, events: pd.DataFrame) -> np.ndarray:
    """Real point-value return per event, entered in the FADE (reversal) direction --
    opposite the streak's own direction -- exited at the horizon's own fixed time close."""
    closes = rth_full["close"]
    idx_pos = {ts: i for i, ts in enumerate(rth_full.index)}
    n = len(rth_full)
    out = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        entry_price = closes.iloc[pos]
        exit_price = closes.iloc[pos + HORIZON]
        fade_dir = -row["streak_dir"]
        pts = (exit_price - entry_price) * fade_dir
        out.append(pts)
    return np.array(out)


def get_events(rth_full: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    block = rth_full[(rth_full.index >= pd.Timestamp(start, tz=rth_full.index.tz)) &
                      (rth_full.index <= pd.Timestamp(end, tz=rth_full.index.tz))]
    marked = build_streak_events(block)
    return marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]


def report(label, pts):
    net = pts - ASSUMED_ROUNDTURN_COST_POINTS
    sr_gross = sharpe_ratio(pts.tolist())
    sr_net = sharpe_ratio(net.tolist())
    psr_gross = probabilistic_sharpe_ratio(pts.tolist(), benchmark_sharpe=0.0)
    psr_net = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"\n{label} (n={len(pts)}):")
    print(f"  GROSS: per-bet Sharpe={sr_gross:.4f}, skew={psr_gross.skewness:.3f}, "
          f"kurt(excess)={psr_gross.kurtosis:.3f}, PSR(vs 0)={psr_gross.psr:.4f}")
    print(f"  NET  : per-bet Sharpe={sr_net:.4f}, skew={psr_net.skewness:.3f}, "
          f"kurt(excess)={psr_net.kurtosis:.3f}, PSR(vs 0)={psr_net.psr:.4f}")
    return net


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION"),
                               ("2020-01-01", "2025-12-31", "POOLED (reference)")]:
        events = get_events(rth, start, end)
        pts = point_returns(rth, events)
        report(label, pts)


if __name__ == "__main__":
    main()
