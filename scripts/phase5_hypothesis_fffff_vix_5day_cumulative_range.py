"""Phase 5 -- Hypothesis FFFFF (final trial under the current 135-trial
ceiling): VIX level (day t) vs. MNQ's own CUMULATIVE forward RTH range
over the next 5 trading days -- a horizon-generalization test of
Hypothesis XXXX's own next-day finding, directly motivated by a
disclosed gap in this session's own three Stage 2 engineering
explorations (all used a next-day-calibrated VIX model within H_S's own
5-day hold, without ever checking whether the relationship extends that
far). Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_FFFFF_PREREGISTRATION.md`. Nothing here may be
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
HOLD_DAYS = 5


def build_panel(vix: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    """One row per VIX observation day t: VIX close, and the SUM of MNQ's
    own RTH range across the next 5 available MNQ trading days
    (genuinely sequential -- the next 5 entries in the already-sorted
    daily_range series strictly after day t)."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)
    dr_values = dr.to_numpy()

    rows = []
    for _, row in vix.iterrows():
        vix_date = row["observation_date"]
        later_mask = dr_dates > pd.Timestamp(vix_date)
        later_positions = later_mask.nonzero()[0]
        if len(later_positions) < HOLD_DAYS:
            continue
        window_positions = later_positions[:HOLD_DAYS]
        cumulative_range = float(dr_values[window_positions].sum())
        rows.append({
            "vix_date": vix_date,
            "vix_close": row["VIXCLS"],
            "cumulative_5d_range": cumulative_range,
        })
    return pd.DataFrame(rows)


def run_regression(panel: pd.DataFrame, mean: float, std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    x_z = zscore(panel["vix_close"], mean, std)
    y = panel["cumulative_5d_range"].to_numpy()
    X = sm.add_constant(pd.DataFrame({"vix_close_z": x_z}))
    model = sm.OLS(y, X).fit()

    coef = model.params["vix_close_z"]
    p = model.pvalues["vix_close_z"]
    corr = panel["vix_close"].corr(panel["cumulative_5d_range"])
    print(f"  vix_close_z coefficient: {coef:+.4f}  p={p:.4f}  R-squared={model.rsquared:.4f}  "
          f"(raw Pearson r={corr:+.4f})")

    gate_pass = (coef > 0) and (p < 0.05)
    print(f"  Gate (coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coef": coef, "p": p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: the cumulative window must sum EXACTLY
    the next 5 available trading days strictly after t, correctly
    skipping any gaps, and a window with fewer than 5 remaining days must
    be dropped, not silently truncated."""
    dr = pd.Series({
        date(2023, 1, 2): 10.0, date(2023, 1, 3): 20.0, date(2023, 1, 4): 30.0,
        date(2023, 1, 5): 40.0, date(2023, 1, 6): 50.0, date(2023, 1, 9): 60.0,
    })
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-02"), pd.Timestamp("2023-01-06")],
        "VIXCLS": [20.0, 21.0],
    })
    panel = build_panel(synth_vix, dr)
    # VIX on 1/2: next 5 days are 1/3..1/9 -> 20+30+40+50+60 = 200.
    row0 = panel[panel["vix_date"] == pd.Timestamp("2023-01-02")].iloc[0]
    assert abs(row0["cumulative_5d_range"] - 200.0) < 1e-9, row0["cumulative_5d_range"]
    # VIX on 1/6: only 1 day (1/9) remains after it -- must be DROPPED (< 5 available).
    assert len(panel[panel["vix_date"] == pd.Timestamp("2023-01-06")]) == 0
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

    print("Building panel (5-trading-day cumulative forward window)...")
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
        hypothesis_id="H_FFFFF_vix_5day_cumulative_range_mnq",
        description="VIX level (day t) vs. MNQ's own CUMULATIVE forward RTH range over the next 5 trading "
                    "days -- a horizon-generalization test of Hypothesis XXXX's own next-day finding, "
                    "directly motivated by a disclosed gap in this session's own three Stage 2 engineering "
                    "explorations (all used a next-day-calibrated VIX model within H_S's own 5-day hold). "
                    "Twenty-fourth and final hypothesis under the current 135-trial ceiling for the MNQ "
                    "Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25).",
        parameters={"dev_end": str(DEV_END), "hold_days": HOLD_DAYS},
        fold_or_split="dev_2020_2023_then_validation_2024_daily",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="5day_cumulative_ols_residual",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
