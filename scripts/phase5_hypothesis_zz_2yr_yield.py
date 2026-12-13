"""Phase 5 -- Hypothesis ZZ: 2-Year Treasury Yield Changes vs. MNQ Forward Returns.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_ZZ_PREREGISTRATION.md` -- construction, decision
rule, and sample fixed before this script was run.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial

ALPHA = 0.05
DGS2_PATH = "data/external_macro/fred_dgs2.csv"
HORIZONS = {"1d": 1, "5d": 5}
PRIMARY_HORIZON = "1d"


def main():
    print("Loading 2yr Treasury yield (FRED DGS2) and MNQ daily closes...")
    dgs2 = pd.read_csv(DGS2_PATH)
    dgs2["date_only"] = pd.to_datetime(dgs2["observation_date"]).dt.date
    dgs2 = dgs2.sort_values("date_only")
    dgs2["yield_2y_change"] = pd.to_numeric(dgs2["DGS2"], errors="coerce").diff()

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index()
    ts_col = daily.columns[0]
    daily["date_only"] = pd.to_datetime(daily[ts_col]).dt.date

    panel = daily[["date_only", "close"]].merge(
        dgs2[["date_only", "yield_2y_change"]], on="date_only", how="inner"
    )
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["yield_2y_change"])
    print(f"  {len(panel)} matched days")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    results = {}
    print("\n" + "=" * 78)
    print("GATE 1 -- correlation(yield_2y_change, fwd_MNQ_return) at each horizon")
    print("=" * 78)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "yield_2y_change"])
        res = block_bootstrap_correlation(sub["yield_2y_change"].tolist(), sub[col].tolist(),
                                           block_size=max(h, 1), n_bootstrap=5000, seed=0)
        results[label] = (res, sub)
        marker = " <== PRIMARY" if label == PRIMARY_HORIZON else ""
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]{marker}")

    primary_res, primary_sub = results[PRIMARY_HORIZON]
    significant = primary_res.p_value < ALPHA
    correctly_signed = primary_res.point_estimate < 0
    supported = significant and correctly_signed

    print("\n" + "=" * 78)
    print(f"HYPOTHESIS ZZ RESULT: 2yr yield change -> {PRIMARY_HORIZON} forward MNQ return")
    print("=" * 78)
    print(f"n={primary_res.n_observations}, r={primary_res.point_estimate:+.4f}, p={primary_res.p_value:.4f}")
    print(f"significant={significant}, correctly_signed(negative)={correctly_signed}")
    print(f"=== DECISION: H_ZZ {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="H_ZZ_2yr_yield_vs_mnq",
        description="Daily 2-year Treasury yield (DGS2) change vs forward MNQ return -- near-term Fed "
                    "policy-rate-expectations channel, distinct from the already-tested 10yr real-yield "
                    "(SS/TT) and curve-slope candidates",
        parameters={"alpha": ALPHA, "primary_horizon": PRIMARY_HORIZON, "predicted_sign": "negative"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=primary_res.n_observations,
        sharpe_ratio=None,
        return_series=primary_sub[f"fwd_ret_{PRIMARY_HORIZON}"].tolist(),
        return_series_horizon=PRIMARY_HORIZON,
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
