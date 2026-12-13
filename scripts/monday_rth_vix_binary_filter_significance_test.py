"""Stage 2 engineering follow-up: a proper significance test on the VIX
binary-filter Sharpe improvement found in
`monday_rth_vix_binary_filter_engineering.py` (skip high-VIX Mondays
entirely -- Sharpe roughly doubled vs. baseline in the point-estimate
comparison). That script's own comparison was an honest, disclosed
point-estimate only, with no formal test on whether the Sharpe
improvement is distinguishable from finite-sample noise -- this closes
that gap, matching this project's own established point-estimate-first,
significance-test-second precedent (Monday-RTH's continuous-sizing case).

Correctly handles the fact that "baseline" and "filtered" are NOT two
independent samples, and are NOT simply a deterministic rescaling of the
same paired trades either (as in the continuous-sizing case) -- filtering
changes WHICH trades are in the sample. The correct test: resample the
full (date, net_pts, vix_prior) population with replacement, and for
each bootstrap draw, recompute BOTH the baseline Sharpe (all resampled
trades) and the filtered Sharpe (only the resampled trades passing the
VIX filter) FROM THAT SAME DRAW -- this respects the shared/overlapping
population structure properly, unlike treating them as independent.

Not a new Stage 1 hypothesis -- budget-free Stage 2 engineering validation
on already-closed research (RESEARCH_RULES.md 0.14/0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.monday_rth_vix_binary_filter_engineering import (
    DEV_END, SAMPLE_END, SAMPLE_START, VIX_FIXED_THRESHOLD, build_monday_trades,
    fit_xxxx_frozen_model, prior_vix_close,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH


def build_dataset() -> pd.DataFrame:
    trades = build_monday_trades()
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)
    model = fit_xxxx_frozen_model(vix_bounded, daily_range)

    vix_prior, predicted_ranges = [], []
    for d in trades["date"]:
        v = prior_vix_close(vix_bounded, d)
        vix_prior.append(v)
        if v is None:
            predicted_ranges.append(np.nan)
            continue
        vz = (v - model["mean"]) / model["std"]
        predicted_ranges.append(max(model["intercept"] + model["coef"] * vz, 1.0))
    trades["vix_prior"] = vix_prior
    trades["predicted_range"] = predicted_ranges
    trades = trades.dropna(subset=["vix_prior", "predicted_range"]).reset_index(drop=True)

    dev_preds = trades.loc[pd.to_datetime(trades["date"]) <= pd.Timestamp(DEV_END), "predicted_range"]
    model_threshold = dev_preds.median()
    return trades, model_threshold


def filter_bootstrap(net_pts: np.ndarray, filter_mask: np.ndarray, n_bootstrap: int = 5000, seed: int = 0):
    """Resample the FULL population (all trades, their outcomes AND their
    filter-eligibility tag) with replacement; recompute the baseline
    Sharpe (all resampled trades) and the filtered Sharpe (only resampled
    trades passing the filter) from that SAME draw each time -- reports
    the bootstrap distribution of Sharpe(filtered) - Sharpe(baseline),
    and separately of Total(filtered) - Total(baseline)."""
    n = len(net_pts)
    rng = np.random.default_rng(seed)
    sharpe_diffs = np.empty(n_bootstrap)
    total_diffs = np.empty(n_bootstrap)
    for i in range(n_bootstrap):
        idx = rng.integers(0, n, size=n)
        all_pts = net_pts[idx]
        mask = filter_mask[idx]
        filt_pts = all_pts[mask]

        sharpe_all = all_pts.mean() / all_pts.std() if all_pts.std() > 0 else 0.0
        sharpe_filt = filt_pts.mean() / filt_pts.std() if len(filt_pts) > 1 and filt_pts.std() > 0 else 0.0
        sharpe_diffs[i] = sharpe_filt - sharpe_all
        total_diffs[i] = filt_pts.sum() - all_pts.sum()

    def _summ(x):
        ci_low, ci_high = np.percentile(x, [2.5, 97.5])
        p = min(1.0, 2 * min(float(np.mean(x <= 0)), float(np.mean(x >= 0))))
        return {"point_estimate": float(x.mean()), "ci_low": float(ci_low), "ci_high": float(ci_high), "p_value": p}

    return {"sharpe_diff": _summ(sharpe_diffs), "total_diff": _summ(total_diffs)}


def _self_test():
    # If the filter mask is ALL TRUE (no exclusion at all), the filtered
    # and baseline Sharpe must be identical in every bootstrap draw ->
    # exact-zero difference, p should reflect a degenerate all-zero
    # distribution (p=1.0 by construction of the p-value formula on an
    # all-zero array).
    rng = np.random.default_rng(1)
    x = rng.normal(5, 20, size=60)
    mask_all_true = np.ones(60, dtype=bool)
    result = filter_bootstrap(x, mask_all_true, n_bootstrap=200, seed=1)
    assert abs(result["sharpe_diff"]["point_estimate"]) < 1e-9, result["sharpe_diff"]
    assert abs(result["total_diff"]["point_estimate"]) < 1e-9, result["total_diff"]
    print("Self-tests passed.")


def main():
    _self_test()

    print("Reconstructing Monday-RTH trades with VIX tags...")
    trades, model_threshold = build_dataset()
    net_pts = trades["net_pts"].to_numpy()
    n = len(trades)
    print(f"  n = {n} Monday trades, {SAMPLE_START} -> {SAMPLE_END}")

    for label, mask in [
        (f"Filter 1 -- H_CCC fixed VIX<{VIX_FIXED_THRESHOLD:.0f} threshold",
         (trades["vix_prior"] < VIX_FIXED_THRESHOLD).to_numpy()),
        (f"Filter 2 -- model-based predicted_range < {model_threshold:.2f} (dev median)",
         (trades["predicted_range"] < model_threshold).to_numpy()),
    ]:
        print(f"\n{'='*78}\n{label}\n{'='*78}")
        result = filter_bootstrap(net_pts, mask, n_bootstrap=5000, seed=0)
        sd, td = result["sharpe_diff"], result["total_diff"]
        print(f"  Sharpe(filtered) - Sharpe(baseline): {sd['point_estimate']:+.4f}  "
              f"95% CI=[{sd['ci_low']:+.4f},{sd['ci_high']:+.4f}]  p={sd['p_value']:.4f}  "
              f"significant: {sd['p_value'] < 0.05}")
        print(f"  Total(filtered) - Total(baseline):   {td['point_estimate']:+.2f}pt  "
              f"95% CI=[{td['ci_low']:+.2f},{td['ci_high']:+.2f}]  p={td['p_value']:.4f}  "
              f"significant: {td['p_value'] < 0.05}")

    print("\nHonest summary: exploratory Stage 2 significance checks on an already-disclosed engineering "
          "point-estimate comparison -- not a new Stage 1 hypothesis, no pre-registered decision rule, "
          "reported exactly as they come out.")


if __name__ == "__main__":
    main()
