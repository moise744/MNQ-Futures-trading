"""Stage 2 engineering follow-up: a proper, paired significance test on the
VIX-scaled-sizing improvement for Monday-RTH found in
`reports/PHASE6_MONDAY_RTH_VIX_SCALED_SIZING.md`. That report's own
Sharpe/drawdown comparison was an honest, disclosed point-estimate only,
with no formal test -- this closes that named gap.

Correctly treats the two series (original 1x-sized vs. VIX-scaled) as
PAIRED, not independent (same underlying 257 trades, the scaled series is
a deterministic rescaling of the same outcomes) -- `block_bootstrap_difference`
in `engine/features/significance.py` explicitly assumes independent
samples and would be the wrong tool here; instead this reuses
`block_bootstrap_mean` correctly on the PER-TRADE DIFFERENCE series
(paired bootstrap), plus a custom paired-index bootstrap for the Sharpe-
ratio difference specifically (which `block_bootstrap_mean` alone cannot
test, since Sharpe is a ratio of two moments, not a mean).

Not a new Stage 1 hypothesis -- budget-free Stage 2 engineering validation
on already-closed research (RESEARCH_RULES.md 0.14/0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.monday_rth_vix_scaled_sizing_engineering import (
    build_monday_trades, fit_xxxx_frozen_model, prior_vix_close, SAMPLE_START, SAMPLE_END,
    SIZE_MULT_FLOOR, SIZE_MULT_CEIL, DEV_END,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH


def build_paired_series():
    """Reconstructs the exact same trades + sizing as the engineering
    report, returning the two paired per-trade series in chronological
    order."""
    trades = build_monday_trades()
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)
    model = fit_xxxx_frozen_model(vix_bounded, daily_range)
    target_range = daily_range[pd.to_datetime(daily_range.index) <= pd.Timestamp(DEV_END)].mean()

    multipliers = []
    for d in trades["date"]:
        v = prior_vix_close(vix_bounded, d)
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
    """Resample TRADE INDICES (with replacement, i.i.d. -- these are
    weekly, non-overlapping trades with no meaningful serial dependence
    by construction, so block_size=1 is appropriate), recomputing BOTH
    series' own Sharpe ratio from the SAME resampled indices each draw
    (preserving the pairing) -- then reports the bootstrap distribution
    of Sharpe(scaled) - Sharpe(original)."""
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
    """Boundary-case check: a scaled series identical to the original
    (multiplier all 1.0) must show an exact-zero paired difference and an
    exact-zero Sharpe difference, both with p=1.0 (or at least ci
    containing 0 trivially)."""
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

    print("Reconstructing paired trade series (original 1x vs. VIX-scaled sizing)...")
    trades = build_paired_series()
    original = trades["net_pts"].to_numpy()
    scaled = trades["scaled_net_pts"].to_numpy()
    n = len(trades)
    print(f"  n = {n} Monday trades, {SAMPLE_START} -> {SAMPLE_END}")

    print("\n" + "=" * 78)
    print("TEST 1 -- Paired mean-P&L-improvement test (reuses block_bootstrap_mean correctly, PAIRED)")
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
