"""MNQ_CAA1 (registered Trial #1) -- a causal-threshold verification,
prompted directly by preparing this candidate for eventual live/paper
deployment (owner's own stated goal, 2026-09-07).

**The issue found**: `find_absorption_tests`'s own `vol_thresh` parameter
has been supplied, in every prior use of this construction (Discovery,
formal registration `mnq_caa1_formal_psr.py`, the 12-cell robustness
grid, and the just-folded-in overnight-range filter, which reuses this
same function verbatim), as `raw_block["vol_ratio"].dropna().quantile(
HIGH_VOLUME_TERCILE)` -- a SINGLE threshold computed from the ENTIRE
dev or validation block's own vol_ratio distribution at once. This does
NOT leak across the dev/validation boundary (each block's own quantile
uses only that block's own data) -- the original two-gate statistical
finding is not invalidated by this. But it IS look-ahead relative to any
INDIVIDUAL signal within a block: a January-2020 bar's own "high volume"
classification depends on knowing the full 2020-2022 distribution,
including December 2022 -- information a live trader at that January
2020 moment could not possibly have. A literal live implementation using
this exact threshold convention is not possible; before building any
live decision function, this must be checked, not assumed away, since
RESEARCH_RULES.md Part II Sec II.10 treats no-lookahead as absolute regardless
of instrument or granularity.

**Fix, and what this script tests**: replace the whole-block quantile
with a genuinely causal trailing rolling quantile of vol_ratio (window
options tested: 20, 40, 60 trading days), shifted so only bars strictly
before the current one contribute -- exactly the convention already used
throughout this program for every other "top tercile of a trailing
distribution" construction (e.g. the overnight-range/clustering-ratio
classifiers). If the effect survives under this genuinely causal
threshold, `MNQ_CAA1` is real-time implementable as specified. If it
does not, that is a critical, MNQ_SMBR1-grade finding requiring the same
BLOCKED disclosure treatment (v22.100).

Not a new hypothesis -- a verification/robustness check on an already
-registered, frozen trial (Part I Sec 11's own threshold-artifact-risk
discipline, applied here to the THRESHOLD COMPUTATION METHOD itself
rather than its numeric value, which the 12-cell grid already covered).
No variant budget consumed.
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
    TOLERANCE_FRACTION,
    compute_vol_ratio,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import build_prior_day_levels, to_rth

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
TRADING_DAY_MINUTES = 390
CAUSAL_WINDOWS_DAYS = [20, 40, 60]


def find_absorption_tests_causal(rth: pd.DataFrame, vol_thresh_series: pd.Series) -> pd.DataFrame:
    """Identical event logic to `find_absorption_tests`, except the
    high-volume threshold is a PER-BAR, already-causal series (a trailing
    rolling quantile, shifted) rather than a single whole-block scalar."""
    rth = rth.copy()
    prior_range = rth["prior_day_high"] - rth["prior_day_low"]
    tol = prior_range * TOLERANCE_FRACTION

    highs, lows = rth["high"].to_numpy(), rth["low"].to_numpy()
    phi, plo = rth["prior_day_high"].to_numpy(), rth["prior_day_low"].to_numpy()
    tol_arr = tol.to_numpy()
    vol_ratio = rth["vol_ratio"].to_numpy()
    vol_thresh = vol_thresh_series.to_numpy()
    dates = rth["trade_date"].to_numpy()

    tested_res_today, tested_sup_today = set(), set()
    test_dir = np.zeros(len(rth), dtype=int)

    for i in range(len(rth)):
        if np.isnan(phi[i]) or np.isnan(tol_arr[i]) or np.isnan(vol_ratio[i]) or np.isnan(vol_thresh[i]):
            continue
        if vol_ratio[i] < vol_thresh[i]:
            continue
        d = dates[i]
        if (phi[i] - tol_arr[i]) <= highs[i] < phi[i] and d not in tested_res_today:
            test_dir[i] = 1
            tested_res_today.add(d)
        if plo[i] < lows[i] <= (plo[i] + tol_arr[i]) and d not in tested_sup_today:
            test_dir[i] = -1
            tested_sup_today.add(d)

    rth["test_dir"] = test_dir
    return rth


def run_block(rth_full: pd.DataFrame, window_days: int, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label} -- causal trailing-{window_days}-day vol_ratio threshold\n{'=' * 90}")
    window_min = window_days * TRADING_DAY_MINUTES
    thresh_series = rth_full["vol_ratio"].rolling(window_min, min_periods=window_min).quantile(HIGH_VOLUME_TERCILE).shift(1)

    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    thresh_block = thresh_series.reindex(raw_block.index)
    block = find_absorption_tests_causal(raw_block, thresh_block)
    events = block[block["test_dir"] != 0].copy()
    print(f"  n absorption-test events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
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


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    for window_days in CAUSAL_WINDOWS_DAYS:
        run_block(rth, window_days, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
        run_block(rth, window_days, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nConclusion")
    print("=" * 90)
    print("If results here match the original block-quantile findings in sign/significance across")
    print("window choices, MNQ_CAA1 is genuinely real-time implementable as specified. If not, this")
    print("is a critical finding requiring the same disclosure treatment as MNQ_SMBR1's own (v22.100).")


if __name__ == "__main__":
    main()
