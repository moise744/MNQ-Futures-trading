"""Phase 5 -- Hypothesis ZZZZ: 10-year Treasury yield SHOCK MAGNITUDE
(|day-over-day change|, DGS10) vs. MNQ's own forward (day t+1) intraday
RTH range -- a bond-market analogue to Hypothesis XXXX's own equity-
options-market (VIX) volatility-spillover finding. Genuinely distinct
from every prior DGS10/DFII10/DGS2 trial on this project (all tested
signed level/change vs. forward RETURN direction, never |change| vs.
forward RANGE). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_ZZZZ_PREREGISTRATION.md`. Nothing here may be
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
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import zscore

DGS10_PATH = "data/external_macro/fred_dgs10.csv"
RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def build_panel(dgs10: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    """One row per DGS10 observation day t: |change| from t-1 to t, MNQ RTH
    range on the NEXT available RTH trading day."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)

    rows = []
    for i in range(1, len(dgs10)):
        yield_date = dgs10.loc[i, "observation_date"]
        abs_change = abs(dgs10.loc[i, "DGS10"] - dgs10.loc[i - 1, "DGS10"])
        later = dr_dates[dr_dates > pd.Timestamp(yield_date)]
        if len(later) == 0:
            continue
        next_day = later[0]
        rows.append({
            "yield_date": yield_date,
            "abs_dgs10_change": abs_change,
            "fwd_rth_range": float(dr.loc[next_day.date()]),
        })
    return pd.DataFrame(rows)


def run_regression(panel: pd.DataFrame, mean: float, std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    x_z = zscore(panel["abs_dgs10_change"], mean, std)
    y = panel["fwd_rth_range"].to_numpy()
    X = sm.add_constant(pd.DataFrame({"abs_dgs10_change_z": x_z}))
    model = sm.OLS(y, X).fit()

    coef = model.params["abs_dgs10_change_z"]
    p = model.pvalues["abs_dgs10_change_z"]
    corr = panel["abs_dgs10_change"].corr(panel["fwd_rth_range"])
    print(f"  abs_dgs10_change_z coefficient: {coef:+.4f}  p={p:.4f}  R-squared={model.rsquared:.4f}  "
          f"(raw Pearson r={corr:+.4f})")

    gate_pass = (coef > 0) and (p < 0.05)
    print(f"  Gate (coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coef": coef, "p": p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: |change| computed correctly (sign-
    agnostic, both a rise and a fall of the same magnitude must produce
    the identical predictor value), and the next-available-day lookup
    reused correctly."""
    dr = pd.Series(
        {date(2023, 1, 2): 100.0, date(2023, 1, 3): 110.0, date(2023, 1, 6): 120.0},
    )
    synth_dgs10 = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-01"), pd.Timestamp("2023-01-02"),
                              pd.Timestamp("2023-01-03")],
        "DGS10": [4.00, 4.30, 4.10],  # day1->day2: +0.30 (rise); day2->day3: -0.20 (fall)
    })
    panel = build_panel(synth_dgs10, dr)
    row0 = panel[panel["yield_date"] == pd.Timestamp("2023-01-02")].iloc[0]
    assert abs(row0["abs_dgs10_change"] - 0.30) < 1e-9, row0["abs_dgs10_change"]
    assert row0["fwd_rth_range"] == 110.0
    row1 = panel[panel["yield_date"] == pd.Timestamp("2023-01-03")].iloc[0]
    assert abs(row1["abs_dgs10_change"] - 0.20) < 1e-9, row1["abs_dgs10_change"]  # magnitude of a FALL
    assert row1["fwd_rth_range"] == 120.0
    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading DGS10 data...")
    dgs10 = pd.read_csv(DGS10_PATH, parse_dates=["observation_date"])
    dgs10 = dgs10.dropna(subset=["DGS10"]).sort_values("observation_date").reset_index(drop=True)
    dgs10 = dgs10[(dgs10["observation_date"] >= pd.Timestamp(RTH_START) - pd.Timedelta(days=10)) &
                  (dgs10["observation_date"] <= pd.Timestamp(RTH_END))].reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    daily_range = build_daily_rth_range(rth)

    print("Building panel...")
    panel = build_panel(dgs10, daily_range)
    panel = panel[panel["yield_date"] >= pd.Timestamp(RTH_START)].reset_index(drop=True)
    panel["yield_date"] = pd.to_datetime(panel["yield_date"])
    dev_panel = panel[panel["yield_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["yield_date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable observations: {len(panel)} (dev={len(dev_panel)}, validation={len(valid_panel)})")

    mean, std = dev_panel["abs_dgs10_change"].mean(), dev_panel["abs_dgs10_change"].std()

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
        hypothesis_id="H_ZZZZ_dgs10_shock_fwd_rth_range_mnq",
        description="10-year Treasury yield SHOCK MAGNITUDE (|day-over-day change|, DGS10) vs. MNQ's own "
                    "forward (day t+1) intraday RTH range -- a bond-market analogue to Hypothesis XXXX's own "
                    "equity-options-market (VIX) volatility-spillover finding. Genuinely distinct from every "
                    "prior DGS10/DFII10/DGS2 trial (all tested signed level/change vs. forward RETURN "
                    "direction). Eighteenth hypothesis under the MNQ Scalping Edge Discovery sub-direction "
                    "(RESEARCH_RULES.md 0.25).",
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
