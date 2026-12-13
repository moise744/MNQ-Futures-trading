"""Stage 2 engineering (RESEARCH_RULES.md 0.14): GEX-conditioned STOP WIDTH for
H_S -- mirrors `hs_vix_scaled_stop_width_engineering.py`'s own exact
methodology, substituting GEX (Hypothesis RRRRRR's own already-validated
predictor) for VIX. Genuinely distinct from every prior H_S sizing/stop
engineering attempt (all VIX-based) -- GEX has never been tried on H_S.

Motivation: GEX is independently-validated as INCREMENTAL over VIX for
forecasting MNQ's own forward RTH range (Hypothesis DDDDD's own joint
model found both terms independently significant net of each other). If
GEX carries genuine forward-looking volatility information beyond what
VIX (already tried on H_S, no benefit found) captures, it is a distinct,
well-motivated candidate to test on H_S's own meaningfully-binding ATR
stop (14-16% hit rate, unlike Monday-RTH's own zero-hit-rate design).

Construction: base stop distance = H_S's own frozen 2.0xATR(14)
(unchanged). GEX stop_multiplier = clip(predicted_range/target_range,
0.25, 4.0) -- widen the stop when GEX predicts elevated range. Stop-hit
determination and P&L are RECOMPUTED from scratch, not rescaled.
Significance-tested from the start (the same paired-bootstrap discipline
established for every prior sizing/stop trial). Budget-free.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_vix_scaled_stop_width_engineering import build_hs_base_profile, compute_trades, max_drawdown, \
    paired_sharpe_bootstrap, STOP_MULT_FLOOR, STOP_MULT_CEIL
from scripts.phase8_hypothesis_s_atr_stop_comparison import ATR_MULTIPLE
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_rrrrrr_gex_forward_range import load_gex

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def fit_gex_range_model(gex_lookup: pd.Series, daily_range: pd.Series):
    """Fits GEX -> forward RTH range on DEV-BLOCK data only, mirroring
    Hypothesis RRRRRR's own already-published dev-block fit."""
    daily_range = daily_range.sort_index()
    daily_range.index = pd.to_datetime(daily_range.index)
    range_dates = daily_range.index.sort_values()
    rows = []
    for t in range_dates:
        gex_dates_before = gex_lookup.index[gex_lookup.index < t]
        if len(gex_dates_before) == 0:
            continue
        gdate = gex_dates_before[-1]
        rows.append({"date": t, "gex": gex_lookup.loc[gdate], "mnq_range": daily_range.loc[t]})
    panel = pd.DataFrame(rows)
    dev = panel[panel["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    mean, std = dev["gex"].mean(), dev["gex"].std()
    x_z = (dev["gex"] - mean) / std
    X = sm.add_constant(pd.DataFrame({"gex_z": x_z}))
    model = sm.OLS(dev["mnq_range"].to_numpy(), X).fit()
    return {"intercept": model.params["const"], "coef": model.params["gex_z"], "mean": mean, "std": std,
            "r_squared": model.rsquared}


def prior_gex(gex_lookup: pd.Series, d: date) -> float | None:
    prior = gex_lookup.index[gex_lookup.index < pd.Timestamp(d)]
    if len(prior) == 0:
        return None
    return float(gex_lookup.loc[prior[-1]])


def _self_test():
    """Boundary check: reuses hs_vix_scaled_stop_width_engineering's own
    already-verified compute_trades()/build_hs_base_profile() -- only the
    NEW prior_gex() lookup needs its own check here: must strictly
    precede the given date, never same-day or later."""
    synth_gex = pd.Series([100.0, 200.0, 300.0],
                           index=pd.to_datetime(["2023-01-02", "2023-01-03", "2023-01-06"]))
    assert prior_gex(synth_gex, date(2023, 1, 9)) == 300.0
    assert prior_gex(synth_gex, date(2023, 1, 6)) == 200.0  # not same-day
    print("Self-tests passed.")


def main():
    _self_test()

    print("\nLoading H_S base profile (signal, ATR, forward path -- stop-independent)...")
    eff = build_hs_base_profile()
    print(f"  {len(eff)} H_S signal days, {SAMPLE_START} -> {SAMPLE_END}")

    print("Loading GEX data...")
    gex_lookup = load_gex()

    print(f"Loading RTH-only 1-minute bars {SAMPLE_START} -> {SAMPLE_END}...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)

    print("Fitting GEX -> forward RTH range regression (DEV BLOCK ONLY, mirroring RRRRRR's own fit)...")
    model = fit_gex_range_model(gex_lookup, daily_range)
    target_range = daily_range[pd.to_datetime(daily_range.index) <= pd.Timestamp(DEV_END)].mean()
    print(f"  intercept={model['intercept']:.4f}  coef={model['coef']:.4f}  R2={model['r_squared']:.4f}  "
          f"target_range={target_range:.4f}")

    print("\nComputing GEX-based predicted range and STOP-WIDTH multiplier per H_S trade...")
    stop_multipliers = []
    for d in eff["entry_date"]:
        g = prior_gex(gex_lookup, d)
        if g is None:
            stop_multipliers.append(1.0)
            continue
        gz = (g - model["mean"]) / model["std"]
        pred = max(model["intercept"] + model["coef"] * gz, 1.0)
        stop_multipliers.append(float(np.clip(pred / target_range, STOP_MULT_FLOOR, STOP_MULT_CEIL)))
    eff["stop_multiplier"] = stop_multipliers
    print(f"  Stop multiplier: mean={eff['stop_multiplier'].mean():.3f}  "
          f"min={eff['stop_multiplier'].min():.3f}  max={eff['stop_multiplier'].max():.3f}")

    base_stop_dist = ATR_MULTIPLE * eff["atr"].to_numpy()
    original_net, original_stopped = compute_trades(eff, base_stop_dist)

    gex_stop_dist = base_stop_dist * eff["stop_multiplier"].to_numpy()
    gex_net, gex_stopped = compute_trades(eff, gex_stop_dist)

    print("\n" + "=" * 78)
    print("COMPARISON: ORIGINAL (fixed 2.0xATR stop) vs. GEX-WIDENED/NARROWED stop -- H_S")
    print("=" * 78)
    print(f"{'Metric':<38}{'Original':>18}{'GEX-adjusted stop':>20}")
    print(f"{'Mean net pts/trade':<38}{original_net.mean():>18.3f}{gex_net.mean():>20.3f}")
    print(f"{'Std net pts/trade':<38}{original_net.std():>18.3f}{gex_net.std():>20.3f}")
    sharpe_o = original_net.mean() / original_net.std()
    sharpe_g = gex_net.mean() / gex_net.std()
    print(f"{'Sharpe (mean/std, per-trade)':<38}{sharpe_o:>18.4f}{sharpe_g:>20.4f}")
    print(f"{'Total net pts':<38}{original_net.sum():>18.2f}{gex_net.sum():>20.2f}")
    orig_dd = max_drawdown(pd.Series(original_net).cumsum())
    gex_dd = max_drawdown(pd.Series(gex_net).cumsum())
    print(f"{'Max drawdown (pts, equity curve)':<38}{orig_dd:>18.2f}{gex_dd:>20.2f}")
    print(f"{'Win rate':<38}{(original_net>0).mean()*100:>17.1f}%{(gex_net>0).mean()*100:>19.1f}%")
    print(f"{'Stopped-out rate':<38}{original_stopped.mean()*100:>17.1f}%{gex_stopped.mean()*100:>19.1f}%")

    print("\n" + "=" * 78)
    print("PAIRED SIGNIFICANCE TESTS")
    print("=" * 78)
    diff_series = (gex_net - original_net).tolist()
    mean_result = block_bootstrap_mean(diff_series, block_size=1, n_bootstrap=5000, seed=0)
    print(f"Paired mean P&L improvement: {mean_result.point_estimate:+.4f} pts, "
          f"95% CI [{mean_result.ci_low:+.4f}, {mean_result.ci_high:+.4f}], p={mean_result.p_value:.4f}, "
          f"significant={mean_result.significant_at_05}")
    sharpe_result = paired_sharpe_bootstrap(original_net, gex_net, n_bootstrap=5000, seed=0)
    print(f"Paired Sharpe-ratio difference: {sharpe_result['point_estimate']:+.4f}, "
          f"95% CI [{sharpe_result['ci_low']:+.4f}, {sharpe_result['ci_high']:+.4f}], "
          f"p={sharpe_result['p_value']:.4f}, significant={sharpe_result['p_value'] < 0.05}")


if __name__ == "__main__":
    main()
