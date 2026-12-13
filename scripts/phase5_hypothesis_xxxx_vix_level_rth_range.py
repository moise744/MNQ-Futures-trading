"""Phase 5 -- Hypothesis XXXX: VIX level (day t) vs. MNQ's own forward
(day t+1) intraday RTH range -- a standard volatility-persistence/spillover
test, genuinely distinct from both prior VIX trials on this project (H_III:
a SPIKE predicting next-day RETURN reversal; H_CCC: VIX only as a regime
FILTER on the Monday-RTH signal). Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_XXXX_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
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

VIX_PATH = "data/external_macro/fred_vixcls.csv"
RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def build_panel(vix: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    """One row per trading day t: VIX close on day t, MNQ RTH range on the
    NEXT trading day present in daily_range's own index (genuinely
    sequential -- the next AVAILABLE trading day, not necessarily t+1
    calendar day, correctly skipping weekends/holidays on both sides)."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)

    rows = []
    for _, row in vix.iterrows():
        vix_date = row["observation_date"]
        # Next MNQ RTH trading day strictly after vix_date.
        later = dr_dates[dr_dates > pd.Timestamp(vix_date)]
        if len(later) == 0:
            continue
        next_day = later[0]
        rows.append({
            "vix_date": vix_date,
            "vix_close": row["VIXCLS"],
            "fwd_rth_range": float(dr.loc[next_day.date()]),
        })
    return pd.DataFrame(rows)


def zscore(x: pd.Series, mean: float, std: float) -> pd.Series:
    return (x - mean) / std


def run_regression(panel: pd.DataFrame, mean: float, std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    x_z = zscore(panel["vix_close"], mean, std)
    y = panel["fwd_rth_range"].to_numpy()
    X = sm.add_constant(pd.DataFrame({"vix_close_z": x_z}))
    model = sm.OLS(y, X).fit()

    coef = model.params["vix_close_z"]
    p = model.pvalues["vix_close_z"]
    corr = panel["vix_close"].corr(panel["fwd_rth_range"])
    print(f"  vix_close_z coefficient: {coef:+.4f}  p={p:.4f}  R-squared={model.rsquared:.4f}  "
          f"(raw Pearson r={corr:+.4f})")

    gate_pass = (coef > 0) and (p < 0.05)
    print(f"  Gate (coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coef": coef, "p": p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: the panel-building must skip over a
    calendar gap (e.g. a weekend or holiday) correctly, always finding the
    NEXT genuinely available RTH trading day, never inventing a day that
    doesn't exist in the range series."""
    # Synthetic daily_range with a gap: Mon 1/2, Tue 1/3, then Fri 1/6
    # (Wed/Thu missing, simulating a holiday closure).
    dr = pd.Series(
        {date(2023, 1, 2): 100.0, date(2023, 1, 3): 110.0, date(2023, 1, 6): 120.0},
    )
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-02"), pd.Timestamp("2023-01-03")],
        "VIXCLS": [20.0, 21.0],
    })
    panel = build_panel(synth_vix, dr)
    # VIX on 1/2 should map forward to 1/3 (the very next available day).
    assert panel.loc[panel["vix_date"] == pd.Timestamp("2023-01-02"), "fwd_rth_range"].iloc[0] == 110.0
    # VIX on 1/3 should map forward to 1/6 (skipping the Wed/Thu gap correctly).
    assert panel.loc[panel["vix_date"] == pd.Timestamp("2023-01-03"), "fwd_rth_range"].iloc[0] == 120.0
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

    mean, std = dev_panel["vix_close"].mean(), dev_panel["vix_close"].std()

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
        hypothesis_id="H_XXXX_vix_level_fwd_rth_range_mnq",
        description="VIX level (day t) vs. MNQ's own forward (day t+1) intraday RTH range -- a standard "
                    "volatility-persistence/spillover test, genuinely distinct from H_III (VIX SPIKE -> "
                    "next-day RETURN reversal) and H_CCC (VIX only as a regime FILTER on Monday-RTH). "
                    "Sixteenth hypothesis under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md "
                    "0.25). Daily resolution (not weekly like VVVV/WWWW), materially larger sample.",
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
