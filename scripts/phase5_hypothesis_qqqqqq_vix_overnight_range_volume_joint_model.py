"""Phase 5 -- Hypothesis QQQQQQ: a 3-way joint (multivariate) regression
combining VIX level (H_XXXX), MNQ's own overnight/Globex range (H_NNNNNN),
and MNQ's own overnight/Globex volume (H_PPPPPP) -- tests whether all
three predictors remain independently significant together, completing
this project's own overnight-session/volatility-forecasting research
thread. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_QQQQQQ_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import statsmodels.api as sm

from engine.corpus import load_continuous_front_month
from engine.variant_budget import log_trial
from scripts.overnight_compression_opening_direction_evidence_gathering import build_overnight_ranges
from scripts.phase5_hypothesis_pppppp_overnight_volume_rth_range_mnq import build_overnight_volumes
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import VIX_PATH, zscore

RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def build_overnight_panel(start: date, end: date) -> pd.DataFrame:
    rth = build_rth_bars(start, end)
    trading_dates = sorted(rth["trading_date"].unique())
    daily_range = build_daily_rth_range(rth)

    full_minute = load_continuous_front_month(start, end)
    overnight_range = build_overnight_ranges(full_minute, trading_dates)
    overnight_range["date"] = pd.to_datetime(overnight_range["date"])
    overnight_vol = build_overnight_volumes(full_minute, trading_dates)
    overnight_vol["date"] = pd.to_datetime(overnight_vol["date"])

    dr = daily_range.reset_index()
    dr.columns = ["date", "rth_range"]
    dr["date"] = pd.to_datetime(dr["date"])

    return overnight_range.merge(overnight_vol, on="date").merge(dr, on="date")


def build_panel(vix: pd.DataFrame, overnight_panel: pd.DataFrame) -> pd.DataFrame:
    op = overnight_panel.copy()
    op["date"] = pd.to_datetime(op["date"])
    op_lookup = op.set_index("date")

    rows = []
    for _, row in vix.iterrows():
        vix_date = pd.Timestamp(row["observation_date"])
        if vix_date not in op_lookup.index:
            continue
        rows.append({
            "date": vix_date,
            "vix_close": row["VIXCLS"],
            "overnight_range": float(op_lookup.loc[vix_date, "overnight_range"]),
            "overnight_volume": float(op_lookup.loc[vix_date, "overnight_volume"]),
            "rth_range": float(op_lookup.loc[vix_date, "rth_range"]),
        })
    return pd.DataFrame(rows)


def run_joint_regression(panel: pd.DataFrame, vix_mean, vix_std, on_r_mean, on_r_std,
                          on_v_mean, on_v_std, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    vix_z = zscore(panel["vix_close"], vix_mean, vix_std)
    on_r_z = zscore(panel["overnight_range"], on_r_mean, on_r_std)
    on_v_z = zscore(panel["overnight_volume"], on_v_mean, on_v_std)
    y = panel["rth_range"].to_numpy()

    X = sm.add_constant(pd.DataFrame({
        "vix_close_z": vix_z, "overnight_range_z": on_r_z, "overnight_volume_z": on_v_z,
    }))
    model = sm.OLS(y, X).fit()

    coefs = {k: model.params[k] for k in ["vix_close_z", "overnight_range_z", "overnight_volume_z"]}
    pvals = {k: model.pvalues[k] for k in ["vix_close_z", "overnight_range_z", "overnight_volume_z"]}
    for k in coefs:
        print(f"  {k}: coef={coefs[k]:+.4f}  p={pvals[k]:.4f}")
    print(f"  R-squared: {model.rsquared:.4f}")

    gate_pass = bool(all(coefs[k] > 0 for k in coefs) and all(pvals[k] < 0.05 for k in pvals))
    print(f"  Gate (ALL THREE coefs positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coefs": {k: float(v) for k, v in coefs.items()},
            "pvals": {k: float(v) for k, v in pvals.items()}, "n": len(panel),
            "resid_series": [float(x) for x in model.resid.tolist()]}


def _self_test():
    overnight_panel = pd.DataFrame({
        "date": [date(2023, 1, 3), date(2023, 1, 4)],
        "overnight_range": [50.0, 80.0],
        "overnight_volume": [1000.0, 2000.0],
        "rth_range": [200.0, 300.0],
    })
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-03"), pd.Timestamp("2023-01-05")],
        "VIXCLS": [20.0, 25.0],
    })
    panel = build_panel(synth_vix, overnight_panel)
    assert len(panel) == 1, len(panel)
    row = panel.iloc[0]
    assert row["overnight_range"] == 50.0 and row["overnight_volume"] == 1000.0
    assert row["rth_range"] == 200.0  # SAME day
    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix = vix[(vix["observation_date"] >= pd.Timestamp(RTH_START)) &
              (vix["observation_date"] <= pd.Timestamp(RTH_END))].reset_index(drop=True)

    print(f"Loading MNQ overnight panel {RTH_START} -> {RTH_END}...")
    overnight_panel = build_overnight_panel(RTH_START, RTH_END)

    print("Building joint panel...")
    panel = build_panel(vix, overnight_panel)
    dev_panel = panel[panel["date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable observations: {len(panel)} (dev={len(dev_panel)}, validation={len(valid_panel)})")

    vix_mean, vix_std = dev_panel["vix_close"].mean(), dev_panel["vix_close"].std()
    on_r_mean, on_r_std = dev_panel["overnight_range"].mean(), dev_panel["overnight_range"].std()
    on_v_mean, on_v_std = dev_panel["overnight_volume"].mean(), dev_panel["overnight_volume"].std()

    dev_result = run_joint_regression(dev_panel, vix_mean, vix_std, on_r_mean, on_r_std,
                                       on_v_mean, on_v_std, "GATE 1 -- DEV BLOCK")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, all three predictors positive AND p<0.05): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, 2024)")
        valid_result = run_joint_regression(valid_panel, vix_mean, vix_std, on_r_mean, on_r_std,
                                             on_v_mean, on_v_std, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, all three predictors positive AND p<0.05): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["resid_series"] if valid_result is not None
                      else (dev_result["resid_series"] if dev_result is not None else [0.0, 0.0, 0.0]))
    n_bets = len(dev_panel) if not gate1_pass else len(dev_panel) + len(valid_panel)

    log_trial(
        hypothesis_id="H_QQQQQQ_vix_overnight_range_volume_joint_model_mnq",
        description="3-way joint regression combining VIX level (H_XXXX), MNQ's own overnight/Globex "
                    "range (H_NNNNNN), and MNQ's own overnight/Globex volume (H_PPPPPP) -- tests whether "
                    "all three remain independently significant together, completing this project's own "
                    "overnight-session/volatility-forecasting research thread.",
        parameters={"dev_end": str(DEV_END), "gate1_passed": gate1_pass, "gate2_passed": gate2_pass},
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
