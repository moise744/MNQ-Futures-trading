"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis BB: does broad dollar
strength (DTWEXBGS) fully explain USD/JPY's own "wrong-signed" VIX
relationship?

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_BB_PREREGISTRATION.md`. A genuinely
new statistical tool for this track -- multiple OLS regression / partial
correlation, decomposing Hypothesis C's own relationship using Hypothesis
AA's own broad-dollar covariate.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm

from engine.fx_corpus import load_range, resample
from engine.fxgold_usdjpy_variant_budget import log_trial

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
    dxy["dxy_ret"] = np.r_[log_dxy[1:] - log_dxy[:-1], [np.nan]]

    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.date
    daily = daily.sort_values("date_only").reset_index(drop=True).dropna(subset=["close"])
    log_close = np.log(daily["close"].to_numpy())
    daily["usdjpy_fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]

    panel = vix[["date_only", "vix_change"]].merge(
        dxy[["date_only", "dxy_ret"]], on="date_only", how="inner"
    ).merge(
        daily[["date_only", "usdjpy_fwd_ret"]], on="date_only", how="inner"
    )
    panel = panel[(panel["date_only"] >= pd.to_datetime(start).date()) &
                   (panel["date_only"] <= pd.to_datetime(end).date())]
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["vix_change", "dxy_ret", "usdjpy_fwd_ret"])
    return panel


def run_gate(panel: pd.DataFrame, label: str):
    X = sm.add_constant(panel[["vix_change", "dxy_ret"]])
    y = panel["usdjpy_fwd_ret"]
    model = sm.OLS(y, X).fit()

    vix_coef = model.params["vix_change"]
    vix_p = model.pvalues["vix_change"]
    dxy_coef = model.params["dxy_ret"]
    dxy_p = model.pvalues["dxy_ret"]

    print(f"\n--- {label} ---")
    print(f"  n={len(panel)}")
    print(f"  vix_change coef={vix_coef:+.6f}, p={vix_p:.4f}")
    print(f"  dxy_ret    coef={dxy_coef:+.6f}, p={dxy_p:.4f}")
    print(f"  R-squared={model.rsquared:.4f}")

    if vix_p >= 0.05:
        outcome = "FULLY EXPLAINED (vix_change not significant once dxy_ret is controlled for)"
    elif vix_coef < 0:
        outcome = "RESIDUAL JPY-SPECIFIC SAFE-HAVEN EFFECT (significant, classic negative direction)"
    else:
        outcome = "RESIDUAL SAME-DIRECTION EFFECT (significant, still positive)"
    print(f"  Outcome: {outcome}")

    return model, vix_coef, vix_p, dxy_coef, dxy_p, outcome


def main():
    print("Loading VIX, broad dollar index (DTWEXBGS), and USD/JPY daily closes for decomposition test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(DEV_START, DEV_END)
    dev_model, dev_vix_coef, dev_vix_p, dev_dxy_coef, dev_dxy_p, dev_outcome = run_gate(
        dev_panel, "Development 2008-2021"
    )

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_panel = build_panel(VAL_START, VAL_END)
    val_model, val_vix_coef, val_vix_p, val_dxy_coef, val_dxy_p, val_outcome = run_gate(
        val_panel, "Validation 2022-2024"
    )

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_USDJPY_BB RESULT: USDJPY fwd return ~ vix_change + dxy_ret (OLS)")
    print("=" * 78)
    print(f"Dev:  vix_change coef={dev_vix_coef:+.6f}, p={dev_vix_p:.4f} -- {dev_outcome}")
    print(f"Val:  vix_change coef={val_vix_coef:+.6f}, p={val_vix_p:.4f} -- {val_outcome}")

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_BB_dxy_controlled_vix_decomposition",
        description="OLS decomposition: USDJPY forward 1-day return ~ vix_change + dxy_ret (broad dollar "
                    "index's own contemporaneous forward return) -- tests whether Hypothesis AA's own broad "
                    "dollar-dominance effect fully explains Hypothesis C's own wrong-signed USDJPY-VIX "
                    "relationship, a genuinely new statistical tool (multiple regression) for this track, "
                    "explicitly a decomposition/explanatory analysis, not a forecasting-usable signal",
        parameters={
            "dev_vix_coef": float(dev_vix_coef), "dev_vix_p": float(dev_vix_p),
            "dev_dxy_coef": float(dev_dxy_coef), "dev_dxy_p": float(dev_dxy_p),
            "dev_outcome": dev_outcome,
            "val_vix_coef": float(val_vix_coef), "val_vix_p": float(val_vix_p),
            "val_dxy_coef": float(val_dxy_coef), "val_dxy_p": float(val_dxy_p),
            "val_outcome": val_outcome,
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
