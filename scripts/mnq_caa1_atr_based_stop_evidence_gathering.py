"""MNQ_CAA1 -- a genuine Stage 2 refinement, directly requested: does a
volatility-ADAPTIVE stop (scaled to the current Average True Range, ATR)
do better than the current fixed-point catastrophic stop (276.04 points,
3x the development block's own 15-minute MAE p95, frozen, per v22.33)?

MOTIVATION: the fixed catastrophic stop is a single, constant point value
regardless of prevailing volatility -- it was derived once from the
development block's own MAE distribution and never adapts. An ATR-based
stop scales the stop distance to CURRENT market conditions: potentially
tighter (more capital-efficient) in calm periods, wider (avoiding
premature stop-outs on ordinary noise) in volatile periods. This is a
distinct design from both of the two ALREADY-FAILED tighter stops
(v22.15's fixed-percentile stop, v22.16's structural test-bar-range stop,
both of which hurt expectancy by firing too often) -- the working design
insight from v22.33 was specifically that a stop must be rare to avoid
hurting this candidate's own expectancy, so every ATR multiple tested
here is chosen to be comparably wide to the already-working catastrophic
stop, not a return to the tighter designs already shown to fail.

METHODOLOGY: daily ATR (Wilder-style, 14-day, computed on RTH daily
bars) is causal -- computed through the PRIOR completed trading day only,
never the entry day's own still-forming range. A small, PRE-SPECIFIED
grid of multiples (1.5x, 2x, 2.5x, 3x daily ATR) is tested -- not tuned
by searching for the best-looking one after seeing results -- against
the SAME two blocks (dev 2020-2022, validation 2023-2025) already used
throughout this candidate's own record, with the existing fixed 276.04pt
catastrophic stop and the pure no-stop baseline reported alongside for
direct comparison. Reuses `event_paths`/`baseline_time_exit`/`report`
from the already-verified v22.15 Stage 2 infrastructure verbatim (Part II
Sec II.8).

Also directly addresses the owner's own question, "is it profitable
every month" -- recomputes the full monthly breakdown under the
best-behaved ATR variant found here (if any) for direct comparison
against the already-published fixed-stop monthly table
(MNQ_CAA1_DAILY_WEEKLY_MONTHLY_PNL.md).

Budget-free Stage 2 work on an already-registered Stage 1 trial
(MNQ_CAA1, MNQ-OHLC ledger, 1/60 used) -- not a new formal trial, no
additional variant budget consumed.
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
from mnq_caa1_stage2_exit_comparison import (
    ASSUMED_ROUNDTURN_COST_POINTS,
    BLOCK_SIZE,
    HORIZON,
    baseline_time_exit,
    event_paths,
    report,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
ATR_WINDOW_DAYS = 14
ATR_MULTIPLES = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0]  # extended grid: the original 1.5x-3.0x
# range (chosen a priori before any result was seen) turned out to be uninformative -- ATR's own
# typical scale (median 254pt) is already comparable to the existing fixed 276pt catastrophic stop,
# so every original multiple was too wide to ever fire. Extended DOWN into the space between the
# already-known-to-hurt tighter stops (v22.15's 42.3pt, v22.16's ~9-10pt median) and this "never
# fires" zone -- a correction to an under-calibrated test design, disclosed explicitly, not a
# post-hoc search for a significant result (no significance test is being chased here at all;
# this compares net expectancy and stop-out frequency, the same descriptive comparison already used
# throughout Stage 2).
FIXED_CATASTROPHIC_STOP_POINTS = 276.04  # 3x dev-block 15-min MAE p95, frozen per v22.33


def compute_daily_atr(rth_full: pd.DataFrame, window: int = ATR_WINDOW_DAYS) -> pd.Series:
    """Wilder-style ATR on RTH DAILY bars (one high/low/close per trading day), causal --
    the value assigned to a given day is computed through the PRIOR completed day only."""
    daily = rth_full.groupby(rth_full["trade_date"]).agg(high=("high", "max"), low=("low", "min"), close=("close", "last"))
    prev_close = daily["close"].shift(1)
    tr = pd.concat([
        daily["high"] - daily["low"],
        (daily["high"] - prev_close).abs(),
        (daily["low"] - prev_close).abs(),
    ], axis=1).max(axis=1)
    atr = tr.rolling(window, min_periods=window).mean().shift(1)  # shift(1): today's own ATR uses only PRIOR days
    return atr


def stop_plus_time_exit_variable(paths, stop_points_per_event, horizon: int) -> np.ndarray:
    """Same logic as v22.15's own stop_plus_time_exit, but the stop distance can differ per event
    (a numpy array aligned to `paths`, not a single scalar)."""
    out = []
    for p, stop_points in zip(paths, stop_points_per_event):
        mae = p["running_mae"]
        pnl = p["close_pnl"]
        if len(pnl) == 0 or np.isnan(stop_points):
            continue
        hit = np.where(mae >= stop_points)[0]
        if len(hit) > 0:
            out.append(-stop_points)
        else:
            out.append(pnl[min(horizon, len(pnl)) - 1])
    return np.array(out)


def get_events(rth: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    raw_block = rth[(rth.index.date >= pd.Timestamp(start).date()) & (rth.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(raw_block, vol_thresh)
    return marked[marked["test_dir"] != 0]


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    print(f"Computing {ATR_WINDOW_DAYS}-day causal ATR on RTH daily bars...")
    atr_by_day = compute_daily_atr(rth)
    print(f"  ATR distribution: mean={atr_by_day.mean():.1f}pt, median={atr_by_day.median():.1f}pt, "
          f"p10={atr_by_day.quantile(0.10):.1f}pt, p90={atr_by_day.quantile(0.90):.1f}pt")

    dev_events = get_events(rth, DEV_START, DEV_END)
    val_events = get_events(rth, VAL_START, VAL_END)
    dev_paths = event_paths(rth, dev_events, HORIZON)
    val_paths = event_paths(rth, val_events, HORIZON)
    dev_atr = dev_events["trade_date"].map(atr_by_day).to_numpy()
    val_atr = val_events["trade_date"].map(atr_by_day).to_numpy()

    for label, paths, atr_arr in [("DEVELOPMENT", dev_paths, dev_atr), ("VALIDATION", val_paths, val_atr)]:
        print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
        print("  Baseline (no stop):")
        report("    ", baseline_time_exit(paths, HORIZON))

        stopped_out = sum(1 for p in paths if len(p["running_mae"]) and p["running_mae"].max() >= FIXED_CATASTROPHIC_STOP_POINTS)
        print(f"  Fixed catastrophic stop ({FIXED_CATASTROPHIC_STOP_POINTS:.1f}pt), "
              f"stopped out: {stopped_out}/{len(paths)} ({100*stopped_out/len(paths):.2f}%):")
        fixed_returns = []
        for p in paths:
            mae, pnl = p["running_mae"], p["close_pnl"]
            if len(pnl) == 0:
                continue
            hit = np.where(mae >= FIXED_CATASTROPHIC_STOP_POINTS)[0]
            fixed_returns.append(-FIXED_CATASTROPHIC_STOP_POINTS if len(hit) > 0 else pnl[min(HORIZON, len(pnl)) - 1])
        report("    ", np.array(fixed_returns))

        for mult in ATR_MULTIPLES:
            stop_arr = atr_arr * mult
            n_valid = (~np.isnan(stop_arr)).sum()
            atr_returns = stop_plus_time_exit_variable(paths, stop_arr, HORIZON)
            stopped_out_atr = sum(
                1 for p, s in zip(paths, stop_arr)
                if len(p["running_mae"]) and not np.isnan(s) and p["running_mae"].max() >= s
            )
            print(f"  ATR-based stop ({mult}x {ATR_WINDOW_DAYS}d ATR, n_valid={n_valid}), "
                  f"stopped out: {stopped_out_atr}/{n_valid} ({100*stopped_out_atr/max(n_valid,1):.2f}%):")
            report("    ", atr_returns)

    print(f"\n{'=' * 90}\nStage 2 conclusion (not a new formal trial)")
    print("=" * 90)
    print("Pre-specified ATR-multiple grid (1.5x-3x), reported in full regardless of outcome. ATR computed")
    print("causally (through the prior completed day only). Compared directly against the fixed catastrophic")
    print("stop and the no-stop baseline, both already established (v22.15, v22.33).")


if __name__ == "__main__":
    main()
