"""MNQ_CAA1 + overnight-range entry filter -- a causal-threshold
verification, extending v22.227's own catch (which resolved the
underlying `find_absorption_tests` volume threshold) to the filter's
OWN additional threshold.

**The issue**: the overnight-range filter's own LOW/HIGH tercile cutoff
(`mnq_caa1_overnight_range_conditioning_evidence_gathering.py::run_block`)
is computed as `events["orange_ratio"].quantile(1/3)` / `quantile(2/3)`
-- a single number derived from the ENTIRE dev or validation block's own
event population at once, the identical whole-block-quantile pattern
already found and fixed for the base candidate's own volume threshold
(v22.227). Note `orange_ratio` ITSELF is already causal (a trailing
20-day rolling average, shifted) -- only the TERCILE CUTOFF applied to
it is not.

**Fix and test**: replace the whole-block tercile cutoff with a
genuinely causal trailing rolling quantile of the full daily orange_ratio
series (not just the event subset), at three window choices (60/90/120
trading days), combined with the already-verified causal volume
threshold (40-day window, v22.227's own cleanest choice) for the
absorption-event detection itself. If the LOW-overnight-range subgroup's
own edge survives, both of MNQ_CAA1's own live-relevant thresholds are
now confirmed causally implementable.

Not a new hypothesis -- a verification/robustness check on an already
-diligenced Stage 2 entry filter. No variant budget consumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import HIGH_VOLUME_TERCILE, compute_vol_ratio
from mnq_caa1_causal_threshold_verification import find_absorption_tests_causal
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels, to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import ADR_WINDOW, build_daily_overnight_range

VOL_WINDOW_DAYS = 40  # v22.227's own cleanest causal window for the base candidate
ORANGE_WINDOW_CHOICES_DAYS = [60, 90, 120]
TRADING_DAY_MINUTES = 390
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_group(rth_full: pd.DataFrame, events: pd.DataFrame, group_name: str):
    print(f"\n  {group_name}: n={len(events):,}")
    if len(events) < 20:
        print("    too few events, skipping")
        return
    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def run_block(rth_full: pd.DataFrame, vol_thresh_series: pd.Series, orange_ratio_causal_thresh: pd.Series,
              orange_ratio: pd.Series, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    thresh_block = vol_thresh_series.reindex(raw_block.index)
    block = find_absorption_tests_causal(raw_block, thresh_block)
    events = block[block["test_dir"] != 0].copy()
    events["trade_date"] = pd.to_datetime(events.index.date)
    events["orange_ratio"] = events["trade_date"].map(orange_ratio)
    events["orange_thresh_lo"] = events["trade_date"].map(orange_ratio_causal_thresh)
    events = events.dropna(subset=["orange_ratio", "orange_thresh_lo"])

    low = events[events["orange_ratio"] <= events["orange_thresh_lo"]]
    run_group(rth_full, low, "LOW overnight-range day (causal trailing threshold)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    print(f"Computing causal trailing-{VOL_WINDOW_DAYS}-day vol_ratio threshold (v22.227's own cleanest choice)...")
    window_min = VOL_WINDOW_DAYS * TRADING_DAY_MINUTES
    vol_thresh_series = rth["vol_ratio"].rolling(window_min, min_periods=window_min).quantile(HIGH_VOLUME_TERCILE).shift(1)

    print("Computing overnight-range ratio (already causal, v22.185's own construction)...")
    orange = build_daily_overnight_range(full, rth)
    orange["orange_avg20"] = orange["overnight_range"].shift(1).rolling(ADR_WINDOW).mean()
    orange_ratio = (orange["overnight_range"] / orange["orange_avg20"])

    for window_days in ORANGE_WINDOW_CHOICES_DAYS:
        print(f"\n{'#' * 90}\nCausal trailing-{window_days}-day orange_ratio tercile threshold\n{'#' * 90}")
        orange_thresh_lo = orange_ratio.rolling(window_days, min_periods=window_days).quantile(1 / 3).shift(1)
        run_block(rth, vol_thresh_series, orange_thresh_lo, orange_ratio, DEV_START, DEV_END,
                  f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
        run_block(rth, vol_thresh_series, orange_thresh_lo, orange_ratio, VAL_START, VAL_END,
                  f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nConclusion")
    print("=" * 90)
    print("If the LOW-overnight-range subgroup's own edge survives across window choices, both of")
    print("MNQ_CAA1's own live-relevant thresholds are confirmed causally implementable.")


if __name__ == "__main__":
    main()
