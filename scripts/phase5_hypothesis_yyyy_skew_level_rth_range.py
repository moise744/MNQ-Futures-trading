"""Phase 5 -- Hypothesis YYYY: CBOE SKEW level (day t) vs. MNQ's own
forward (day t+1) intraday RTH range -- tests whether XXXX's own just-
SUPPORTED VIX-level -> forward-range relationship generalizes to a second,
materially different options-implied risk measure (tail-hedging demand,
not overall implied volatility level). Genuinely distinct from the
already-closed Discovery-phase SKEW-regime thread, which tested SKEW vs.
forward RETURN direction, not range. Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_YYYY_PREREGISTRATION.md`. Nothing here may be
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

SKEW_PATH = "data/skew/skew_daily_2020_2025.csv"
RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def build_panel(skew: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    """One row per SKEW observation day t: SKEW close, MNQ RTH range on the
    NEXT available RTH trading day (genuinely sequential, correctly
    skipping weekend/holiday gaps)."""
    dr = daily_range.sort_index()
    dr_dates = pd.to_datetime(dr.index)

    rows = []
    for _, row in skew.iterrows():
        skew_date = row["date_only"]
        later = dr_dates[dr_dates > pd.Timestamp(skew_date)]
        if len(later) == 0:
            continue
        next_day = later[0]
        rows.append({
            "skew_date": skew_date,
            "skew_close": row["skew_close"],
            "fwd_rth_range": float(dr.loc[next_day.date()]),
        })
    return pd.DataFrame(rows)


def run_regression(panel: pd.DataFrame, mean: float, std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    x_z = zscore(panel["skew_close"], mean, std)
    y = panel["fwd_rth_range"].to_numpy()
    X = sm.add_constant(pd.DataFrame({"skew_close_z": x_z}))
    model = sm.OLS(y, X).fit()

    coef = model.params["skew_close_z"]
    p = model.pvalues["skew_close_z"]
    corr = panel["skew_close"].corr(panel["fwd_rth_range"])
    print(f"  skew_close_z coefficient: {coef:+.4f}  p={p:.4f}  R-squared={model.rsquared:.4f}  "
          f"(raw Pearson r={corr:+.4f})")

    gate_pass = (coef > 0) and (p < 0.05)
    print(f"  Gate (coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coef": coef, "p": p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: same next-available-trading-day logic
    as XXXX (already independently verified there), spot-checked here on
    the SKEW-specific date-parsing path (timezone-aware date strings must
    normalize correctly to plain dates before comparison)."""
    dr = pd.Series(
        {date(2023, 1, 2): 100.0, date(2023, 1, 3): 110.0, date(2023, 1, 6): 120.0},
    )
    synth_skew = pd.DataFrame({
        "date_only": [date(2023, 1, 2), date(2023, 1, 3)],
        "skew_close": [130.0, 135.0],
    })
    panel = build_panel(synth_skew, dr)
    assert panel.loc[panel["skew_date"] == date(2023, 1, 2), "fwd_rth_range"].iloc[0] == 110.0
    assert panel.loc[panel["skew_date"] == date(2023, 1, 3), "fwd_rth_range"].iloc[0] == 120.0
    print("Self-tests passed.")


def main():
    _self_test()

    print("Loading SKEW data...")
    skew = pd.read_csv(SKEW_PATH)
    skew = skew.dropna(subset=["skew_close"]).sort_values("date").reset_index(drop=True)
    skew["date_only"] = pd.to_datetime(skew["date"], utc=True).dt.date
    skew = skew[(pd.to_datetime(skew["date_only"]) >= pd.Timestamp(RTH_START)) &
                (pd.to_datetime(skew["date_only"]) <= pd.Timestamp(RTH_END))].reset_index(drop=True)

    print(f"Loading RTH-only 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    daily_range = build_daily_rth_range(rth)

    print("Building panel...")
    panel = build_panel(skew, daily_range)
    panel["skew_date"] = pd.to_datetime(panel["skew_date"])
    dev_panel = panel[panel["skew_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["skew_date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable observations: {len(panel)} (dev={len(dev_panel)}, validation={len(valid_panel)})")

    mean, std = dev_panel["skew_close"].mean(), dev_panel["skew_close"].std()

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
        hypothesis_id="H_YYYY_skew_level_fwd_rth_range_mnq",
        description="CBOE SKEW level (day t) vs. MNQ's own forward (day t+1) intraday RTH range -- tests "
                    "whether XXXX's own just-SUPPORTED VIX-level->forward-range relationship generalizes "
                    "to a second, materially different options-implied risk measure (tail-hedging demand, "
                    "not overall implied vol level). Genuinely distinct from the closed Discovery-phase "
                    "SKEW-regime thread (tested SKEW vs. forward RETURN direction). Seventeenth hypothesis "
                    "under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md 0.25).",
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
