"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis FF: forecasting-usable
OLS decomposition -- VIX changes and dollar momentum vs. forward USD/JPY
return.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_FF_PREREGISTRATION.md`. Unlike
Hypothesis BB's own diagnostic same-window `dxy_ret` covariate, `dxy_mom`
here is the dollar index's own ALREADY-REALIZED prior-period return, fully
known at decision time -- a genuinely forecasting-usable construction.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from engine.fx_corpus import load_range, resample
from engine.fxgold_usdjpy_variant_budget import log_trial

ALPHA = 0.05
VIX_PATH = "data/external_macro/fred_vixcls.csv"
DXY_PATH = "data/external_macro/fred_dtwexbgs.csv"
SYMBOL = "usdjpy"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_panel(start: str, end: str) -> pd.DataFrame:
    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["observation_date"]).dt.date
    vix = vix.sort_values("date_only")
    vix["VIXCLS"] = pd.to_numeric(vix["VIXCLS"], errors="coerce")
    vix["vix_change"] = vix["VIXCLS"].diff()

    dxy = pd.read_csv(DXY_PATH)
    dxy["date_only"] = pd.to_datetime(dxy["observation_date"]).dt.date
    dxy = dxy.sort_values("date_only").reset_index(drop=True)
    dxy["DTWEXBGS"] = pd.to_numeric(dxy["DTWEXBGS"], errors="coerce")
    log_dxy = np.log(dxy["DTWEXBGS"].to_numpy())
    # dxy_mom[t] = ln(DTWEXBGS[t]) - ln(DTWEXBGS[t-1]) -- already-realized,
    # known at time t (NOT a same-window/forward covariate like BB's dxy_ret).
    dxy["dxy_mom"] = np.r_[[np.nan], log_dxy[1:] - log_dxy[:-1]]

    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.date
    daily = daily.sort_values("date_only").reset_index(drop=True).dropna(subset=["close"])
    log_close = np.log(daily["close"].to_numpy())
    daily["usdjpy_fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]

    panel = vix[["date_only", "vix_change"]].merge(
        dxy[["date_only", "dxy_mom"]], on="date_only", how="inner"
    ).merge(
        daily[["date_only", "usdjpy_fwd_ret"]], on="date_only", how="inner"
    )
    panel = panel[(panel["date_only"] >= pd.to_datetime(start).date()) &
                   (panel["date_only"] <= pd.to_datetime(end).date())]
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["vix_change", "dxy_mom", "usdjpy_fwd_ret"])
    return panel


def run_gate(panel: pd.DataFrame, label: str):
    X = sm.add_constant(panel[["vix_change", "dxy_mom"]])
    y = panel["usdjpy_fwd_ret"]
    model = sm.OLS(y, X).fit()

    vix_coef = model.params["vix_change"]
    vix_p = model.pvalues["vix_change"]
    dxy_coef = model.params["dxy_mom"]
    dxy_p = model.pvalues["dxy_mom"]

    print(f"\n--- {label} ---")
    print(f"  n={len(panel)}")
    print(f"  vix_change coef={vix_coef:+.6f}, p={vix_p:.4f}")
    print(f"  dxy_mom    coef={dxy_coef:+.6f}, p={dxy_p:.4f}")
    print(f"  R-squared={model.rsquared:.4f}")

    if vix_p >= 0.05:
        vix_outcome = "DOLLAR-MOMENTUM EXPLAINS IT (vix_change not significant once dxy_mom is included)"
    else:
        vix_outcome = "RESIDUAL VIX EFFECT (vix_change remains significant)"
    print(f"  vix_change outcome: {vix_outcome}")

    # Primary raw-edge test: does dxy_mom itself forecast usdjpy_fwd_ret?
    r_check, p_check = stats.pearsonr(panel["dxy_mom"], panel["usdjpy_fwd_ret"])
    print(f"  (cross-check) univariate dxy_mom vs usdjpy_fwd_ret: r={r_check:+.4f}, p={p_check:.4f}")

    return model, vix_coef, vix_p, dxy_coef, dxy_p, vix_outcome


def main():
    print("Loading VIX, broad dollar index (DTWEXBGS), and USD/JPY daily closes for forecasting-usable decomposition...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(DEV_START, DEV_END)
    dev_model, dev_vix_coef, dev_vix_p, dev_dxy_coef, dev_dxy_p, dev_vix_outcome = run_gate(
        dev_panel, "Development 2008-2021"
    )
    gate1_significant = dev_dxy_p < ALPHA
    gate1_correctly_signed = dev_dxy_coef > 0  # predicted POSITIVE (dollar momentum persists)
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1 (dxy_mom primary test): significant={gate1_significant}, "
          f"correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_panel = build_panel(VAL_START, VAL_END)
    val_model, val_vix_coef, val_vix_p, val_dxy_coef, val_dxy_p, val_vix_outcome = run_gate(
        val_panel, "Validation 2022-2024"
    )
    gate2_significant = val_dxy_p < ALPHA
    gate2_correctly_signed = val_dxy_coef > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2 (dxy_mom primary test): significant={gate2_significant}, "
          f"correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_USDJPY_FF RESULT: USDJPY fwd return ~ vix_change + dxy_mom (OLS, forecasting-usable)")
    print("=" * 78)
    print(f"Dev:  dxy_mom coef={dev_dxy_coef:+.6f}, p={dev_dxy_p:.4f} -- {dev_vix_outcome}")
    print(f"Val:  dxy_mom coef={val_dxy_coef:+.6f}, p={val_dxy_p:.4f} -- {val_vix_outcome}")
    print(f"=== DECISION: FXGOLD_USDJPY_FF {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_FF_dxy_momentum_forecasting",
        description="OLS: USDJPY forward 1-day return ~ vix_change + dxy_mom (broad dollar index's own "
                    "ALREADY-REALIZED prior-period return, fully known at decision time) -- a genuinely "
                    "forecasting-usable version of the BB decomposition, primary test is whether dxy_mom "
                    "itself forecasts USDJPY's forward return, secondary is whether vix_change survives",
        parameters={
            "alpha": ALPHA, "predicted_sign_dxy_mom": "positive",
            "dev_vix_coef": float(dev_vix_coef), "dev_vix_p": float(dev_vix_p),
            "dev_dxy_coef": float(dev_dxy_coef), "dev_dxy_p": float(dev_dxy_p),
            "val_vix_coef": float(val_vix_coef), "val_vix_p": float(val_vix_p),
            "val_dxy_coef": float(val_dxy_coef), "val_dxy_p": float(val_dxy_p),
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=len(dev_panel),
        sharpe_ratio=None,
        return_series=dev_panel["usdjpy_fwd_ret"].tolist(),
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
