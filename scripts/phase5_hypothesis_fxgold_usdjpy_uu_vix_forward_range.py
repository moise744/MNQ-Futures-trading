"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis UU: VIX level (day t)
vs. USD/JPY's own forward (next available trading day) daily range -- a
cross-asset volatility-spillover MAGNITUDE test, structurally distinct
from the already-closed Hypothesis C (VIX vs. forward DIRECTION,
decisively wrong-signed). Directly mirrors MNQ's own already-SUPPORTED
Hypothesis XXXX construction (RESEARCH_RULES.md 0.11).

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_UU_PREREGISTRATION.md`. Nothing
here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
import statsmodels.api as sm

from engine.fx_corpus import load_range, resample
from engine.fxgold_usdjpy_variant_budget import log_trial

VIX_PATH = "data/external_macro/fred_vixcls.csv"
SYMBOL = "usdjpy"
DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily_range(symbol: str, start: str, end: str) -> pd.Series:
    """Daily high-low range from the canonical M1 corpus, resampled via
    the already-established, data-agnostic `resample` helper (RESEARCH_RULES.md
    0.11 -- never a fresh vendor pull for a coarser timeframe)."""
    minute = load_range(symbol, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.date
    daily = daily.dropna(subset=["high", "low"])
    rng = (daily["high"] - daily["low"]).to_numpy()
    return pd.Series(rng, index=pd.to_datetime(daily["date_only"])).sort_index()


def build_panel(vix: pd.DataFrame, daily_range: pd.Series) -> pd.DataFrame:
    """One row per VIX observation date t: VIX close on day t paired with
    USD/JPY's own daily range on the NEXT AVAILABLE trading day strictly
    after t (genuinely sequential, correctly skips weekends/holidays on
    both sides -- mirrors MNQ Hypothesis XXXX's own already-verified
    lookup logic exactly)."""
    dr_dates = daily_range.index
    rows = []
    for _, row in vix.iterrows():
        vix_date = pd.Timestamp(row["observation_date"])
        later = dr_dates[dr_dates > vix_date]
        if len(later) == 0:
            continue
        next_day = later[0]
        rows.append({
            "vix_date": vix_date,
            "vix_close": row["VIXCLS"],
            "fwd_range": float(daily_range.loc[next_day]),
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
    y = panel["fwd_range"].to_numpy()
    X = sm.add_constant(pd.DataFrame({"vix_close_z": x_z}))
    model = sm.OLS(y, X).fit()

    coef = model.params["vix_close_z"]
    p = model.pvalues["vix_close_z"]
    corr = panel["vix_close"].corr(panel["fwd_range"])
    print(f"  vix_close_z coefficient: {coef:+.6f}  p={p:.4f}  R-squared={model.rsquared:.4f}  "
          f"(raw Pearson r={corr:+.4f})")

    gate_pass = (coef > 0) and (p < 0.05)
    print(f"  Gate (coef positive AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "coef": coef, "p": p, "n": len(panel),
            "resid_series": model.resid.tolist()}


def _self_test():
    """Boundary-case verification: the panel-building must skip over a
    calendar gap correctly, always finding the NEXT genuinely available
    trading day, never inventing one that doesn't exist."""
    dr = pd.Series(
        {pd.Timestamp("2023-01-02"): 1.00, pd.Timestamp("2023-01-03"): 1.10, pd.Timestamp("2023-01-06"): 1.20},
    )
    synth_vix = pd.DataFrame({
        "observation_date": [pd.Timestamp("2023-01-02"), pd.Timestamp("2023-01-03")],
        "VIXCLS": [20.0, 21.0],
    })
    panel = build_panel(synth_vix, dr)
    assert panel.loc[panel["vix_date"] == pd.Timestamp("2023-01-02"), "fwd_range"].iloc[0] == 1.10
    assert panel.loc[panel["vix_date"] == pd.Timestamp("2023-01-03"), "fwd_range"].iloc[0] == 1.20
    print("Self-test passed.")


def main():
    _self_test()

    print("Loading VIX data...")
    vix = pd.read_csv(VIX_PATH, parse_dates=["observation_date"])
    vix = vix.dropna(subset=["VIXCLS"]).sort_values("observation_date").reset_index(drop=True)
    vix = vix[(vix["observation_date"] >= pd.Timestamp(DEV_START)) &
              (vix["observation_date"] <= pd.Timestamp(VAL_END))].reset_index(drop=True)

    print(f"Loading USD/JPY daily range {DEV_START} -> {VAL_END}...")
    daily_range = build_daily_range(SYMBOL, DEV_START, VAL_END)

    print("Building panel...")
    panel = build_panel(vix, daily_range)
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
        print("\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind)")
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
        hypothesis_id="FXGOLD_USDJPY_UU_vix_forward_range",
        description="VIX level (day t) vs. USD/JPY's own forward daily range (next available trading day) -- "
                    "a cross-asset volatility-spillover MAGNITUDE test, structurally distinct from Hypothesis "
                    "C's own already-closed VIX-vs-DIRECTION test (decisively wrong-signed). Directly mirrors "
                    "MNQ's own already-SUPPORTED Hypothesis XXXX construction (RESEARCH_RULES.md 0.11) -- a deliberate "
                    "strategic pivot from direction-forecasting to magnitude-forecasting, following this "
                    "project's own strongest, most repeatedly-validated finding pattern across either track.",
        parameters={"dev_start": DEV_START, "dev_end": DEV_END, "val_start": VAL_START, "val_end": VAL_END,
                    "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass)},
        fold_or_split="dev_2008_2021_then_validation_2022_2024",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="daily_ols_residual",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
