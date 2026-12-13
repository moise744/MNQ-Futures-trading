"""Phase 5 -- Hypothesis EEEEE: a joint regression combining VIX's own
LEVEL (Hypothesis XXXX's already-validated predictor) and VIX's own
day-over-day CHANGE -- tests whether the rate-of-change/momentum
component of implied volatility carries independent forward-range
information beyond the absolute level alone. Genuinely distinct from
every prior VIX trial this session (H_XXXX: level only; H_III: an acute
SPIKE predicting next-day RETURN reversal, a different outcome variable
entirely). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_EEEEE_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import statsmodels.api as sm

from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore

RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def build_panel(vix: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    """One row per VIX observation day t (with a valid t-1 for the change
    computation): VIX level, VIX change (t vs t-1), MNQ RTH range on the
    NEXT available MNQ trading day after t."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)
    vix_sorted = vix.sort_values("observation_date").reset_index(drop=True)

    rows = []
    for i in range(1, len(vix_sorted)):
        vix_date = vix_sorted.loc[i, "observation_date"]
        vix_close = vix_sorted.loc[i, "VIXCLS"]
        vix_change = vix_close - vix_sorted.loc[i - 1, "VIXCLS"]

        later = dr_dates[dr_dates > pd.Timestamp(vix_date)]
        if len(later) == 0:
            continue
        next_day = later[0]

        rows.append({
            "vix_date": vix_date,
            "vix_close": vix_close,
            "vix_change": vix_change,
            "fwd_rth_range": float(dr.loc[next_day.date()]),
        })
    return pd.DataFrame(rows)


def run_joint_regression(panel: pd.DataFrame, level_mean: float, level_std: float,
                          change_mean: float, change_std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    level_z = zscore(panel["vix_close"], level_mean, level_std)
    change_z = zscore(panel["vix_change"], change_mean, change_std)
    y = panel["fwd_rth_range"].to_numpy()

    X = sm.add_constant(pd.DataFrame({"vix_close_z": level_z, "vix_change_z": change_z}))
    model = sm.OLS(y, X).fit()

    level_coef, level_p = model.params["vix_close_z"], model.pvalues["vix_close_z"]
    change_coef, change_p = model.params["vix_change_z"], model.pvalues["vix_change_z"]

    print(f"  vix_close_z (level) coefficient: {level_coef:+.4f}  p={level_p:.4f}")
    print(f"  vix_change_z coefficient: {change_coef:+.4f}  p={change_p:.4f}")
    print(f"  R-squared: {model.rsquared:.4f}")

    gate_pass = (change_coef > 0) and (change_p < 0.05)
    print(f"  Gate (change coef positive AND p<0.05, net of level): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "level_coef": level_coef, "level_p": level_p,
            "change_coef": change_coef, "change_p": change_p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: vix_change must be computed as t minus
    t-1 (not t-1 minus t, and not some other window), and the
    next-available-day lookup must correctly skip gaps."""
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-02"), pd.Timestamp("2023-01-03"),
                              pd.Timestamp("2023-01-04")],
        "VIXCLS": [20.0, 25.0, 22.0],  # day2: +5.0 change; day3: -3.0 change
    })
    dr = pd.Series({date(2023, 1, 3): 100.0, date(2023, 1, 4): 110.0, date(2023, 1, 5): 120.0})
    panel = build_panel(synth_vix, dr)
    row0 = panel[panel["vix_date"] == pd.Timestamp("2023-01-03")].iloc[0]
    assert abs(row0["vix_change"] - 5.0) < 1e-9, row0["vix_change"]
    assert row0["fwd_rth_range"] == 110.0
    row1 = panel[panel["vix_date"] == pd.Timestamp("2023-01-04")].iloc[0]
    assert abs(row1["vix_change"] - (-3.0)) < 1e-9, row1["vix_change"]
    assert row1["fwd_rth_range"] == 120.0
    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix = vix[(vix["observation_date"] >= pd.Timestamp(RTH_START) - pd.Timedelta(days=10)) &
              (vix["observation_date"] <= pd.Timestamp(RTH_END))].reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    daily_range = build_daily_rth_range(rth)

    print("Building panel...")
    panel = build_panel(vix, daily_range)
    panel = panel[panel["vix_date"] >= pd.Timestamp(RTH_START)].reset_index(drop=True)
    panel["vix_date"] = pd.to_datetime(panel["vix_date"])
    dev_panel = panel[panel["vix_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["vix_date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable observations: {len(panel)} (dev={len(dev_panel)}, validation={len(valid_panel)})")

    level_mean, level_std = dev_panel["vix_close"].mean(), dev_panel["vix_close"].std()
    change_mean, change_std = dev_panel["vix_change"].mean(), dev_panel["vix_change"].std()

    dev_result = run_joint_regression(dev_panel, level_mean, level_std, change_mean, change_std,
                                       "GATE 1 -- DEV BLOCK")

    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, change coef positive AND p<0.05 net of level): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_joint_regression(valid_panel, level_mean, level_std, change_mean, change_std,
                                             "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, change coef positive AND p<0.05 net of level): "
              f"{'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["resid_series"] if valid_result is not None
                      else (dev_result["resid_series"] if dev_result is not None else [0.0, 0.0, 0.0]))
    n_bets = len(dev_panel) if not gate1_pass else len(dev_panel) + len(valid_panel)

    trial = log_trial(
        hypothesis_id="H_EEEEE_vix_change_joint_model_mnq",
        description="Joint regression combining VIX's own LEVEL (Hypothesis XXXX's already-validated "
                    "predictor) and VIX's own day-over-day CHANGE -- tests whether the rate-of-change/"
                    "momentum component of implied volatility carries independent forward-range "
                    "information beyond the absolute level alone. Twenty-third and final planned hypothesis "
                    "this session under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25).",
        parameters={"dev_end": str(DEV_END)},
        fold_or_split="dev_2020_2023_then_validation_2024_daily",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="daily_ols_residual",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
