"""XAU/USD Phase 5 -- Hypothesis H54: 3-way joint OLS regression combining
GVZ (H50), gold's own trailing realized range (H51), and equity VIX (H53)
as predictors of gold's own forward realized range. Implements EXACTLY the
frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H54_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import statsmodels.api as sm

from engine.xauusd_variant_budget import log_trial
from scripts.xauusd_phase5_h50_gvz_forward_range import build_daily_range

GVZ_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_gvzcls.csv"
VIX_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_vixcls.csv"

DEV_GVZ_START = "2008-06-03"
DEV_END = "2018-12-31"
VALID_START = "2019-01-01"
VALID_END = "2022-12-31"


def build_triple_panel(gvz: pd.DataFrame, vix: pd.DataFrame, daily_range: pd.DataFrame) -> pd.DataFrame:
    """One row per trading day t with all three predictors (GVZ_t,
    range_t, VIX_t) and the target (range_(t+1)). range_t/range_(t+1) are
    consecutive rows of the trading-day-only daily frame (as in H51/H52);
    GVZ_t and VIX_t are matched to that same date t."""
    d = daily_range.reset_index(drop=True)
    g = gvz.dropna(subset=["GVZCLS"]).copy()
    g["date"] = pd.to_datetime(g["observation_date"]).dt.normalize()
    g_lookup = g.set_index("date")["GVZCLS"]
    v = vix.dropna(subset=["VIXCLS"]).copy()
    v["date"] = pd.to_datetime(v["observation_date"]).dt.normalize()
    v_lookup = v.set_index("date")["VIXCLS"]

    rows = []
    for i in range(len(d) - 1):
        date_t = d.loc[i, "date"]
        if date_t not in g_lookup.index or date_t not in v_lookup.index:
            continue
        rows.append({
            "date_t": date_t,
            "gvz_t": g_lookup.loc[date_t],
            "vix_t": v_lookup.loc[date_t],
            "range_t": d.loc[i, "range"],
            "range_t1": d.loc[i + 1, "range"],
        })
    return pd.DataFrame(rows)


def zscore(s: pd.Series, mean: float, std: float) -> pd.Series:
    return (s - mean) / std


def run_joint_regression(panel, gvz_mean, gvz_std, range_mean, range_std, vix_mean, vix_std, label):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(panel)}")
    if len(panel) < 30:
        print("  Too few observations to test meaningfully.")
        return None

    gvz_z = zscore(panel["gvz_t"], gvz_mean, gvz_std)
    range_z = zscore(panel["range_t"], range_mean, range_std)
    vix_z = zscore(panel["vix_t"], vix_mean, vix_std)
    y = panel["range_t1"].to_numpy()

    X = sm.add_constant(pd.DataFrame({"gvz_z": gvz_z, "range_z": range_z, "vix_z": vix_z}))
    model = sm.OLS(y, X).fit()

    coefs = {k: model.params[k] for k in ["gvz_z", "range_z", "vix_z"]}
    pvals = {k: model.pvalues[k] for k in ["gvz_z", "range_z", "vix_z"]}
    for k in coefs:
        print(f"  {k}: coef={coefs[k]:+.4f}  p={pvals[k]:.4f}")
    print(f"  R-squared: {model.rsquared:.4f}")

    gate_pass = bool(all(coefs[k] > 0 for k in coefs) and all(pvals[k] < 0.05 for k in pvals))
    print(f"  Gate (ALL THREE coefs positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coefs": {k: float(v) for k, v in coefs.items()},
            "pvals": {k: float(v) for k, v in pvals.items()}, "n": len(panel), "r2": float(model.rsquared),
            "resid_series": [float(x) for x in model.resid.tolist()]}


def _self_test():
    """Genuinely sequential synthetic panel (learning directly from H52's
    own caught fixture bug -- the target must be simulated forward from
    the prior day's own range plus all three predictors, never built as
    independently-drawn arrays patched together)."""
    import numpy as np
    rng = np.random.default_rng(1)
    n = 40
    dates = pd.date_range("2020-01-06", periods=n + 1, freq="B")
    gvz_vals = rng.uniform(10, 30, size=n)
    vix_vals = rng.uniform(12, 35, size=n)

    full_range = [15.0]
    for i in range(n):
        full_range.append(8.0 + 0.3 * gvz_vals[i] + 0.3 * full_range[i] + 0.3 * vix_vals[i]
                           + rng.normal(0, 0.1))

    daily_range = pd.DataFrame({"date": dates, "range": full_range})
    gvz = pd.DataFrame({"observation_date": dates[:n], "GVZCLS": gvz_vals})
    vix = pd.DataFrame({"observation_date": dates[:n], "VIXCLS": vix_vals})

    panel = build_triple_panel(gvz, vix, daily_range)
    assert len(panel) == n, len(panel)
    row0 = panel.iloc[0]
    assert abs(row0["gvz_t"] - gvz_vals[0]) < 1e-9
    assert abs(row0["vix_t"] - vix_vals[0]) < 1e-9
    assert abs(row0["range_t"] - full_range[0]) < 1e-9
    assert abs(row0["range_t1"] - full_range[1]) < 1e-9

    result = run_joint_regression(panel, panel["gvz_t"].mean(), panel["gvz_t"].std(),
                                   panel["range_t"].mean(), panel["range_t"].std(),
                                   panel["vix_t"].mean(), panel["vix_t"].std(), "SELF-TEST")
    assert result is not None
    assert result["coefs"]["gvz_z"] > 0, result["coefs"]
    assert result["coefs"]["range_z"] > 0, result["coefs"]
    assert result["coefs"]["vix_z"] > 0, result["coefs"]
    assert result["gate_pass"]
    print("Self-test passed: date join correct AND the fit recovers the correct positive sign on all three "
          "coefficients from a known, genuinely sequential synthetic relationship.")


def main():
    _self_test()

    print("\nLoading GVZ and VIX data...")
    gvz = pd.read_csv(GVZ_PATH)
    vix = pd.read_csv(VIX_PATH)

    print(f"Loading gold daily range {DEV_GVZ_START} -> {VALID_END}...")
    dev_daily = build_daily_range(DEV_GVZ_START, DEV_END)
    valid_daily = build_daily_range(VALID_START, VALID_END)

    dev_panel = build_triple_panel(gvz, vix, dev_daily)
    valid_panel = build_triple_panel(gvz, vix, valid_daily)
    print(f"  Dev panel: {len(dev_panel)} rows. Validation panel: {len(valid_panel)} rows.")

    gvz_mean, gvz_std = dev_panel["gvz_t"].mean(), dev_panel["gvz_t"].std()
    range_mean, range_std = dev_panel["range_t"].mean(), dev_panel["range_t"].std()
    vix_mean, vix_std = dev_panel["vix_t"].mean(), dev_panel["vix_t"].std()

    dev_result = run_joint_regression(dev_panel, gvz_mean, gvz_std, range_mean, range_std,
                                       vix_mean, vix_std, "GATE 1 -- DEV BLOCK")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print("\nGate 1 passed -- proceeding to Gate 2 (validation, genuinely blind, frozen dev z-score params)")
        valid_result = run_joint_regression(valid_panel, gvz_mean, gvz_std, range_mean, range_std,
                                             vix_mean, vix_std, "GATE 2 -- VALIDATION BLOCK")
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
        hypothesis_id="H54_gvz_own_range_vix_joint_model_xauusd",
        description="3-way joint OLS regression combining GVZ (H50), gold's own trailing realized range "
                    "(H51), and equity VIX (H53) as predictors of gold's own forward realized range -- "
                    "tests whether all three remain independently significant together, completing this "
                    "track's own volatility-forecasting thread, mirroring the MNQ track's own QQQQQQ.",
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
