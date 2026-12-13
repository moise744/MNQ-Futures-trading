"""Phase 5 -- Hypothesis TTTTT: rolling-baseline-normalized joint VIX +
opening-range model on MNQ -- a targeted fix for the calibration failure
diagnosed in the naive absolute-value joint model (RESEARCH_RULES.md v17.329).
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_TTTTT_PREREGISTRATION.md`. Nothing here may be
adjusted based on the validation-block result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import statsmodels.api as sm

from engine.variant_budget import log_trial
from scripts.intraday_early_range_persistence_evidence_gathering import build_panel as build_opening_panel
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
ROLLING_WINDOW = 20
ALPHA = 0.05
NAIVE_JOINT_OOS_R2 = 0.0315  # already-established benchmark this hypothesis must beat (RESEARCH_RULES.md v17.329)


def causal_rolling_ratio(series: pd.Series, window: int) -> pd.Series:
    """value[d] / rolling_mean(value, `window` days STRICTLY BEFORE d) --
    shift(1) before rolling() ensures day d's own value is never included
    in its own baseline (no lookahead)."""
    baseline = series.shift(1).rolling(window, min_periods=window).mean()
    return series / baseline


def build_dataset() -> pd.DataFrame:
    rth = build_rth_bars(DEV_START, VALID_END)
    opening_panel = build_opening_panel(rth)
    opening_panel["date"] = pd.to_datetime(opening_panel["date"])
    opening_panel = opening_panel.sort_values("date").reset_index(drop=True)

    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix = vix.rename(columns={"observation_date": "date", "VIXCLS": "vix_close"})

    merged = pd.merge(opening_panel, vix[["date", "vix_close"]], on="date", how="inner").sort_values("date").reset_index(drop=True)

    merged["rest_range_ratio"] = causal_rolling_ratio(merged["rest_range"], ROLLING_WINDOW)
    merged["opening_range_ratio"] = causal_rolling_ratio(merged["opening_range"], ROLLING_WINDOW)
    merged["vix_ratio"] = causal_rolling_ratio(merged["vix_close"], ROLLING_WINDOW)

    return merged.dropna(subset=["rest_range_ratio", "opening_range_ratio", "vix_ratio"]).reset_index(drop=True)


def _self_test():
    # (a) strictly causal: day d's own value is never in its own baseline;
    # exactly the 20 preceding days are used.
    s = pd.Series(np.arange(1, 31, dtype=float))  # 1..30
    ratio = causal_rolling_ratio(s, window=20)
    # index 20 (the 21st value, =21) -> baseline = mean(values[0:20]) = mean(1..20) = 10.5
    assert pd.isna(ratio.iloc[19]), "burn-in period (first 20 values) must be NaN"
    expected_baseline = np.mean(np.arange(1, 21))
    assert abs(ratio.iloc[20] - 21 / expected_baseline) < 1e-9, (ratio.iloc[20], 21 / expected_baseline)

    # (b) a day exactly at its own rolling mean produces ratio 1.0.
    flat = pd.Series([50.0] * 25)
    flat_ratio = causal_rolling_ratio(flat, window=20)
    assert abs(flat_ratio.iloc[20] - 1.0) < 1e-9, flat_ratio.iloc[20]

    print("Self-tests passed.")


def run_gate(df: pd.DataFrame, label: str, frozen_model=None):
    print(f"\n{'='*80}\n{label}\n{'='*80}")
    print(f"  n = {len(df)}")
    if len(df) < 30:
        print("  Too few observations.")
        return None

    X = sm.add_constant(df[["opening_range_ratio", "vix_ratio"]])
    y = df["rest_range_ratio"].to_numpy()

    if frozen_model is None:
        model = sm.OLS(y, X).fit()
        print(f"  const={model.params['const']:+.4f}")
        print(f"  opening_range_ratio coef={model.params['opening_range_ratio']:+.4f}  "
              f"p={model.pvalues['opening_range_ratio']:.2e}")
        print(f"  vix_ratio coef={model.params['vix_ratio']:+.4f}  p={model.pvalues['vix_ratio']:.2e}")
        print(f"  In-sample R²={model.rsquared:.4f}")
        return model
    else:
        predicted = frozen_model.predict(X)
        ss_res = float(np.sum((y - predicted) ** 2))
        ss_tot = float(np.sum((y - y.mean()) ** 2))
        oos_r2 = 1 - ss_res / ss_tot
        r_pred_actual = np.corrcoef(predicted, y)[0, 1]
        print(f"  Out-of-sample R² (1-SS_res/SS_tot, frozen dev coefficients): {oos_r2:.4f}")
        print(f"  Correlation(predicted, actual): {r_pred_actual:+.4f}  (r²={r_pred_actual**2:.4f})")
        return oos_r2


def main():
    _self_test()

    print("\nBuilding rolling-baseline-normalized dataset...")
    df = build_dataset()
    dev = df[(df["date"] >= pd.Timestamp(DEV_START)) & (df["date"] <= pd.Timestamp(DEV_END))].reset_index(drop=True)
    valid = df[(df["date"] >= pd.Timestamp(VALID_START)) & (df["date"] <= pd.Timestamp(VALID_END))].reset_index(drop=True)

    dev_model = run_gate(dev, "GATE 1 -- DEV BLOCK (fit fresh)")
    gate1_pass = False
    if dev_model is not None:
        gate1_pass = (dev_model.pvalues["opening_range_ratio"] < ALPHA and
                      dev_model.params["opening_range_ratio"] > 0 and
                      dev_model.pvalues["vix_ratio"] < ALPHA and
                      dev_model.params["vix_ratio"] > 0 and
                      dev_model.rsquared > 0)
    print(f"\nGate 1 (both predictors significant+positive, R²>0): {'PASS' if gate1_pass else 'FAIL'}")

    gate2_pass = False
    oos_r2 = None
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation, GENUINELY BLIND, frozen dev coefficients)")
        oos_r2 = run_gate(valid, "GATE 2 -- VALIDATION BLOCK (2024, frozen dev model applied)", frozen_model=dev_model)
        if oos_r2 is not None:
            gate2_pass = oos_r2 > 0 and oos_r2 > NAIVE_JOINT_OOS_R2
        print(f"\nGate 2 (OOS R² > 0 AND > naive joint model's own {NAIVE_JOINT_OOS_R2:.4f}): "
              f"{'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*80}\nDECISION: {decision}\n{'='*80}")

    logged_series = (valid["rest_range_ratio"].tolist() if gate1_pass and len(valid) > 0
                      else dev["rest_range_ratio"].tolist())
    n_bets = len(dev) + (len(valid) if gate1_pass else 0)

    log_trial(
        hypothesis_id="H_TTTTT_rolling_baseline_joint_model_mnq",
        description="Rolling-baseline-normalized (20-trading-day causal window) joint VIX + opening-range "
                    "model predicting rest-of-day range, all quantities expressed as ratios to their own "
                    "trailing baseline -- a targeted fix for the calibration failure diagnosed in the naive "
                    "absolute-value joint model (v17.329). Decision rule requires the frozen model's own OOS "
                    "R² to exceed both 0 and the naive model's own already-established 0.0315.",
        parameters={"rolling_window": ROLLING_WINDOW, "alpha": ALPHA, "naive_joint_oos_r2_benchmark": NAIVE_JOINT_OOS_R2},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="rest_range_ratio",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
