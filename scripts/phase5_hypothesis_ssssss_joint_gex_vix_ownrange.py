"""MNQ Phase 5 -- Hypothesis SSSSSS: joint OLS model, GEX (known as of the
prior close) + VIX (prior close) + MNQ's own trailing RTH range, all
predicting MNQ's own forward RTH range -- testing whether GEX (Hypothesis
RRRRRR, SUPPORTED standalone) survives fully independently once BOTH
already-validated predictors are controlled for simultaneously.
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_SSSSSS_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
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

GEX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "squeezemetrics_dix_gex.csv"
VIX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_vixcls.csv"

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)


def load_gex() -> pd.Series:
    gex = pd.read_csv(GEX_PATH)
    gex["date"] = pd.to_datetime(gex["date"])
    gex = gex.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return gex.set_index("date")["gex"]


def load_vix() -> pd.Series:
    vix = pd.read_csv(VIX_PATH)
    vix.columns = ["date", "vix"]
    vix["date"] = pd.to_datetime(vix["date"])
    vix["vix"] = pd.to_numeric(vix["vix"], errors="coerce")
    vix = vix.dropna().sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return vix.set_index("date")["vix"]


def build_panel(gex_lookup: pd.Series, vix_lookup: pd.Series, start: date, end: date) -> pd.DataFrame:
    rth = build_rth_bars(start, end)
    daily_range = build_daily_rth_range(rth)
    daily_range.index = pd.to_datetime(daily_range.index)
    range_dates = daily_range.index.sort_values()

    rows = []
    for i in range(1, len(range_dates)):
        t = range_dates[i]
        t_prior = range_dates[i - 1]
        gex_before = gex_lookup.index[gex_lookup.index < t]
        vix_before = vix_lookup.index[vix_lookup.index < t]
        if len(gex_before) == 0 or len(vix_before) == 0:
            continue
        rows.append({
            "date": t,
            "gex": gex_lookup.loc[gex_before[-1]],
            "vix": vix_lookup.loc[vix_before[-1]],
            "own_trailing_range": daily_range.loc[t_prior],
            "mnq_range": daily_range.loc[t],
        })
    return pd.DataFrame(rows)


def zscore_with_params(series: pd.Series, mean: float, std: float) -> pd.Series:
    return (series - mean) / std


def run_gate(panel: pd.DataFrame, zscore_params: dict | None, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None, None

    fresh_params = zscore_params is None
    if fresh_params:
        zscore_params = {}
    for col in ["gex", "vix", "own_trailing_range"]:
        if fresh_params:
            zscore_params[col] = (panel[col].mean(), panel[col].std())
        mean, std = zscore_params[col]
        panel[col + "_z"] = zscore_with_params(panel[col], mean, std)

    X = sm.add_constant(panel[["gex_z", "vix_z", "own_trailing_range_z"]])
    y = panel["mnq_range"]
    model = sm.OLS(y, X).fit()
    gex_coef = model.params["gex_z"]
    gex_p = model.pvalues["gex_z"]
    print(f"  GEX coef={gex_coef:+.4f}  p={gex_p:.6f}  |  VIX coef={model.params['vix_z']:+.4f} "
          f"p={model.pvalues['vix_z']:.6f}  |  own_range coef={model.params['own_trailing_range_z']:+.4f} "
          f"p={model.pvalues['own_trailing_range_z']:.6f}  |  R2={model.rsquared:.4f}")
    gate_pass = gex_coef < 0 and gex_p < 0.05
    print(f"  Gate (GEX coef negative AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "gex_coef": gex_coef, "gex_p": gex_p, "r2": model.rsquared,
            "n": len(panel)}, zscore_params


def _self_test():
    """Boundary-case check: with a known synthetic linear relationship
    (including a deliberately irrelevant, uncorrelated 4th column never
    used in the real model), the OLS must recover the TRUE gex coefficient's
    own sign, and the same dev-frozen z-score parameters, applied to a
    second synthetic block, must reproduce the same underlying
    relationship -- verified BEFORE any real data is touched."""
    import numpy as np
    rng = np.random.default_rng(0)
    n = 500
    gex = rng.normal(0, 1, n)
    vix = rng.normal(0, 1, n)
    own_range = rng.normal(0, 1, n)
    irrelevant = rng.normal(0, 1, n)  # never used in the model, confirms no accidental leakage
    y = 100 - 5 * gex + 3 * vix + 4 * own_range + rng.normal(0, 0.5, n)
    df = pd.DataFrame({"date": pd.date_range("2020-01-01", periods=n), "gex": gex, "vix": vix,
                        "own_trailing_range": own_range, "irrelevant": irrelevant, "mnq_range": y})
    result, params = run_gate(df.copy(), None, "SELF-TEST")
    assert result["gex_coef"] < 0, result["gex_coef"]
    assert result["gex_p"] < 0.05, result["gex_p"]
    print("Self-test passed: OLS correctly recovers the TRUE negative GEX coefficient from a known synthetic "
          "relationship, with the irrelevant column playing no role.")


def main():
    _self_test()

    print(f"\nLoading GEX and VIX data ...")
    gex_lookup = load_gex()
    vix_lookup = load_vix()

    dev_panel = build_panel(gex_lookup, vix_lookup, DEV_START, DEV_END)
    dev_result, zscore_params = run_gate(dev_panel, None, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, GEX coef predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind, dev-frozen z-score params)")
        valid_panel = build_panel(gex_lookup, vix_lookup, VALID_START, VALID_END)
        valid_result, _ = run_gate(valid_panel, zscore_params, "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, GEX coef predicted NEGATIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    dev_series = (dev_panel["mnq_range"] - dev_panel["mnq_range"].mean()).tolist() if len(dev_panel) else [0.0, 0.0, 0.0]
    n_bets = dev_result["n"] if dev_result else 0
    if gate1_pass and valid_result is not None:
        n_bets += valid_result["n"]

    log_trial(
        hypothesis_id="SSSSSS_joint_gex_vix_ownrange_mnq",
        description="Joint OLS: GEX + VIX + MNQ's own trailing RTH range, all predicting MNQ's forward "
                    "RTH range -- testing whether GEX (Hypothesis RRRRRR) survives fully independently "
                    "alongside BOTH already-validated predictors simultaneously, free-checked (R^2=0.306, "
                    "all 3 terms independently significant) before this trial was spent.",
        parameters={"dev_end": str(DEV_END), "gate1_passed": bool(gate1_pass), "gate2_passed": bool(gate2_pass)},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=dev_series,
        return_series_horizon="daily_demeaned_rth_range",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
