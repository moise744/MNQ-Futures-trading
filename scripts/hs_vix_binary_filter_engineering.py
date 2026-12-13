"""Stage 2 engineering (RESEARCH_RULES.md 0.14): VIX-conditioned BINARY TRADE
FILTER for the already-validated H_S strategy (ATR-stop variant,
`strategies/H_S_value_area_breakdown_reversion/`).

NOT a new Stage 1 hypothesis -- budget-free.

Mirrors the identical binary-filter methodology just applied to Monday-RTH
(`monday_rth_vix_binary_filter_engineering.py` / `_significance_test.py`),
now applied to H_S for the first time -- H_S has never before been tested
for VIX-regime conditioning of any kind (Monday-RTH's own H_CCC has no
H_S analogue in this project's history). Genuinely different question
from the already-closed CONTINUOUS VIX-scaled-sizing (`hs_vix_scaled_
sizing_engineering.py`, NOT SUPPORTED, Sharpe went DOWN not up) and
VIX-scaled-STOP-WIDTH (`hs_vix_scaled_stop_width_engineering.py`, NOT
SUPPORTED) engineering already closed on H_S -- a binary include/exclude
filter removes trades entirely rather than resizing or re-stopping them,
a materially different mechanism.

Reports both the point-estimate comparison AND the formal bootstrap
significance test together from the start (this project's own established
lesson from the Monday-RTH thread: report both together, honestly, don't
lead with an encouraging point estimate and test it later).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.hs_vix_scaled_sizing_engineering import (
    DEV_END, SAMPLE_END, SAMPLE_START, build_hs_atr_trades, fit_xxxx_frozen_model,
)
from scripts.monday_rth_vix_scaled_sizing_engineering import max_drawdown, prior_vix_close, sharpe
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH

VIX_FIXED_THRESHOLD = 20.0  # matches Monday-RTH's own H_CCC-derived threshold, for cross-strategy comparability


def filter_bootstrap(net_pts: np.ndarray, filter_mask: np.ndarray, n_bootstrap: int = 5000, seed: int = 0):
    """Identical methodology to Monday-RTH's own binary-filter
    significance test (RESEARCH_RULES.md 0.11) -- resample the full population
    with replacement, recompute baseline and filtered Sharpe/total from
    the SAME draw each time."""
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
    rng = np.random.default_rng(1)
    x = rng.normal(5, 20, size=60)
    mask_all_true = np.ones(60, dtype=bool)
    result = filter_bootstrap(x, mask_all_true, n_bootstrap=200, seed=1)
    assert abs(result["sharpe_diff"]["point_estimate"]) < 1e-9, result["sharpe_diff"]
    assert abs(result["total_diff"]["point_estimate"]) < 1e-9, result["total_diff"]

    trades = pd.DataFrame({"vix_prior": [15.0, 19.9, 20.0, 25.0], "net_pts": [1.0, 2.0, 3.0, 4.0]})
    low = trades[trades["vix_prior"] < VIX_FIXED_THRESHOLD]
    assert list(low["net_pts"]) == [1.0, 2.0], low
    print("Self-tests passed.")


def report(label: str, series: pd.Series, full_n: int):
    n = len(series)
    if n < 2:
        print(f"  {label}: too few trades (n={n})")
        return None
    boot = block_bootstrap_mean(series.tolist(), block_size=1, n_bootstrap=5000, seed=0)
    dd = max_drawdown(series.cumsum())
    print(f"  {label}: n={n} ({100*n/full_n:.1f}% of trades)  mean={series.mean():+.3f}pt  "
          f"p={boot.p_value:.4f}  Sharpe={sharpe(series):+.4f}  total={series.sum():+.2f}pt  "
          f"maxDD={dd:.2f}pt  win_rate={100*(series>0).mean():.1f}%")
    return {"n": n, "mean": series.mean(), "sharpe": sharpe(series), "total": series.sum()}


def main():
    _self_test()

    print("Loading H_S ATR-stop trades (corrected construction, unchanged entry/exit/stop logic)...")
    trades = build_hs_atr_trades()
    print(f"  {len(trades)} H_S trades, {SAMPLE_START} -> {SAMPLE_END}  "
          f"(stopped: {100*trades['stopped'].mean():.1f}%)")

    print("Loading VIX data and fitting XXXX's own frozen dev-block regression (consistency check)...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)
    model = fit_xxxx_frozen_model(vix_bounded, daily_range)
    print(f"  intercept={model['intercept']:.4f}  coef={model['coef']:.4f}")

    vix_prior, predicted_ranges = [], []
    for d in trades["entry_date"]:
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
    full_n = len(trades)

    print(f"\n{'='*78}\nBASELINE -- unconditional, take every H_S signal (n={full_n})\n{'='*78}")
    baseline = report("All H_S trades", trades["net_pts"], full_n)

    dev_preds = trades.loc[pd.to_datetime(trades["entry_date"]) <= pd.Timestamp(DEV_END), "predicted_range"]
    model_threshold = dev_preds.median()

    filters = {
        f"H_CCC-style fixed VIX<{VIX_FIXED_THRESHOLD:.0f}": (trades["vix_prior"] < VIX_FIXED_THRESHOLD).to_numpy(),
        f"model-based predicted_range < {model_threshold:.2f} (dev median)":
            (trades["predicted_range"] < model_threshold).to_numpy(),
    }

    print(f"\n{'='*78}\nPOINT-ESTIMATE COMPARISON\n{'='*78}")
    for label, mask in filters.items():
        print(f"\n-- {label} --")
        report("  TRADE (low-VIX/low-predicted-range)", trades.loc[mask, "net_pts"], full_n)
        report("  SKIPPED under this filter", trades.loc[~mask, "net_pts"], full_n)

    print(f"\n{'='*78}\nFORMAL SIGNIFICANCE TEST (population-resample bootstrap, preserves shared structure)\n{'='*78}")
    net_pts = trades["net_pts"].to_numpy()
    for label, mask in filters.items():
        print(f"\n-- {label} --")
        result = filter_bootstrap(net_pts, mask, n_bootstrap=5000, seed=0)
        sd, td = result["sharpe_diff"], result["total_diff"]
        print(f"  Sharpe(filtered) - Sharpe(baseline): {sd['point_estimate']:+.4f}  "
              f"95% CI=[{sd['ci_low']:+.4f},{sd['ci_high']:+.4f}]  p={sd['p_value']:.4f}  "
              f"significant: {sd['p_value'] < 0.05}")
        print(f"  Total(filtered) - Total(baseline):   {td['point_estimate']:+.2f}pt  "
              f"95% CI=[{td['ci_low']:+.2f},{td['ci_high']:+.2f}]  p={td['p_value']:.4f}  "
              f"significant: {td['p_value'] < 0.05}")

    print("\nHonest summary: exploratory Stage 2 engineering + significance check, not a new Stage 1 "
          "hypothesis, no pre-registered decision rule, reported exactly as it comes out -- both the "
          "point estimate and the formal test together, per this project's own established lesson.")


if __name__ == "__main__":
    main()
