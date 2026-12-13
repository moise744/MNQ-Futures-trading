"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis V: US 10Y-2Y
Treasury Yield Curve Slope vs. Forward GBP/USD Returns.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_V_PREREGISTRATION.md`. The third
and final leg of the yield-curve-slope replication (USD/JPY-W a
dev-fail/validation-pass shape, EUR/USD-V the opposite emphasis, neither
agreeing with the other). Mirrors both prior legs' own construction
exactly, sign matching EUR/USD-V's own convention.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample
from engine.fxgold_gbpusd_variant_budget import log_trial

ALPHA = 0.05
DGS10_PATH = "data/external_macro/fred_dgs10.csv"
DGS2_PATH = "data/external_macro/fred_dgs2.csv"
SYMBOL = "gbpusd"
HORIZONS = {"1d": 1, "5d": 5, "10d": 10}
PRIMARY_HORIZON = "1d"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"
# 2025-01-01 onward is the reserved one-shot holdout -- NOT loaded here.


def build_slope() -> pd.DataFrame:
    dgs10 = pd.read_csv(DGS10_PATH)
    dgs10["date_only"] = pd.to_datetime(dgs10["observation_date"]).dt.date
    dgs10["DGS10"] = pd.to_numeric(dgs10["DGS10"], errors="coerce")

    dgs2 = pd.read_csv(DGS2_PATH)
    dgs2["date_only"] = pd.to_datetime(dgs2["observation_date"]).dt.date
    dgs2["DGS2"] = pd.to_numeric(dgs2["DGS2"], errors="coerce")

    merged = dgs10[["date_only", "DGS10"]].merge(dgs2[["date_only", "DGS2"]], on="date_only", how="inner")
    merged = merged.sort_values("date_only").dropna(subset=["DGS10", "DGS2"])
    merged["slope"] = merged["DGS10"] - merged["DGS2"]
    merged["slope_change"] = merged["slope"].diff()
    return merged


def build_panel(slope: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.date

    panel = daily[["date_only", "close"]].merge(
        slope[["date_only", "slope_change"]], on="date_only", how="inner"
    )
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["slope_change", "close"])

    close_arr = panel["close"].to_numpy()
    log_close = np.log(close_arr)
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[log_close[h:] - log_close[:-h], [np.nan] * h]
    return panel


def run_gate(panel: pd.DataFrame, label: str) -> dict:
    results = {}
    print(f"\n--- {label} ---")
    for hlabel, h in HORIZONS.items():
        col = f"fwd_ret_{hlabel}"
        sub = panel.dropna(subset=[col, "slope_change"])
        res = block_bootstrap_correlation(
            sub["slope_change"].tolist(), sub[col].tolist(),
            block_size=max(h, 1), n_bootstrap=5000, seed=0,
        )
        results[hlabel] = (res, sub)
        marker = " <== PRIMARY" if hlabel == PRIMARY_HORIZON else ""
        print(f"  {hlabel}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]{marker}")
    return results


def main():
    print("Loading 10yr and 2yr Treasury yields (FRED DGS10, DGS2) and computing curve slope (10yr-2yr)...")
    slope = build_slope()

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(slope, DEV_START, DEV_END)
    print(f"  {len(dev_panel)} matched days")
    dev_results = run_gate(dev_panel, "Development 2008-2021")

    primary_res, primary_sub = dev_results[PRIMARY_HORIZON]
    gate1_significant = primary_res.p_value < ALPHA
    gate1_correctly_signed = primary_res.point_estimate < 0  # predicted NEGATIVE
    gate1_pass = gate1_significant and gate1_correctly_signed

    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_panel = build_panel(slope, VAL_START, VAL_END)
    print(f"  {len(val_panel)} matched days")
    val_results = run_gate(val_panel, "Validation 2022-2024")

    val_primary_res, val_primary_sub = val_results[PRIMARY_HORIZON]
    gate2_significant = val_primary_res.p_value < ALPHA
    gate2_correctly_signed = val_primary_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed

    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_V RESULT: yield curve slope (DGS10-DGS2) change -> 1d forward GBP/USD log return")
    print("=" * 78)
    print(f"Dev:  n={primary_res.n_observations}, r={primary_res.point_estimate:+.4f}, p={primary_res.p_value:.4f}")
    print(f"Val:  n={val_primary_res.n_observations}, r={val_primary_res.point_estimate:+.4f}, "
          f"p={val_primary_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_GBPUSD_V {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_V_yield_curve_slope",
        description="Daily 10yr-2yr Treasury yield curve slope (DGS10-DGS2) change vs 1-day forward GBP/USD "
                    "log return -- 3rd/final leg of the replication with USD/JPY-W and EUR/USD-V, raw-edge "
                    "test",
        parameters={
            "alpha": ALPHA, "primary_horizon": PRIMARY_HORIZON, "predicted_sign": "negative",
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=primary_res.n_observations,
        sharpe_ratio=None,
        return_series=primary_sub[f"fwd_ret_{PRIMARY_HORIZON}"].tolist(),
        return_series_horizon=PRIMARY_HORIZON,
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
