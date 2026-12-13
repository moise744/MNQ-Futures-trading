"""Stage 2 strategy-engineering work on MNQ_SMBR1 (streak monotonic-body
reversal), per Part II Sec II.9, mirroring the exact methodology already
applied to MNQ_CAA1 (`mnq_caa1_stage2_exit_comparison.py`, v22.15).

METHODOLOGY, matching MNQ_CAA1's own two-gate discipline exactly: the
stop distance is DERIVED FROM THE DEVELOPMENT BLOCK ONLY (75th
percentile of the 15-minute MAE distribution among development events),
then FROZEN and applied UNCHANGED to validation.

Two exit methods compared head-to-head, both net of the same disclosed
1.5-point round-turn cost used throughout this candidate's own record:
  (A) BASELINE -- fixed 15-minute time exit, no stop (the exit method
      used throughout every prior Stage 1 test of this candidate).
  (B) STOP+TIME -- exit at the frozen stop distance if hit first,
      otherwise the fixed 15-minute time exit as a backstop.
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
from mnq_streak_acceleration_deceleration_evidence_gathering import build_streak_events

HORIZON = 15
ASSUMED_ROUNDTURN_COST_POINTS = 1.5
STOP_PERCENTILE = 0.75
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def get_events(rth_full: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    block = rth_full[(rth_full.index >= pd.Timestamp(start, tz=rth_full.index.tz)) &
                      (rth_full.index <= pd.Timestamp(end, tz=rth_full.index.tz))]
    marked = build_streak_events(block)
    return marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]


def event_paths(rth_full: pd.DataFrame, events: pd.DataFrame, horizon: int):
    highs, lows, closes = rth_full["high"], rth_full["low"], rth_full["close"]
    idx_pos = {ts: i for i, ts in enumerate(rth_full.index)}
    n = len(rth_full)
    paths = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + horizon >= n:
            continue
        entry_price = closes.iloc[pos]
        direction = -row["streak_dir"]  # fade/reversal direction
        end_pos = min(pos + horizon, n - 1)
        highs_fwd = highs.iloc[pos + 1:end_pos + 1].to_numpy()
        lows_fwd = lows.iloc[pos + 1:end_pos + 1].to_numpy()
        closes_fwd = closes.iloc[pos + 1:end_pos + 1].to_numpy()
        if direction == 1:
            running_mae = np.maximum.accumulate(entry_price - lows_fwd)
            close_pnl = closes_fwd - entry_price
        else:
            running_mae = np.maximum.accumulate(highs_fwd - entry_price)
            close_pnl = entry_price - closes_fwd
        paths.append({"running_mae": running_mae, "close_pnl": close_pnl,
                       "final_mae": running_mae[-1] if len(running_mae) else np.nan})
    return paths


def baseline_time_exit(paths, horizon: int) -> np.ndarray:
    return np.array([p["close_pnl"][min(horizon, len(p["close_pnl"])) - 1] for p in paths if len(p["close_pnl"]) > 0])


def stop_plus_time_exit(paths, stop_points: float, horizon: int) -> np.ndarray:
    out = []
    for p in paths:
        mae = p["running_mae"]
        pnl = p["close_pnl"]
        if len(pnl) == 0:
            continue
        hit = np.where(mae >= stop_points)[0]
        if len(hit) > 0:
            out.append(-stop_points)
        else:
            out.append(pnl[min(horizon, len(pnl)) - 1])
    return np.array(out)


def report(label: str, returns_gross: np.ndarray):
    net = returns_gross - ASSUMED_ROUNDTURN_COST_POINTS
    res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    win_rate = (net > 0).mean()
    print(f"  {label}: n={len(net):,}, net_mean={res.point_estimate:+.3f} pts, p={res.p_value:.4f} [{sig}], "
          f"win_rate={win_rate:.1%}, net_median={np.median(net):+.3f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    dev_events = get_events(rth, DEV_START, DEV_END)
    val_events = get_events(rth, VAL_START, VAL_END)

    dev_paths = event_paths(rth, dev_events, HORIZON)
    val_paths = event_paths(rth, val_events, HORIZON)

    dev_final_maes = np.array([p["final_mae"] for p in dev_paths if not np.isnan(p["final_mae"])])
    stop_points = float(np.percentile(dev_final_maes, STOP_PERCENTILE * 100))
    print(f"\nDev-block 15-min MAE distribution (n={len(dev_final_maes):,}): "
          f"median={np.median(dev_final_maes):.3f}, p75={np.percentile(dev_final_maes,75):.3f}, "
          f"p90={np.percentile(dev_final_maes,90):.3f}, max={dev_final_maes.max():.3f}")
    print(f"FROZEN stop distance (dev-block {STOP_PERCENTILE:.0%} percentile of 15-min MAE): {stop_points:.3f} points")

    for label, paths in [("DEVELOPMENT", dev_paths), ("VALIDATION", val_paths)]:
        print(f"\n{'='*78}\n{label}\n{'='*78}")
        a = baseline_time_exit(paths, HORIZON)
        b = stop_plus_time_exit(paths, stop_points, HORIZON)
        stopped_out = sum(1 for p in paths if len(p["running_mae"]) and p["running_mae"].max() >= stop_points if len(p["close_pnl"]))
        print(f"  Method A (baseline, fixed {HORIZON}-min time exit, no stop):")
        report("    ", a)
        print(f"  Method B (stop={stop_points:.2f}pt + {HORIZON}-min time backstop), "
              f"stopped out: {stopped_out}/{len(paths)} ({100*stopped_out/len(paths):.1f}%):")
        report("    ", b)

    print(f"\n{'='*78}\nStage 2 conclusion (Discovery-phase Stage 2, not a new formal trial)")
    print("=" * 78)
    print("Stop derived from DEV block only, frozen, applied unchanged to validation. Both methods")
    print("reported net of the same 1.5pt cost.")


if __name__ == "__main__":
    main()
