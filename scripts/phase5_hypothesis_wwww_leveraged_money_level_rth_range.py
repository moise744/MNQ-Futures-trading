"""Phase 5 -- Hypothesis WWWW: Leveraged Money's own short-side %OI LEVEL
(not concentration, not net direction, not change) vs. forward intraday RTH
range -- a standalone test of the term that carried VVVV's own joint
regression. Reuses VVVV's own already-verified publish-lag-corrected
forecast-window construction (RESEARCH_RULES.md 0.11) unchanged. Implements EXACTLY
the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_WWWW_PREREGISTRATION.md`. Nothing here may be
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
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import (
    build_daily_rth_range,
    next_monday_strictly_after,
)

COT_PATH = "data/cot/mnq_cot_2020_2025.csv"
RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)
PUBLISH_LAG_DAYS = 3


def build_panel(cot: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    rows = []
    range_index = pd.to_datetime(daily_range.index)
    for _, row in cot.iterrows():
        as_of = pd.Timestamp(row["Report_Date_as_YYYY-MM-DD"])
        publish = as_of + pd.Timedelta(days=PUBLISH_LAG_DAYS)
        week_start = next_monday_strictly_after(publish)
        week_end = week_start + pd.Timedelta(days=4)

        mask = (range_index >= week_start) & (range_index <= week_end)
        window_vals = daily_range.to_numpy()[mask]
        if len(window_vals) < 3:
            continue

        rows.append({
            "as_of_date": as_of,
            "lev_short_pct_oi": row["Lev_Money_Positions_Short_All"] / row["Open_Interest_All"],
            "fwd_rth_range": float(window_vals.mean()),
        })
    return pd.DataFrame(rows)


def zscore(x: pd.Series, mean: float, std: float) -> pd.Series:
    return (x - mean) / std


def run_regression(panel: pd.DataFrame, mean: float, std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 15:
        print("  Too few observations to test meaningfully.")
        return None

    x_z = zscore(panel["lev_short_pct_oi"], mean, std)
    y = panel["fwd_rth_range"].to_numpy()
    X = sm.add_constant(pd.DataFrame({"lev_short_pct_oi_z": x_z}))
    model = sm.OLS(y, X).fit()

    coef = model.params["lev_short_pct_oi_z"]
    p = model.pvalues["lev_short_pct_oi_z"]
    print(f"  lev_short_pct_oi_z coefficient: {coef:+.4f}  p={p:.4f}  R-squared={model.rsquared:.4f}")

    gate_pass = (coef > 0) and (p < 0.05)
    print(f"  Gate (coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coef": coef, "p": p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification for the piece genuinely new to this
    script (single-predictor panel construction); the shared publish-lag/
    forecast-window helpers were already verified in VVVV's own self-test
    (RESEARCH_RULES.md 0.11 reuse -- not re-derived, but spot-checked here too)."""
    idx = pd.date_range("2023-08-07 14:30", periods=2, freq="1min", tz="UTC")
    synth_rth = pd.DataFrame({
        "trading_date": [date(2023, 8, 7), date(2023, 8, 7)],
        "high": [100.0, 102.0],
        "low": [99.0, 98.5],
    }, index=idx)
    daily_range = build_daily_rth_range(synth_rth)
    assert abs(daily_range.loc[date(2023, 8, 7)] - (102.0 - 98.5)) < 1e-9

    # A synthetic COT row with as_of = 2023-08-01 (Tuesday) should map to
    # forecast week starting 2023-08-07 (Monday) -- exactly the day above.
    synth_cot = pd.DataFrame({
        "Report_Date_as_YYYY-MM-DD": [pd.Timestamp("2023-08-01")],
        "Lev_Money_Positions_Short_All": [1000.0],
        "Open_Interest_All": [10000.0],
    })
    panel = build_panel(synth_cot, daily_range)
    assert len(panel) == 0, "expected 0 rows: only 1 trading day in the window, need >=3"

    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading COT panel...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    daily_range = build_daily_rth_range(rth)

    print("Building panel (publish-lag-corrected forecast windows)...")
    panel = build_panel(cot, daily_range)
    panel["as_of_date"] = pd.to_datetime(panel["as_of_date"])
    dev_panel = panel[panel["as_of_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["as_of_date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable weekly observations: {len(panel)} "
          f"(dev={len(dev_panel)}, validation={len(valid_panel)})")

    mean, std = dev_panel["lev_short_pct_oi"].mean(), dev_panel["lev_short_pct_oi"].std()

    dev_result = run_regression(dev_panel, mean, std, "GATE 1 -- DEV BLOCK")

    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, coef positive AND p<0.05): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_regression(valid_panel, mean, std, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, coef positive AND p<0.05): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["resid_series"] if valid_result is not None
                      else (dev_result["resid_series"] if dev_result is not None else [0.0, 0.0, 0.0]))
    n_bets = len(dev_panel) if not gate1_pass else len(dev_panel) + len(valid_panel)

    trial = log_trial(
        hypothesis_id="H_WWWW_leveraged_money_level_rth_range_mnq",
        description="Leveraged Money's own short-side %OI LEVEL (not concentration, not net direction, "
                    "not change) vs. forward intraday RTH range -- a standalone test of the term that "
                    "carried VVVV's own joint regression, promoted to its own headline claim with its own "
                    "frozen decision rule. Genuinely distinct from every prior COT check on this project "
                    "(the Discovery-phase leveraged-funds-momentum check tested net positioning CHANGE vs. "
                    "forward RETURN, an entirely different predictor and outcome). Fifteenth hypothesis "
                    "under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25). Reuses VVVV's "
                    "own already-verified publish-lag-corrected forecast-window construction (RESEARCH_RULES.md "
                    "0.11).",
        parameters={"publish_lag_days": PUBLISH_LAG_DAYS, "dev_end": str(DEV_END)},
        fold_or_split="dev_2020_2023_then_validation_2024_weekly_cot",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="weekly_ols_residual",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
