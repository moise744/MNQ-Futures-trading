"""Stage 2 strategy-engineering work on MNQ_CAA1 (continuation after
absorption), per Part II Sec II.9: "holding period, stop methodology,
and position sizing are all derived from the validated mechanism's own
natural characteristics, never imposed on it." This is the first Stage 2
work this program has ever done -- MNQ_CAA1 is the first candidate to
survive Stage 1 (mechanism discovery/validation) far enough to warrant
it.

Per Part I Sec 16: stops must never be arbitrary -- derived from the MAE
distribution. Per Sec II.2: exit methods are tested head-to-head, never
assumed (trailing vs. fixed is never assumed superior).

METHODOLOGY, matching this program's own two-gate discipline exactly:
the stop distance is DERIVED FROM THE DEVELOPMENT BLOCK ONLY (as the
75th percentile of the 15-minute MAE distribution among development
events -- a disclosed, a priori choice: a stop wide enough to contain
most "normal" adverse excursion en route to a working trade, without
being so wide it fails to distinguish a genuinely adverse move), then
FROZEN and applied UNCHANGED to validation -- exactly the same
discipline already applied to the entry construction itself (Part I
Sec 10).

Two exit methods compared head-to-head, both net of the same disclosed
1.5-point round-turn cost used throughout this candidate's own record:
  (A) BASELINE -- fixed 15-minute time exit, no stop (the exit method
      used throughout every prior Stage 1 test of this candidate,
      v22.6-v22.13; included here for direct comparison, not re-derived).
  (B) STOP+TIME -- exit at the frozen stop distance if hit first,
      otherwise the fixed 15-minute time exit as a backstop (a simple
      bracket, the most natural next step beyond a pure time exit).

Bar-by-bar paths are walked out to 15 minutes (matching the horizon this
candidate has been tested at throughout Stage 1) to determine, for each
event, whether and when the stop would have been hit.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON = 15
ASSUMED_ROUNDTURN_COST_POINTS = 1.5
STOP_PERCENTILE = 0.75  # of the DEV-block 15-min MAE distribution
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def event_paths(rth_full: pd.DataFrame, events: pd.DataFrame, horizon: int):
    """For each event, the bar-by-bar running P&L (in the trade's OWN direction) from the entry
    bar's own close, out to `horizon` minutes. Returns a list of 1-D numpy arrays (one per event,
    length up to `horizon`), the final-bar P&L, and the running MAE at each step."""
    highs, lows, closes = rth_full["high"], rth_full["low"], rth_full["close"]
    idx_pos = {ts: i for i, ts in enumerate(rth_full.index)}
    n = len(rth_full)
    paths = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + horizon >= n:
            continue
        entry_price = closes.iloc[pos]
        direction = row["test_dir"]  # continuation direction
        end_pos = min(pos + horizon, n - 1)
        # Running favorable/adverse excursion at each forward bar, signed onto trade direction.
        highs_fwd = highs.iloc[pos + 1:end_pos + 1].to_numpy()
        lows_fwd = lows.iloc[pos + 1:end_pos + 1].to_numpy()
        closes_fwd = closes.iloc[pos + 1:end_pos + 1].to_numpy()
        if direction == 1:
            running_mfe = np.maximum.accumulate(highs_fwd - entry_price)
            running_mae = np.maximum.accumulate(entry_price - lows_fwd)
            close_pnl = closes_fwd - entry_price
        else:
            running_mfe = np.maximum.accumulate(entry_price - lows_fwd)
            running_mae = np.maximum.accumulate(highs_fwd - entry_price)
            close_pnl = entry_price - closes_fwd
        paths.append({"running_mae": running_mae, "close_pnl": close_pnl, "final_mae": running_mae[-1] if len(running_mae) else np.nan})
    return paths


def baseline_time_exit(paths, horizon: int) -> np.ndarray:
    """Method A: fixed time exit at `horizon` minutes, no stop."""
    return np.array([p["close_pnl"][min(horizon, len(p["close_pnl"])) - 1] for p in paths if len(p["close_pnl"]) > 0])


def stop_plus_time_exit(paths, stop_points: float, horizon: int) -> np.ndarray:
    """Method B: exit at -stop_points if the running MAE reaches it first, else the fixed time
    exit at `horizon` minutes (a simple bracket, assuming an exact stop fill -- a disclosed
    approximation, no slippage-on-stop modeled beyond the same round-turn cost applied to both
    methods identically)."""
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
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    def get_events(start, end):
        raw_block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
        vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
        marked = find_absorption_tests(raw_block, vol_thresh)
        return marked[marked["test_dir"] != 0]

    dev_events = get_events(DEV_START, DEV_END)
    val_events = get_events(VAL_START, VAL_END)

    dev_paths = event_paths(rth, dev_events, HORIZON)
    val_paths = event_paths(rth, val_events, HORIZON)

    # Derive the stop from the DEVELOPMENT block's own 15-min MAE distribution ONLY.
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

    print(f"\n{'='*78}\nDiscovery-phase Stage 2 conclusion (not a new formal trial)")
    print("=" * 78)
    print("Stop derived from DEV block only, frozen, applied unchanged to validation -- same two-gate")
    print("discipline as the entry construction itself. Both methods reported net of the same 1.5pt cost.")


if __name__ == "__main__":
    main()
