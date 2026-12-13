"""Stage 2 engineering (RESEARCH_RULES.md 0.14): VIX-conditioned BINARY TRADE
FILTER for the already-validated Monday-RTH strategy
(`strategies/monday_rth_effect_mnq/`).

NOT a new Stage 1 hypothesis -- budget-free, matching this project's own
established precedent for Stage 2 work on an already-validated mechanism.

Directly motivated by Hypothesis H_CCC (`reports/PHASE5_HYPOTHESIS_CCC_
RESULTS.md`), which found Monday-RTH's own effect concentrates -- though
not decisively -- in low-VIX (<20) conditions (low-VIX: +29.53pt, p=0.0048
SUPPORTED; high-VIX: +16.76pt, p=0.2508 NOT SUPPORTED, wide overlapping
CI). H_CCC only characterized the two subgroups separately -- it never
asked the actionable Stage 2 question this script answers: does actually
SKIPPING high-VIX Mondays (a binary include/exclude filter, changing WHICH
trades are taken, not their size) improve the aggregate strategy's own
risk-adjusted performance, compared to trading every Monday unconditionally?

Genuinely distinct from the already-closed CONTINUOUS VIX-scaled-sizing
engineering (`monday_rth_vix_scaled_sizing_engineering.py`, `_significance_
test.py`) -- that scheme scaled position size continuously and INVERSELY to
predicted volatility (already correctly aligned with H_CCC's own low-vol/
high-edge-quality insight) and still showed no significant Sharpe
improvement (p=0.848). A binary filter removes noisy high-VIX trades
entirely rather than merely downweighting them -- a materially different
mechanism, not previously tested.

Two threshold constructions tested for robustness, disclosed honestly:
(1) H_CCC's own fixed VIX>=20 threshold, for direct comparability; (2) a
data-driven threshold using Hypothesis XXXX's own already-validated,
frozen forward-range regression, split at its own dev-block median
prediction -- a model-based filter, not an arbitrary VIX level.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.monday_rth_vix_scaled_sizing_engineering import (
    DEV_END, SAMPLE_END, SAMPLE_START, build_monday_trades, fit_xxxx_frozen_model,
    max_drawdown, prior_vix_close, sharpe,
)
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH

VIX_FIXED_THRESHOLD = 20.0  # H_CCC's own already-established threshold, reused for direct comparability


def _self_test():
    # A binary filter correctly excludes trades above the threshold and
    # keeps trades at/below it -- the exact H_CCC convention (<20 = low,
    # >=20 = high).
    trades = pd.DataFrame({"vix_prior": [15.0, 19.9, 20.0, 25.0], "net_pts": [1.0, 2.0, 3.0, 4.0]})
    low = trades[trades["vix_prior"] < VIX_FIXED_THRESHOLD]
    assert list(low["net_pts"]) == [1.0, 2.0], low
    high = trades[trades["vix_prior"] >= VIX_FIXED_THRESHOLD]
    assert list(high["net_pts"]) == [3.0, 4.0], high

    # A model-based median split correctly separates below/above-median
    # predicted-range trades.
    preds = pd.Series([10.0, 20.0, 30.0, 40.0])
    med = preds.median()
    assert (preds < med).sum() == 2 and (preds >= med).sum() == 2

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
    return {"n": n, "mean": series.mean(), "p": boot.p_value, "sharpe": sharpe(series),
            "total": series.sum(), "max_dd": dd, "win_rate": (series > 0).mean()}


def main():
    _self_test()

    print("Loading Monday-RTH trades (V3's own frozen entry/exit/stop logic, unchanged)...")
    trades = build_monday_trades()
    print(f"  {len(trades)} Monday trades, {SAMPLE_START} -> {SAMPLE_END}")

    print("Loading VIX data and fitting XXXX's own frozen dev-block regression (consistency check)...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)
    model = fit_xxxx_frozen_model(vix_bounded, daily_range)
    print(f"  intercept={model['intercept']:.4f}  coef={model['coef']:.4f}  "
          f"(XXXX's own published dev-block coefficient: +48.62 -- should match)")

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
    full_n = len(trades)

    print(f"\n{'='*78}\nBASELINE -- unconditional, trade every Monday (n={full_n})\n{'='*78}")
    baseline = report("All Mondays", trades["net_pts"], full_n)

    print(f"\n{'='*78}\nFILTER 1 -- H_CCC's own fixed VIX threshold ({VIX_FIXED_THRESHOLD:.1f})\n{'='*78}")
    low_vix = trades[trades["vix_prior"] < VIX_FIXED_THRESHOLD]["net_pts"]
    high_vix = trades[trades["vix_prior"] >= VIX_FIXED_THRESHOLD]["net_pts"]
    fixed_low = report(f"Low-VIX-only (<{VIX_FIXED_THRESHOLD:.0f}, TRADE)", low_vix, full_n)
    fixed_high = report(f"High-VIX-only (>={VIX_FIXED_THRESHOLD:.0f}, SKIPPED under this filter)", high_vix, full_n)

    print(f"\n{'='*78}\nFILTER 2 -- model-based threshold (XXXX's own predicted_range, dev-block median split)\n{'='*78}")
    dev_preds = trades.loc[pd.to_datetime(trades["date"]) <= pd.Timestamp(DEV_END), "predicted_range"]
    model_threshold = dev_preds.median()
    print(f"  Dev-block median predicted range (the split threshold, frozen from dev data only): "
          f"{model_threshold:.4f}pt")
    low_pred = trades[trades["predicted_range"] < model_threshold]["net_pts"]
    high_pred = trades[trades["predicted_range"] >= model_threshold]["net_pts"]
    model_low = report("Low-predicted-range-only (TRADE)", low_pred, full_n)
    model_high = report("High-predicted-range-only (SKIPPED under this filter)", high_pred, full_n)

    print(f"\n{'='*78}\nSUMMARY -- filtered-strategy Sharpe vs. baseline Sharpe\n{'='*78}")
    print(f"  Baseline (trade every Monday):        Sharpe={baseline['sharpe']:+.4f}  "
          f"total={baseline['total']:+.2f}pt  n={baseline['n']}")
    if fixed_low is not None:
        print(f"  Filter 1 (skip VIX>={VIX_FIXED_THRESHOLD:.0f}):            Sharpe={fixed_low['sharpe']:+.4f}  "
              f"total={fixed_low['total']:+.2f}pt  n={fixed_low['n']}")
    if model_low is not None:
        print(f"  Filter 2 (skip high predicted range): Sharpe={model_low['sharpe']:+.4f}  "
              f"total={model_low['total']:+.2f}pt  n={model_low['n']}")

    print("\nNote: fewer trades means less total compounding opportunity even if per-trade Sharpe improves -- "
          "both 'Sharpe' (per-trade risk-adjusted quality) and 'total pts' (aggregate outcome actually "
          "achieved) are reported explicitly so neither dimension of the tradeoff is hidden.")


if __name__ == "__main__":
    main()
