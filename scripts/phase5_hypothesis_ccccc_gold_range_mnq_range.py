"""Phase 5 -- Hypothesis CCCCC: XAU/USD's own recent realized range (a
cross-asset, REALIZED volatility measure) vs. MNQ's own forward RTH range
-- genuinely distinct from every volatility-spillover source tested this
session (VIX/SKEW: options-implied; DGS10: a single bond yield's own
shock magnitude). Also distinct from H_KKK (gold's own RETURN vs. MNQ's
own forward RETURN direction). Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_CCCCC_PREREGISTRATION.md`. Nothing here may be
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
from engine.xauusd_corpus import load_range as load_gold_range
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_vvvv_cot_concentration_rth_range import build_daily_rth_range
from scripts.phase5_hypothesis_xxxx_vix_level_rth_range import zscore

RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def build_gold_daily_range(start: date, end: date) -> pd.Series:
    """Gold's own trading range (max high - min low) per UTC calendar day
    -- no RTH restriction, since XAU/USD trades near-continuously."""
    gold = load_gold_range(str(start), str(end))
    gold["cal_date"] = gold["timestamp"].dt.date
    g = gold.groupby("cal_date")
    return (g["high"].max() - g["low"].min())


def build_panel(gold_daily_range: pd.Series, mnq_daily_range: pd.Series) -> pd.DataFrame:
    """One row per gold calendar day t: gold's own range, MNQ's own RTH
    range on the next available MNQ trading day strictly after t."""
    mnq = mnq_daily_range.sort_index()
    mnq_dates = pd.to_datetime(mnq.index)

    rows = []
    for gold_date, gold_range in gold_daily_range.items():
        later = mnq_dates[mnq_dates > pd.Timestamp(gold_date)]
        if len(later) == 0:
            continue
        next_day = later[0]
        rows.append({
            "gold_date": gold_date,
            "gold_range": float(gold_range),
            "fwd_rth_range": float(mnq.loc[next_day.date()]),
        })
    return pd.DataFrame(rows)


def run_regression(panel: pd.DataFrame, mean: float, std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    x_z = zscore(panel["gold_range"], mean, std)
    y = panel["fwd_rth_range"].to_numpy()
    X = sm.add_constant(pd.DataFrame({"gold_range_z": x_z}))
    model = sm.OLS(y, X).fit()

    coef = model.params["gold_range_z"]
    p = model.pvalues["gold_range_z"]
    corr = panel["gold_range"].corr(panel["fwd_rth_range"])
    print(f"  gold_range_z coefficient: {coef:+.4f}  p={p:.4f}  R-squared={model.rsquared:.4f}  "
          f"(raw Pearson r={corr:+.4f})")

    gate_pass = (coef > 0) and (p < 0.05)
    print(f"  Gate (coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coef": coef, "p": p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: build_panel must correctly find the
    NEXT available MNQ trading day strictly after a gold calendar date,
    skipping weekend/holiday gaps."""
    mnq_dr = pd.Series({date(2023, 1, 2): 100.0, date(2023, 1, 3): 110.0, date(2023, 1, 6): 120.0})
    gold_dr = pd.Series({date(2023, 1, 1): 5.0, date(2023, 1, 2): 6.0})  # Sunday, Monday
    panel = build_panel(gold_dr, mnq_dr)
    # Gold's Sunday (1/1) should map forward to MNQ's Monday (1/2) range 100.0.
    row0 = panel[panel["gold_date"] == date(2023, 1, 1)].iloc[0]
    assert row0["fwd_rth_range"] == 100.0
    # Gold's Monday (1/2) should map forward to MNQ's Tuesday (1/3) range 110.0.
    row1 = panel[panel["gold_date"] == date(2023, 1, 2)].iloc[0]
    assert row1["fwd_rth_range"] == 110.0
    print("Self-tests passed.")


def main():
    _self_test()

    print(f"Loading XAU/USD 1-minute data {RTH_START} -> {RTH_END} and computing daily range...")
    gold_daily_range = build_gold_daily_range(RTH_START, RTH_END)
    print(f"  {len(gold_daily_range)} gold calendar days")

    print(f"Loading RTH-only MNQ 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    mnq_daily_range = build_daily_rth_range(rth)

    print("Building panel...")
    panel = build_panel(gold_daily_range, mnq_daily_range)
    panel["gold_date"] = pd.to_datetime(panel["gold_date"])
    dev_panel = panel[panel["gold_date"] <= pd.Timestamp(DEV_END)].reset_index(drop=True)
    valid_panel = panel[panel["gold_date"] > pd.Timestamp(DEV_END)].reset_index(drop=True)
    print(f"  Total usable observations: {len(panel)} (dev={len(dev_panel)}, validation={len(valid_panel)})")

    mean, std = dev_panel["gold_range"].mean(), dev_panel["gold_range"].std()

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
        hypothesis_id="H_CCCCC_gold_range_mnq_range",
        description="XAU/USD's own recent realized range (a cross-asset, REALIZED volatility measure) vs. "
                    "MNQ's own forward RTH range -- genuinely distinct from VIX/SKEW (options-implied) and "
                    "DGS10 (bond-shock magnitude), and from H_KKK (gold's own RETURN vs. MNQ's own forward "
                    "RETURN direction). Twenty-first hypothesis under the MNQ Scalping Edge Discovery "
                    "sub-direction (RESEARCH_RULES.md 0.25).",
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
