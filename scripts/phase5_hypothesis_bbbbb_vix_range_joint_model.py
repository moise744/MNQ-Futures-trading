"""Phase 5 -- Hypothesis BBBBB: a joint (multivariate) regression combining
Hypothesis XXXX's own validated predictor (VIX level) and Hypothesis
AAAAA's own validated predictor (MNQ's own trailing RTH range) -- tests
whether VIX carries independent forward-volatility information for MNQ
beyond what MNQ's own already-known recent range already reveals. Reuses
both prior trials' own already-verified helpers (RESEARCH_RULES.md 0.11).
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_BBBBB_PREREGISTRATION.md`. Nothing here may be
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
    """One row per VIX observation day t: VIX close, MNQ's own trailing
    RTH range on day t (if available -- t must itself be an MNQ trading
    day), MNQ's own RTH range on the NEXT available trading day."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)

    rows = []
    for _, row in vix.iterrows():
        vix_date = row["observation_date"]
        vix_date_only = vix_date.date() if hasattr(vix_date, "date") else vix_date
        if vix_date_only not in dr.index:
            continue  # day t itself must be a valid MNQ RTH trading day
        trailing_range = float(dr.loc[vix_date_only])

        later = dr_dates[dr_dates > pd.Timestamp(vix_date)]
        if len(later) == 0:
            continue
        next_day = later[0]

        rows.append({
            "vix_date": vix_date,
            "vix_close": row["VIXCLS"],
            "trailing_rth_range": trailing_range,
            "fwd_rth_range": float(dr.loc[next_day.date()]),
        })
    return pd.DataFrame(rows)


def run_joint_regression(panel: pd.DataFrame, vix_mean: float, vix_std: float,
                          range_mean: float, range_std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    vix_z = zscore(panel["vix_close"], vix_mean, vix_std)
    range_z = zscore(panel["trailing_rth_range"], range_mean, range_std)
    y = panel["fwd_rth_range"].to_numpy()

    X = sm.add_constant(pd.DataFrame({"vix_close_z": vix_z, "trailing_rth_range_z": range_z}))
    model = sm.OLS(y, X).fit()

    vix_coef = model.params["vix_close_z"]
    vix_p = model.pvalues["vix_close_z"]
    range_coef = model.params["trailing_rth_range_z"]
    range_p = model.pvalues["trailing_rth_range_z"]

    print(f"  vix_close_z coefficient: {vix_coef:+.4f}  p={vix_p:.4f}")
    print(f"  trailing_rth_range_z coefficient: {range_coef:+.4f}  p={range_p:.4f}")
    print(f"  R-squared: {model.rsquared:.4f}")

    gate_pass = (vix_coef > 0) and (vix_p < 0.05)
    print(f"  Gate (VIX coef positive AND p<0.05, net of trailing range): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "vix_coef": vix_coef, "vix_p": vix_p,
            "range_coef": range_coef, "range_p": range_p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: a day t with no valid MNQ trading day
    (e.g. a weekend VIX row, which shouldn't occur in real data but is a
    safety check) must be correctly excluded, and next-day lookup must
    still skip gaps correctly."""
    dr = pd.Series({date(2023, 1, 2): 100.0, date(2023, 1, 3): 110.0, date(2023, 1, 6): 120.0})
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-02"), pd.Timestamp("2023-01-04")],  # 1/4 not an MNQ day
        "VIXCLS": [20.0, 21.0],
    })
    panel = build_panel(synth_vix, dr)
    assert len(panel) == 1, len(panel)  # only 1/2 has a valid trailing_rth_range
    row = panel.iloc[0]
    assert row["trailing_rth_range"] == 100.0
    assert row["fwd_rth_range"] == 110.0
    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix = vix[(vix["observation_date"] >= pd.Timestamp(RTH_START)) &
              (vix["observation_date"] <= pd.Timestamp(RTH_END))].reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    daily_range = build_daily_rth_range(rth)

    print("Building panel...")
    panel = build_panel(vix, daily_range)
    panel["vix_date"] = pd.to_datetime(panel["vix_date"])
    dev_panel = panel[panel["vix_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["vix_date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable observations: {len(panel)} (dev={len(dev_panel)}, validation={len(valid_panel)})")

    vix_mean, vix_std = dev_panel["vix_close"].mean(), dev_panel["vix_close"].std()
    range_mean, range_std = dev_panel["trailing_rth_range"].mean(), dev_panel["trailing_rth_range"].std()

    dev_result = run_joint_regression(dev_panel, vix_mean, vix_std, range_mean, range_std, "GATE 1 -- DEV BLOCK")

    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, VIX coef positive AND p<0.05 net of trailing range): "
          f"{'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_joint_regression(valid_panel, vix_mean, vix_std, range_mean, range_std,
                                             "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, VIX coef positive AND p<0.05 net of trailing range): "
              f"{'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["resid_series"] if valid_result is not None
                      else (dev_result["resid_series"] if dev_result is not None else [0.0, 0.0, 0.0]))
    n_bets = len(dev_panel) if not gate1_pass else len(dev_panel) + len(valid_panel)

    trial = log_trial(
        hypothesis_id="H_BBBBB_vix_range_joint_model_mnq",
        description="Joint (multivariate) regression combining Hypothesis XXXX's own validated predictor "
                    "(VIX level) and Hypothesis AAAAA's own validated predictor (MNQ's own trailing RTH "
                    "range) -- tests whether VIX carries independent forward-volatility information beyond "
                    "MNQ's own already-known volatility persistence. Twentieth hypothesis under the MNQ "
                    "Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25).",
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
