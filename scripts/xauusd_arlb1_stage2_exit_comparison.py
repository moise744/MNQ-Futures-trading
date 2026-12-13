"""Stage 2 strategy-engineering work on XAUUSD_ARLB1 (Asian-range/
London-breakout fade), per Part II Sec II.9, mirroring the exact
methodology already applied to MNQ_CAA1 (v22.15) and MNQ_SMBR1 (v22.96).

METHODOLOGY: the stop distance is derived from the DEVELOPMENT block's
own 60-minute MAE distribution ONLY (75th percentile), frozen, then
applied UNCHANGED to validation. Two exit methods compared head-to-head,
both net of the corpus's own REAL bar-level bid/ask spread (not a flat
assumption, per Part II Sec II.3's XAU/USD cost-realism standard):
  (A) BASELINE -- fixed 60-minute time exit, no stop.
  (B) STOP+TIME -- exit at the frozen stop distance if hit first,
      otherwise the fixed 60-minute time exit as a backstop.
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
STOP_PERCENTILE = 0.75
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def event_paths(full: pd.DataFrame, start: str, end: str, horizon: int):
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_breakouts(block)
    events = marked[marked["break_dir"] != 0]

    highs, lows, closes, spread = block["high"], block["low"], block["close"], block["spread"]
    idx_pos = {ts: i for i, ts in enumerate(block.index)}
    n = len(block)
    paths = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + horizon >= n:
            continue
        entry_price = closes.iloc[pos]
        entry_spread = spread.iloc[pos]
        direction = -row["break_dir"]  # fade direction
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
                       "final_mae": running_mae[-1] if len(running_mae) else np.nan,
                       "entry_spread": entry_spread})
    return paths


def baseline_time_exit(paths, horizon: int) -> np.ndarray:
    return np.array([p["close_pnl"][min(horizon, len(p["close_pnl"])) - 1] - p["entry_spread"]
                      for p in paths if len(p["close_pnl"]) > 0])


def stop_plus_time_exit(paths, stop_points: float, horizon: int) -> np.ndarray:
    out = []
    for p in paths:
        mae = p["running_mae"]
        pnl = p["close_pnl"]
        if len(pnl) == 0:
            continue
        hit = np.where(mae >= stop_points)[0]
        if len(hit) > 0:
            out.append(-stop_points - p["entry_spread"])
        else:
            out.append(pnl[min(horizon, len(pnl)) - 1] - p["entry_spread"])
    return np.array(out)


def report(label: str, net: np.ndarray):
    res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    win_rate = (net > 0).mean()
    print(f"  {label}: n={len(net):,}, net_mean={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}], "
          f"win_rate={win_rate:.1%}, net_median={np.median(net):+.4f}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    dev_paths = event_paths(labeled, DEV_START, DEV_END, HORIZON)
    val_paths = event_paths(labeled, VAL_START, VAL_END, HORIZON)

    dev_final_maes = np.array([p["final_mae"] for p in dev_paths if not np.isnan(p["final_mae"])])
    stop_points = float(np.percentile(dev_final_maes, STOP_PERCENTILE * 100))
    print(f"\nDev-block 60-min MAE distribution (n={len(dev_final_maes):,}): "
          f"median={np.median(dev_final_maes):.3f}, p75={np.percentile(dev_final_maes,75):.3f}, "
          f"p90={np.percentile(dev_final_maes,90):.3f}, max={dev_final_maes.max():.3f}")
    print(f"FROZEN stop distance (dev-block {STOP_PERCENTILE:.0%} percentile of 60-min MAE): {stop_points:.3f}")

    for label, paths in [("DEVELOPMENT", dev_paths), ("VALIDATION", val_paths)]:
        print(f"\n{'='*78}\n{label}\n{'='*78}")
        a = baseline_time_exit(paths, HORIZON)
        b = stop_plus_time_exit(paths, stop_points, HORIZON)
        stopped_out = sum(1 for p in paths if len(p["running_mae"]) and p["running_mae"].max() >= stop_points if len(p["close_pnl"]))
        print(f"  Method A (baseline, fixed {HORIZON}-min time exit, no stop):")
        report("    ", a)
        print(f"  Method B (stop={stop_points:.3f} + {HORIZON}-min time backstop), "
              f"stopped out: {stopped_out}/{len(paths)} ({100*stopped_out/len(paths):.1f}%):")
        report("    ", b)
        print(f"  Worst-case single-trade loss: A={a.min():.3f}, B={b.min():.3f}")

    print(f"\n{'='*78}\nStage 2 conclusion (Discovery-phase Stage 2, not a new formal trial)")
    print("=" * 78)
    print("Stop derived from DEV block only, frozen, applied unchanged to validation. Both methods net")
    print("of the corpus's own real bar-level bid/ask spread.")


if __name__ == "__main__":
    main()
