"""XAU/USD Phase 5 -- Hypothesis H52: joint OLS regression combining GVZ
level (H50) and gold's own trailing realized range (H51) as predictors of
gold's own forward realized range -- tests whether both remain
independently significant together. Implements EXACTLY the frozen
pre-registration in `reports/XAUUSD_PHASE5_HYPOTHESIS_H52_PREREGISTRATION.md`.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import statsmodels.api as sm

from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

GVZ_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_gvzcls.csv"

DEV_GVZ_START = "2008-06-03"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"


def build_daily_range(start: str, end: str) -> pd.DataFrame:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["range"] = daily["high"] - daily["low"]
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.normalize()
    return daily[["date", "range"]].reset_index(drop=True)


def build_joint_panel(gvz: pd.DataFrame, daily_range: pd.DataFrame) -> pd.DataFrame:
    """One row per trading day t with BOTH predictors (GVZ_t, range_t) and
    the target (range_(t+1)) -- range_t and range_(t+1) come from
    consecutive rows of the trading-day-only daily frame (as in H51);
    GVZ_t is matched to that same date t (never a different date)."""
    d = daily_range.reset_index(drop=True)
    g = gvz.dropna(subset=["GVZCLS"]).copy()
    g["date"] = pd.to_datetime(g["observation_date"]).dt.normalize()
    g_lookup = g.set_index("date")["GVZCLS"]

    rows = []
    for i in range(len(d) - 1):
        date_t = d.loc[i, "date"]
        if date_t not in g_lookup.index:
            continue
        rows.append({
            "date_t": date_t,
            "gvz_t": g_lookup.loc[date_t],
            "range_t": d.loc[i, "range"],
            "range_t1": d.loc[i + 1, "range"],
        })
    return pd.DataFrame(rows)


def zscore(s: pd.Series, mean: float, std: float) -> pd.Series:
    return (s - mean) / std


def run_joint_regression(panel: pd.DataFrame, gvz_mean, gvz_std, range_mean, range_std, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    gvz_z = zscore(panel["gvz_t"], gvz_mean, gvz_std)
    range_z = zscore(panel["range_t"], range_mean, range_std)
    y = panel["range_t1"].to_numpy()

    X = sm.add_constant(pd.DataFrame({"gvz_z": gvz_z, "range_z": range_z}))
    model = sm.OLS(y, X).fit()

    coefs = {k: model.params[k] for k in ["gvz_z", "range_z"]}
    pvals = {k: model.pvalues[k] for k in ["gvz_z", "range_z"]}
    for k in coefs:
        print(f"  {k}: coef={coefs[k]:+.4f}  p={pvals[k]:.4f}")
    print(f"  R-squared: {model.rsquared:.4f}")

    gate_pass = bool(all(coefs[k] > 0 for k in coefs) and all(pvals[k] < 0.05 for k in pvals))
    print(f"  Gate (BOTH coefs positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coefs": {k: float(v) for k, v in coefs.items()},
            "pvals": {k: float(v) for k, v in pvals.items()}, "n": len(panel), "r2": float(model.rsquared),
            "resid_series": [float(x) for x in model.resid.tolist()]}


def _self_test():
    """Synthetic panel (n=40, above the n>=30 regression threshold so the
    fit actually executes), built as a genuinely SEQUENTIAL series (each
    day's own range serves as both range_t for one row and range_(t+1)
    for the prior row, exactly as a real daily series does -- a single
    independently-drawn array for range_t and a separate one for
    range_(t+1) would be internally inconsistent, since they must be the
    same series offset by one day) -- verifies (a) the date join is
    correct and (b) the fit recovers the correct POSITIVE sign on both
    coefficients, BEFORE touching real data."""
    import numpy as np
    rng = np.random.default_rng(0)
    n = 40
    dates = pd.date_range("2020-01-06", periods=n + 1, freq="B")
    gvz_vals = rng.uniform(10, 30, size=n)

    full_range = [15.0]  # range on day 0, arbitrary starting point
    for i in range(n):
        # range on day i+1 depends positively on BOTH gvz_t[i] and range_t[i] (day i's own range)
        full_range.append(10.0 + 0.4 * gvz_vals[i] + 0.4 * full_range[i] + rng.normal(0, 0.1))

    daily_range = pd.DataFrame({"date": dates, "range": full_range})
    gvz = pd.DataFrame({"observation_date": dates[:n], "GVZCLS": gvz_vals})

    panel = build_joint_panel(gvz, daily_range)
    assert len(panel) == n, len(panel)
    row0 = panel.iloc[0]
    assert abs(row0["gvz_t"] - gvz_vals[0]) < 1e-9
    assert abs(row0["range_t"] - full_range[0]) < 1e-9
    assert abs(row0["range_t1"] - full_range[1]) < 1e-9

    result = run_joint_regression(panel, panel["gvz_t"].mean(), panel["gvz_t"].std(),
                                   panel["range_t"].mean(), panel["range_t"].std(), "SELF-TEST")
    assert result is not None
    assert result["coefs"]["gvz_z"] > 0, result["coefs"]
    assert result["coefs"]["range_z"] > 0, result["coefs"]
    assert result["gate_pass"]
    print("Self-test passed: date join correct AND the fit recovers the correct positive sign on both "
          "coefficients from a known, genuinely sequential synthetic relationship.")


def main():
    _self_test()

    print("\nLoading GVZ data...")
    gvz = pd.read_csv(GVZ_PATH)

    print(f"Loading gold daily range {DEV_GVZ_START} -> {VALID_END}...")
    dev_daily = build_daily_range(DEV_GVZ_START, DEV_END)
    valid_daily = build_daily_range(VALID_START, VALID_END)

    dev_panel = build_joint_panel(gvz, dev_daily)
    valid_panel = build_joint_panel(gvz, valid_daily)
    print(f"  Dev panel: {len(dev_panel)} rows. Validation panel: {len(valid_panel)} rows.")

    gvz_mean, gvz_std = dev_panel["gvz_t"].mean(), dev_panel["gvz_t"].std()
    range_mean, range_std = dev_panel["range_t"].mean(), dev_panel["range_t"].std()

    dev_result = run_joint_regression(dev_panel, gvz_mean, gvz_std, range_mean, range_std, "GATE 1 -- DEV BLOCK")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation, genuinely blind, frozen dev z-score params)")
        valid_result = run_joint_regression(valid_panel, gvz_mean, gvz_std, range_mean, range_std,
                                             "GATE 2 -- VALIDATION BLOCK")
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (valid_result["resid_series"] if valid_result is not None
                      else (dev_result["resid_series"] if dev_result is not None else [0.0, 0.0, 0.0]))
    n_bets = len(dev_panel) if not gate1_pass else len(dev_panel) + len(valid_panel)

    log_trial(
        hypothesis_id="H52_gvz_own_range_joint_model_xauusd",
        description="Joint OLS regression combining GVZ level (H50) and gold's own trailing realized "
                    "range (H51) as predictors of gold's own forward realized range -- tests whether both "
                    "remain independently significant together, mirroring the MNQ track's own AAAAA/BBBBB "
                    "joint-model precedent.",
        parameters={"dev_end": DEV_END, "gate1_passed": gate1_pass, "gate2_passed": gate2_pass},
        fold_or_split="dev_2008_2018_then_validation_2019_2022_daily",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="daily_ols_residual",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
