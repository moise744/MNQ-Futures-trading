"""Phase 5 -- Hypothesis AAAAA: MNQ's own trailing RTH range (day t) vs.
its own forward RTH range (day t+1) -- a direct volatility-clustering
(ARCH/GARCH-style) self-persistence test, using no external data at all.
Genuinely distinct from H_VVV/H_QQQQ (directional persistence, not
volatility persistence) and from H_XXXX (an external predictor of forward
range, not MNQ's own trailing range). Implements EXACTLY the frozen
pre-registration in
`reports/PHASE5_HYPOTHESIS_AAAAA_PREREGISTRATION.md`. Nothing here may be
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

RTH_START = date(2020, 1, 1)
RTH_END = date(2024, 12, 31)
DEV_END = date(2023, 12, 31)


def build_panel(daily_range: pd.Series) -> pd.DataFrame:
    """One row per trading day t (with a valid t+1): trailing_rth_range =
    range on day t, fwd_rth_range = range on the immediately NEXT trading
    day present in the series (genuinely sequential, no gaps skipped since
    both come from the same already-continuous daily_range index)."""
    dr = daily_range.sort_index()
    dates = list(dr.index)
    rows = []
    for i in range(len(dates) - 1):
        rows.append({
            "trade_date": dates[i],
            "trailing_rth_range": float(dr.iloc[i]),
            "fwd_rth_range": float(dr.iloc[i + 1]),
        })
    return pd.DataFrame(rows)


def run_regression(panel: pd.DataFrame, mean: float, std: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    x_z = zscore(panel["trailing_rth_range"], mean, std)
    y = panel["fwd_rth_range"].to_numpy()
    X = sm.add_constant(pd.DataFrame({"trailing_rth_range_z": x_z}))
    model = sm.OLS(y, X).fit()

    coef = model.params["trailing_rth_range_z"]
    p = model.pvalues["trailing_rth_range_z"]
    corr = panel["trailing_rth_range"].corr(panel["fwd_rth_range"])
    print(f"  trailing_rth_range_z coefficient: {coef:+.4f}  p={p:.4f}  R-squared={model.rsquared:.4f}  "
          f"(raw Pearson r={corr:+.4f})")

    gate_pass = (coef > 0) and (p < 0.05)
    print(f"  Gate (coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coef": coef, "p": p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: each row's own fwd_rth_range must equal
    the NEXT row's own trailing_rth_range (a lag-1 self-join), and the
    panel must have exactly n-1 rows for an n-day series."""
    dr = pd.Series({date(2023, 1, 2): 10.0, date(2023, 1, 3): 20.0, date(2023, 1, 4): 15.0})
    panel = build_panel(dr)
    assert len(panel) == 2, len(panel)
    row0 = panel.iloc[0]
    assert row0["trailing_rth_range"] == 10.0 and row0["fwd_rth_range"] == 20.0
    row1 = panel.iloc[1]
    assert row1["trailing_rth_range"] == 20.0 and row1["fwd_rth_range"] == 15.0
    print("Self-tests passed.")


def main():
    _self_test()

    print(f"Loading RTH-only 1-minute bars {RTH_START} -> {RTH_END}...")
    rth = build_rth_bars(RTH_START, RTH_END)
    daily_range = build_daily_rth_range(rth)

    print("Building panel...")
    panel = build_panel(daily_range)
    dev_panel = panel[panel["trade_date"] <= DEV_END].reset_index(drop=True)
    valid_panel = panel[panel["trade_date"] > DEV_END].reset_index(drop=True)
    print(f"  Total usable observations: {len(panel)} (dev={len(dev_panel)}, validation={len(valid_panel)})")

    mean, std = dev_panel["trailing_rth_range"].mean(), dev_panel["trailing_rth_range"].std()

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
        hypothesis_id="H_AAAAA_range_autocorrelation_mnq",
        description="MNQ's own trailing RTH range (day t) vs. its own forward RTH range (day t+1) -- a "
                    "direct volatility-clustering (ARCH/GARCH-style) self-persistence test, no external "
                    "data. Genuinely distinct from H_VVV/H_QQQQ (directional persistence) and H_XXXX (an "
                    "external predictor of forward range). Nineteenth hypothesis under the MNQ Scalping "
                    "Edge Discovery sub-direction (RESEARCH_RULES.md 0.25).",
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
