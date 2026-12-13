"""Stage 2 engineering follow-up: a proper, paired significance test on the
VXN-scaled-sizing improvement for Monday-RTH found in
`monday_rth_vxn_scaled_sizing_engineering.py`. Mirrors
`monday_rth_vix_sizing_significance_test.py`'s own exact methodology
(paired bootstrap on the per-trade difference series, plus a custom
paired-index bootstrap for the Sharpe-ratio difference) -- not a new
Stage 1 hypothesis, budget-free Stage 2 engineering validation.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.monday_rth_vxn_scaled_sizing_engineering import (
    build_monday_trades, fit_vxn_range_model, prior_vxn_close, load_vxn,
    SAMPLE_START, SAMPLE_END, SIZE_MULT_FLOOR, SIZE_MULT_CEIL, DEV_END,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range


def build_paired_series():
    trades = build_monday_trades()
    vxn = load_vxn()
    vxn_bounded = vxn[(vxn["date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vxn["date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)
    model = fit_vxn_range_model(vxn_bounded, daily_range)
    target_range = daily_range[pd.to_datetime(daily_range.index) <= pd.Timestamp(DEV_END)].mean()

    multipliers = []
    for d in trades["date"]:
        v = prior_vxn_close(vxn_bounded, d)
        if v is None:
            multipliers.append(1.0)
            continue
        vz = (v - model["mean"]) / model["std"]
        pred = max(model["intercept"] + model["coef"] * vz, 1.0)
        multipliers.append(float(np.clip(target_range / pred, SIZE_MULT_FLOOR, SIZE_MULT_CEIL)))

    trades["size_multiplier"] = multipliers
    trades["scaled_net_pts"] = trades["net_pts"] * trades["size_multiplier"]
    return trades


def paired_sharpe_bootstrap(original: np.ndarray, scaled: np.ndarray, n_bootstrap: int = 5000, seed: int = 0):
    n = len(original)
    rng = np.random.default_rng(seed)
    diffs = np.empty(n_bootstrap)
    for i in range(n_bootstrap):
        idx = rng.integers(0, n, size=n)
        o, s = original[idx], scaled[idx]
        sharpe_o = o.mean() / o.std() if o.std() > 0 else 0.0
        sharpe_s = s.mean() / s.std() if s.std() > 0 else 0.0
        diffs[i] = sharpe_s - sharpe_o
    ci_low, ci_high = np.percentile(diffs, [2.5, 97.5])
    p_value = min(1.0, 2 * min(float(np.mean(diffs <= 0)), float(np.mean(diffs >= 0))))
    return {"point_estimate": float(diffs.mean()), "ci_low": float(ci_low), "ci_high": float(ci_high),
            "p_value": p_value, "n_bootstrap": n_bootstrap}


def _self_test():
    rng = np.random.default_rng(1)
    x = rng.normal(5, 20, size=50)
    result = paired_sharpe_bootstrap(x, x.copy(), n_bootstrap=200, seed=1)
    assert abs(result["point_estimate"]) < 1e-9, result["point_estimate"]
    diff_series = (x - x).tolist()
    mean_test = block_bootstrap_mean(diff_series, block_size=1, n_bootstrap=200, seed=1)
    assert mean_test.point_estimate == 0.0
    print("Self-tests passed.")


def main():
    _self_test()

    print("Reconstructing paired trade series (original 1x vs. VXN-scaled sizing)...")
    trades = build_paired_series()
    original = trades["net_pts"].to_numpy()
    scaled = trades["scaled_net_pts"].to_numpy()
    n = len(trades)
    print(f"  n = {n} Monday trades, {SAMPLE_START} -> {SAMPLE_END}")

    print("\n" + "=" * 78)
    print("TEST 1 -- Paired mean-P&L-improvement test (PAIRED, block_bootstrap_mean on the difference)")
    print("=" * 78)
    diff_series = (scaled - original).tolist()
    mean_result = block_bootstrap_mean(diff_series, block_size=1, n_bootstrap=5000, seed=0)
    print(f"  Mean per-trade improvement (scaled - original): {mean_result.point_estimate:+.4f} pts")
    print(f"  95% CI: [{mean_result.ci_low:+.4f}, {mean_result.ci_high:+.4f}]")
    print(f"  Two-sided p-value: {mean_result.p_value:.4f}")
    print(f"  Significant at 0.05: {mean_result.significant_at_05}")

    print("\n" + "=" * 78)
    print("TEST 2 -- Paired Sharpe-ratio-difference bootstrap (custom, preserves pairing)")
    print("=" * 78)
    sharpe_result = paired_sharpe_bootstrap(original, scaled, n_bootstrap=5000, seed=0)
    print(f"  Mean Sharpe(scaled) - Sharpe(original) across bootstrap draws: "
          f"{sharpe_result['point_estimate']:+.4f}")
    print(f"  95% CI: [{sharpe_result['ci_low']:+.4f}, {sharpe_result['ci_high']:+.4f}]")
    print(f"  Two-sided p-value: {sharpe_result['p_value']:.4f}")
    print(f"  Significant at 0.05: {sharpe_result['p_value'] < 0.05}")

    print("\n" + "=" * 78)
    print("HONEST SUMMARY")
    print("=" * 78)
    print("Both tests are exploratory Stage 2 significance checks on an already-closed engineering")
    print("comparison -- not a new Stage 1 hypothesis, no pre-registered decision rule, reported exactly")
    print("as they come out.")


if __name__ == "__main__":
    main()
