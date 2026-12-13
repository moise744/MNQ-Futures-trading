"""Phase 5 -- Hypothesis DDDDD: a joint (multivariate) regression
combining Hypothesis XXXX's own validated predictor (VIX level) and
Hypothesis CCCCC's own validated predictor (XAU/USD's own realized
range) -- tests whether gold's own realized volatility carries
independent forward-MNQ-volatility information beyond VIX. Reuses both
prior trials' own already-verified helpers (RESEARCH_RULES.md 0.11). Implements
EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_DDDDD_PREREGISTRATION.md`. Nothing here may be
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
from scripts.phase5_hypothesis_ccccc_gold_range_mnq_range import build_gold_daily_range

RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def build_panel(mnq_daily_range: pd.Series, vix: pd.DataFrame, gold_daily_range: pd.Series) -> pd.DataFrame:
    """One row per MNQ trading day D: VIX close and gold range as of the
    last available prior reading before D, MNQ's own RTH range ON day D
    itself as the outcome."""
    mnq_dr = mnq_daily_range.sort_index()
    vix_sorted = vix.sort_values("observation_date").reset_index(drop=True)
    vix_dates = vix_sorted["observation_date"]
    gold_sorted = gold_daily_range.sort_index()
    gold_dates = pd.to_datetime(pd.Series(gold_sorted.index))

    rows = []
    for D, mnq_range in mnq_dr.items():
        D_ts = pd.Timestamp(D)

        prior_vix = vix_sorted[vix_dates < D_ts]
        if len(prior_vix) == 0:
            continue
        vix_val = float(prior_vix.iloc[-1]["VIXCLS"])

        prior_gold = gold_sorted[gold_dates.to_numpy() < D_ts.to_numpy()]
        if len(prior_gold) == 0:
            continue
        gold_val = float(prior_gold.iloc[-1])

        rows.append({"mnq_date": D, "vix_close": vix_val, "gold_range": gold_val, "rth_range": float(mnq_range)})
    return pd.DataFrame(rows)


def run_joint_regression(panel: pd.DataFrame, vix_mean: float, vix_std: float,
                          gold_mean: float, gold_std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    vix_z = zscore(panel["vix_close"], vix_mean, vix_std)
    gold_z = zscore(panel["gold_range"], gold_mean, gold_std)
    y = panel["rth_range"].to_numpy()

    X = sm.add_constant(pd.DataFrame({"vix_close_z": vix_z, "gold_range_z": gold_z}))
    model = sm.OLS(y, X).fit()

    vix_coef, vix_p = model.params["vix_close_z"], model.pvalues["vix_close_z"]
    gold_coef, gold_p = model.params["gold_range_z"], model.pvalues["gold_range_z"]

    print(f"  vix_close_z coefficient: {vix_coef:+.4f}  p={vix_p:.4f}")
    print(f"  gold_range_z coefficient: {gold_coef:+.4f}  p={gold_p:.4f}")
    print(f"  R-squared: {model.rsquared:.4f}")

    gate_pass = (gold_coef > 0) and (gold_p < 0.05)
    print(f"  Gate (gold coef positive AND p<0.05, net of VIX): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "vix_coef": vix_coef, "vix_p": vix_p,
            "gold_coef": gold_coef, "gold_p": gold_p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: predictors must be strictly PRIOR to
    the target day D (never same-day, never look ahead), and each must
    correctly pick the most recent available reading before a gap."""
    mnq_dr = pd.Series({date(2023, 1, 6): 50.0})  # a single MNQ Friday
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-03"), pd.Timestamp("2023-01-05")],
        "VIXCLS": [20.0, 21.0],
    })
    synth_gold = pd.Series({date(2023, 1, 4): 5.0, date(2023, 1, 5): 6.0})
    panel = build_panel(mnq_dr, synth_vix, synth_gold)
    assert len(panel) == 1
    row = panel.iloc[0]
    assert row["vix_close"] == 21.0  # the 1/5 print, most recent strictly before 1/6
    assert row["gold_range"] == 6.0  # the 1/5 gold range, most recent strictly before 1/6
    assert row["rth_range"] == 50.0
    print("Self-tests passed.")


def main():
    _self_test()

    print(f"Loading RTH-only MNQ 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    mnq_daily_range = build_daily_rth_range(rth)

    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix_bounded = vix[(vix["observation_date"] >= pd.Timestamp(RTH_START) - pd.Timedelta(days=10)) &
                       (vix["observation_date"] <= pd.Timestamp(RTH_END))].reset_index(drop=True)

    print(f"Loading XAU/USD 1-minute data {RTH_START} -> {RTH_END} and computing daily range...")
    gold_daily_range = build_gold_daily_range(RTH_START, RTH_END)

    print("Building panel...")
    panel = build_panel(mnq_daily_range, vix_bounded, gold_daily_range)
    panel["mnq_date"] = pd.to_datetime(panel["mnq_date"])
    dev_panel = panel[panel["mnq_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["mnq_date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable observations: {len(panel)} (dev={len(dev_panel)}, validation={len(valid_panel)})")

    vix_mean, vix_std = dev_panel["vix_close"].mean(), dev_panel["vix_close"].std()
    gold_mean, gold_std = dev_panel["gold_range"].mean(), dev_panel["gold_range"].std()

    dev_result = run_joint_regression(dev_panel, vix_mean, vix_std, gold_mean, gold_std, "GATE 1 -- DEV BLOCK")

    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, gold coef positive AND p<0.05 net of VIX): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_joint_regression(valid_panel, vix_mean, vix_std, gold_mean, gold_std,
                                             "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, gold coef positive AND p<0.05 net of VIX): "
              f"{'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["resid_series"] if valid_result is not None
                      else (dev_result["resid_series"] if dev_result is not None else [0.0, 0.0, 0.0]))
    n_bets = len(dev_panel) if not gate1_pass else len(dev_panel) + len(valid_panel)

    trial = log_trial(
        hypothesis_id="H_DDDDD_vix_gold_joint_model_mnq",
        description="Joint (multivariate) regression combining Hypothesis XXXX's own validated predictor "
                    "(VIX level) and Hypothesis CCCCC's own validated predictor (XAU/USD's own realized "
                    "range) -- tests whether gold's own realized volatility carries independent "
                    "forward-MNQ-volatility information beyond VIX. Twenty-second hypothesis under the MNQ "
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
