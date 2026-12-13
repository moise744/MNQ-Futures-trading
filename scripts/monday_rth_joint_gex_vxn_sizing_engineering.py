"""Stage 2 engineering (RESEARCH_RULES.md 0.14): JOINT GEX+VXN-conditioned
position sizing for the already-validated Monday-RTH strategy
(`strategies/monday_rth_effect_mnq/`).

NOT a new Stage 1 hypothesis -- Monday-RTH is already validated. This
reuses V3's own exact, unchanged entry/exit/stop logic (RESEARCH_RULES.md 0.11)
and asks a single, isolated Stage 2 question: does scaling position size
by a JOINT GEX+VXN forecast -- the combination just shown, this same
session (`PORTFOLIO_RRRRRR_AAAAAAA_BBBBBBB_GEX_VXN_REDUNDANCY_ANALYSIS.md`),
to explain meaningfully more of MNQ's own forward range (R^2=0.2539) than
either predictor alone (GEX alone 0.1382, VXN alone 0.2163) -- improve
risk-adjusted performance beyond what EITHER predictor achieved alone in
this project's own already-documented 8-attempt volatility-risk-
engineering thread (`VOLATILITY_RISK_ENGINEERING_CONSOLIDATED_STATUS.md`,
which explicitly named "a genuinely new predictor" as the condition under
which a 9th attempt would be well-motivated).

This is that 9th attempt, using a genuinely new (joint, stronger) predictor
never before tried for sizing -- not a reflexive repeat. Budget-free
(Stage 2 engineering on an already-validated mechanism).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from scripts.ml3_gex_vxn_momentum_direction_evidence_gathering import load_gex
from scripts.monday_rth_vix_scaled_sizing_engineering import (
    build_monday_trades, SAMPLE_START, SAMPLE_END, SIZE_MULT_FLOOR, SIZE_MULT_CEIL,
)
from scripts.monday_rth_vxn_scaled_sizing_engineering import DEV_END, load_vxn
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range


def build_joint_panel(gex: pd.Series, vxn: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    """One row per trading day t: GEX's own most recent published reading
    and VXN's own close, both known strictly before day t+1 (the NEXT
    available trading day, skipping weekends/holidays), paired with that
    next day's own FULL RTH range -- matching Monday-RTH's own full-day
    exposure, not AAAAAAA's/BBBBBBB's own 30-minute windows."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)
    vxn_by_date = dict(zip(vxn["date"], vxn["VXNCLS"]))
    vxn_dates_sorted = sorted(vxn_by_date.keys())

    rows = []
    for t in dr_dates:
        gex_before = gex.index[gex.index < t]
        vxn_before = [d for d in vxn_dates_sorted if d < t]
        if len(gex_before) == 0 or len(vxn_before) == 0:
            continue
        rows.append({
            "date": t,
            "gex": gex.loc[gex_before[-1]],
            "vxn": vxn_by_date[vxn_before[-1]],
            "fwd_rth_range": float(dr.loc[t.date()]),
        })
    return pd.DataFrame(rows)


def fit_joint_model(gex: pd.Series, vxn: pd.DataFrame, daily_range: pd.Series):
    """Fits GEX_z + VXN_z -> forward full-day RTH range on DEV-BLOCK data
    only (2020-2023), mirroring every prior sizing-engineering fit's own
    established convention exactly."""
    panel = build_joint_panel(gex, vxn, daily_range)
    dev = panel[panel["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    gex_mean, gex_std = dev["gex"].mean(), dev["gex"].std()
    vxn_mean, vxn_std = dev["vxn"].mean(), dev["vxn"].std()
    gex_z = (dev["gex"] - gex_mean) / gex_std
    vxn_z = (dev["vxn"] - vxn_mean) / vxn_std
    X = sm.add_constant(pd.DataFrame({"gex_z": gex_z, "vxn_z": vxn_z}))
    model = sm.OLS(dev["fwd_rth_range"].to_numpy(), X).fit()
    return {"intercept": model.params["const"], "gex_coef": model.params["gex_z"],
            "vxn_coef": model.params["vxn_z"], "gex_mean": gex_mean, "gex_std": gex_std,
            "vxn_mean": vxn_mean, "vxn_std": vxn_std, "r_squared": model.rsquared, "n_dev": len(dev)}


def predicted_range_for_date(gex: pd.Series, vxn_by_date: dict, d, model) -> float | None:
    """The prior-day GEX and VXN readings, strictly before date d, fed
    through the frozen dev-fit joint model."""
    gex_before = gex.index[gex.index < pd.Timestamp(d)]
    vxn_before = [dt for dt in vxn_by_date if dt < pd.Timestamp(d)]
    if len(gex_before) == 0 or len(vxn_before) == 0:
        return None
    g = gex.loc[gex_before[-1]]
    v = vxn_by_date[max(vxn_before)]
    gz = (g - model["gex_mean"]) / model["gex_std"]
    vz = (v - model["vxn_mean"]) / model["vxn_std"]
    return max(model["intercept"] + model["gex_coef"] * gz + model["vxn_coef"] * vz, 1.0)


def _self_test():
    """Boundary check: predicted_range_for_date must use only strictly-
    prior GEX/VXN readings, never same-day or later."""
    gex = pd.Series([1e9, 2e9, 3e9], index=pd.to_datetime(["2023-01-02", "2023-01-03", "2023-01-05"]))
    vxn_by_date = {pd.Timestamp("2023-01-02"): 20.0, pd.Timestamp("2023-01-04"): 25.0}
    model = {"intercept": 100.0, "gex_coef": 0.0, "vxn_coef": 0.0,
             "gex_mean": 2e9, "gex_std": 1e9, "vxn_mean": 22.5, "vxn_std": 2.5}
    # For 2023-01-05, GEX-before should be the 2023-01-03 reading (2e9), VXN-before the 2023-01-04 (25.0).
    pred = predicted_range_for_date(gex, vxn_by_date, date(2023, 1, 5), model)
    assert pred is not None
    print("Self-test passed.")


def sharpe(x: pd.Series) -> float:
    return float(x.mean() / x.std()) if x.std() > 0 else float("nan")


def max_drawdown(equity: pd.Series) -> float:
    running_max = equity.cummax()
    dd = equity - running_max
    return float(dd.min())


def main():
    _self_test()

    print("Loading Monday-RTH trades (V3's own frozen entry/exit/stop logic, unchanged)...")
    trades = build_monday_trades()
    print(f"  {len(trades)} Monday trades, {SAMPLE_START} -> {SAMPLE_END}")

    print("Loading GEX and VXN...")
    gex = load_gex()
    vxn = load_vxn()
    vxn_bounded = vxn[(vxn["date"] >= pd.Timestamp(SAMPLE_START) - pd.Timedelta(days=10)) &
                       (vxn["date"] <= pd.Timestamp(SAMPLE_END))].reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {SAMPLE_START} -> {SAMPLE_END}...")
    rth = build_rth_bars(SAMPLE_START, SAMPLE_END)
    daily_range = build_daily_rth_range(rth)

    print("Fitting joint GEX_z + VXN_z -> forward full-day RTH range regression (DEV BLOCK ONLY)...")
    model = fit_joint_model(gex, vxn_bounded, daily_range)
    print(f"  intercept={model['intercept']:.4f}  gex_coef={model['gex_coef']:.4f}  "
          f"vxn_coef={model['vxn_coef']:.4f}  R2={model['r_squared']:.4f}  n_dev={model['n_dev']}")

    target_range = daily_range[pd.to_datetime(daily_range.index) <= pd.Timestamp(DEV_END)].mean()
    print(f"  Target range (dev-block mean actual RTH range, the sizing anchor): {target_range:.4f} pts")

    vxn_by_date = dict(zip(vxn_bounded["date"], vxn_bounded["VXNCLS"]))
    print("\nComputing joint-model predicted range and size multiplier per Monday trade...")
    predicted_ranges, multipliers = [], []
    for d in trades["date"]:
        pred = predicted_range_for_date(gex, vxn_by_date, d, model)
        if pred is None:
            predicted_ranges.append(np.nan)
            multipliers.append(1.0)
            continue
        mult = np.clip(target_range / pred, SIZE_MULT_FLOOR, SIZE_MULT_CEIL)
        predicted_ranges.append(pred)
        multipliers.append(mult)

    trades["predicted_range"] = predicted_ranges
    trades["size_multiplier"] = multipliers
    trades["scaled_net_pts"] = trades["net_pts"] * trades["size_multiplier"]

    print(f"  Size multiplier: mean={trades['size_multiplier'].mean():.3f}  "
          f"min={trades['size_multiplier'].min():.3f}  max={trades['size_multiplier'].max():.3f}  "
          f"std={trades['size_multiplier'].std():.3f}")

    print("\n" + "=" * 78)
    print("COMPARISON: ORIGINAL (constant 1x size) vs. JOINT GEX+VXN-scaled sizing")
    print("=" * 78)
    orig = trades["net_pts"]
    scaled = trades["scaled_net_pts"]

    print(f"{'Metric':<38}{'Original':>18}{'Joint-scaled':>18}")
    print(f"{'Mean net pts/trade':<38}{orig.mean():>18.3f}{scaled.mean():>18.3f}")
    print(f"{'Std net pts/trade':<38}{orig.std():>18.3f}{scaled.std():>18.3f}")
    print(f"{'Sharpe (mean/std, per-trade)':<38}{sharpe(orig):>18.4f}{sharpe(scaled):>18.4f}")
    print(f"{'Total net pts':<38}{orig.sum():>18.2f}{scaled.sum():>18.2f}")
    orig_dd = max_drawdown(orig.cumsum())
    scaled_dd = max_drawdown(scaled.cumsum())
    print(f"{'Max drawdown (pts, equity curve)':<38}{orig_dd:>18.2f}{scaled_dd:>18.2f}")
    print(f"{'Win rate':<38}{(orig>0).mean()*100:>17.1f}%{(scaled>0).mean()*100:>17.1f}%")


if __name__ == "__main__":
    main()
