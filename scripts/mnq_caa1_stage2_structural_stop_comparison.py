"""Stage 2 strategy-engineering work on MNQ_CAA1, follow-up to the first
exit-method comparison (`mnq_caa1_stage2_exit_comparison.py`), which
found that a fixed-point stop (75th percentile of the dev-block MAE
distribution) made the candidate WORSE, not better, in both blocks --
an honest negative result, not a rescue attempt.

This screen tests a genuinely different, STRUCTURAL stop design instead
of a single fixed point distance, per that report's own flagged next
step: exit if price CLOSES back through the OPPOSITE side of the test
bar's own range -- i.e., the same bar whose own high/low defined the
absorption-test event in the first place. Mechanism-consistent rationale
(Part I Sec 16): the setup's own thesis is that the tested level will
eventually break in the continuation direction; a close back through the
test bar's own opposite extreme represents a full reversal through the
entire "battle zone" that defined the event, a more direct signal that
the thesis has failed than an arbitrary fixed point count. This distance
is PER-EVENT and VARIABLE (scaled to that specific bar's own range),
not a single fixed number applied uniformly -- a structurally different
design from the first (fixed-point) attempt, not a re-tuning of it.

No look-ahead, no fitting: the stop distance for each event is fully
determined by information already known at entry (the test bar's own
already-formed high/low), so there is nothing to "derive from the dev
block" here -- this design requires no free parameter besides the
mechanism itself, unlike the fixed-point version's own dev-derived
percentile.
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
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def event_paths_with_structural_stop(rth_full: pd.DataFrame, events: pd.DataFrame, horizon: int):
    highs, lows, closes = rth_full["high"], rth_full["low"], rth_full["close"]
    idx_pos = {ts: i for i, ts in enumerate(rth_full.index)}
    n = len(rth_full)
    out = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + horizon >= n:
            continue
        entry_price = closes.iloc[pos]
        direction = row["test_dir"]
        test_bar_low = lows.iloc[pos]
        test_bar_high = highs.iloc[pos]
        # Structural stop level: the OPPOSITE side of the test bar's own range.
        if direction == 1:
            stop_level = test_bar_low
            structural_stop_distance = entry_price - stop_level
        else:
            stop_level = test_bar_high
            structural_stop_distance = stop_level - entry_price

        end_pos = min(pos + horizon, n - 1)
        closes_fwd = closes.iloc[pos + 1:end_pos + 1].to_numpy()
        if direction == 1:
            close_pnl = closes_fwd - entry_price
            # Bar-by-bar structural-stop check: did any forward CLOSE breach stop_level?
            stop_hit_idx = np.where(closes_fwd <= stop_level)[0]
        else:
            close_pnl = entry_price - closes_fwd
            stop_hit_idx = np.where(closes_fwd >= stop_level)[0]

        if len(close_pnl) == 0:
            continue
        out.append({
            "close_pnl": close_pnl,
            "structural_stop_distance": structural_stop_distance,
            "stop_hit_at": stop_hit_idx[0] if len(stop_hit_idx) > 0 else None,
        })
    return out


def baseline_time_exit(paths, horizon: int) -> np.ndarray:
    return np.array([p["close_pnl"][min(horizon, len(p["close_pnl"])) - 1] for p in paths])


def structural_stop_exit(paths, horizon: int) -> np.ndarray:
    out = []
    for p in paths:
        pnl = p["close_pnl"]
        if p["stop_hit_at"] is not None:
            hit = p["stop_hit_at"]
            out.append(pnl[hit])  # exit AT the close that breached the structural level (a close-based stop)
        else:
            out.append(pnl[min(horizon, len(pnl)) - 1])
    return np.array(out)


def report(returns_gross: np.ndarray):
    net = returns_gross - ASSUMED_ROUNDTURN_COST_POINTS
    res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    win_rate = (net > 0).mean()
    print(f"    n={len(net):,}, net_mean={res.point_estimate:+.3f} pts, p={res.p_value:.4f} [{sig}], "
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

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        events = get_events(start, end)
        paths = event_paths_with_structural_stop(rth, events, HORIZON)
        distances = np.array([p["structural_stop_distance"] for p in paths])
        n_hit = sum(1 for p in paths if p["stop_hit_at"] is not None)

        print(f"\n{'='*78}\n{label}\n{'='*78}")
        print(f"  n events: {len(paths):,}")
        print(f"  Structural stop distance: median={np.median(distances):.3f}, "
              f"mean={distances.mean():.3f}, p75={np.percentile(distances,75):.3f}")
        print(f"  Method A (baseline, fixed {HORIZON}-min time exit, no stop):")
        report(baseline_time_exit(paths, HORIZON))
        print(f"  Method C (structural stop: close back through test bar's own opposite extreme), "
              f"stopped out: {n_hit}/{len(paths)} ({100*n_hit/len(paths):.1f}%):")
        report(structural_stop_exit(paths, HORIZON))

    print(f"\n{'='*78}\nDiscovery-phase Stage 2 conclusion (not a new formal trial)")
    print("=" * 78)
    print("Structural stop distance is per-event and derived entirely from already-known information at")
    print("entry (the test bar's own range) -- no dev-block-derived free parameter, unlike Method B.")


if __name__ == "__main__":
    main()
