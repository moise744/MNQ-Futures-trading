"""FX & XAU/USD track, EUR/USD Phase 5 -- Hypothesis R: Broad Dollar Index
(DTWEXBGS) momentum/persistence.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_R_PREREGISTRATION.md`. Closes a
genuine gap (EUR/USD and GBP/USD were never tested for this channel, only
USD/JPY was, Hypothesis F -- a correctly-signed near-miss, p=0.0628).
Mirrors USD/JPY-F's own construction exactly, sign flipped for EUR/USD's
own USD-per-EUR quoting convention.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample
from engine.fxgold_eurusd_variant_budget import log_trial

ALPHA = 0.05
DXY_PATH = "data/external_macro/fred_dtwexbgs.csv"
SYMBOL = "eurusd"
HORIZONS = {"1d": 1, "5d": 5, "10d": 10}
PRIMARY_HORIZON = "1d"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_panel(start: str, end: str) -> pd.DataFrame:
    dxy = pd.read_csv(DXY_PATH)
    dxy.columns = [c.strip() for c in dxy.columns]
    date_col = "observation_date" if "observation_date" in dxy.columns else dxy.columns[0]
    value_col = "DTWEXBGS" if "DTWEXBGS" in dxy.columns else dxy.columns[1]
    dxy["date_only"] = pd.to_datetime(dxy[date_col]).dt.date
    dxy = dxy.sort_values("date_only")
    dxy[value_col] = pd.to_numeric(dxy[value_col], errors="coerce")
    dxy["dxy_change"] = dxy[value_col].diff()

    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.date

    panel = daily[["date_only", "close"]].merge(
        dxy[["date_only", "dxy_change"]], on="date_only", how="inner"
    )
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["dxy_change", "close"])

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
        sub = panel.dropna(subset=[col, "dxy_change"])
        res = block_bootstrap_correlation(
            sub["dxy_change"].tolist(), sub[col].tolist(),
            block_size=max(h, 1), n_bootstrap=5000, seed=0,
        )
        results[hlabel] = (res, sub)
        marker = " <== PRIMARY" if hlabel == PRIMARY_HORIZON else ""
        print(f"  {hlabel}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]{marker}")
    return results


def main():
    print("Loading broad dollar index (FRED DTWEXBGS) and EUR/USD daily closes...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_panel = build_panel(DEV_START, DEV_END)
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
    val_panel = build_panel(VAL_START, VAL_END)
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
    print("HYPOTHESIS FXGOLD_EURUSD_R RESULT: DTWEXBGS change -> 1d forward EUR/USD log return")
    print("=" * 78)
    print(f"Dev:  n={primary_res.n_observations}, r={primary_res.point_estimate:+.4f}, p={primary_res.p_value:.4f}")
    print(f"Val:  n={val_primary_res.n_observations}, r={val_primary_res.point_estimate:+.4f}, "
          f"p={val_primary_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_EURUSD_R {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_R_dtwexbgs_momentum",
        description="Daily broad dollar index (DTWEXBGS) change vs 1-day forward EUR/USD log return -- "
                    "self-referential dollar-momentum/persistence channel, mirrors USD/JPY-F exactly, closes "
                    "a genuine gap (EUR/USD and GBP/USD never tested for this channel), reused data source "
                    "per RESEARCH_RULES.md 0.11 (data reuse only, no result transfer per 0.12), raw-edge test",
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
