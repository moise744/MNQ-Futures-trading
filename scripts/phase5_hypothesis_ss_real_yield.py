"""Phase 5 -- Hypothesis SS: Real (TIPS) Yield Changes vs. MNQ Forward Returns.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_SS_PREREGISTRATION.md` -- construction, decision
rule, and sample fixed before this script was run.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial

ALPHA = 0.05
DFII10_PATH = "data/external_macro/fred_dfii10.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20}
PRIMARY_HORIZON = "1d"
COST_PER_TRADE = 8.0  # session-standard MNQ round-trip cost assumption (consistent with materiality floor context)


def main():
    print("Loading real-yield (FRED DFII10) and MNQ daily closes...")
    dfii10 = pd.read_csv(DFII10_PATH)
    dfii10["date_only"] = pd.to_datetime(dfii10["observation_date"]).dt.date
    dfii10 = dfii10.sort_values("date_only")
    dfii10["real_yield_change"] = dfii10["DFII10"].diff()

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index()
    ts_col = daily.columns[0]
    daily["date_only"] = pd.to_datetime(daily[ts_col]).dt.date

    panel = daily[["date_only", "close"]].merge(
        dfii10[["date_only", "real_yield_change"]], on="date_only", how="inner"
    )
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["real_yield_change"])
    print(f"  {len(panel)} matched days")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    results = {}
    print("\n" + "=" * 78)
    print("GATE 1 -- correlation(real_yield_change, fwd_MNQ_return) at each horizon")
    print("=" * 78)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "real_yield_change"])
        res = block_bootstrap_correlation(sub["real_yield_change"].tolist(), sub[col].tolist(),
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
    print(f"HYPOTHESIS SS RESULT: real-yield change -> {PRIMARY_HORIZON} forward MNQ return")
    print("=" * 78)
    print(f"n={primary_res.n_observations}, r={primary_res.point_estimate:+.4f}, p={primary_res.p_value:.4f}")
    print(f"significant={significant}, correctly_signed(negative)={correctly_signed}")
    print(f"=== DECISION: H_SS {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    logged_series = primary_sub[f"fwd_ret_{PRIMARY_HORIZON}"].tolist()
    if supported:
        print("\n" + "=" * 78)
        print("GATE 2 -- implied trading rule, cost-net check")
        print("=" * 78)
        trade_side = -np.sign(primary_sub["real_yield_change"])  # short MNQ when real yields rise
        signed_return = trade_side * primary_sub[f"fwd_ret_{PRIMARY_HORIZON}"]
        gate2 = block_bootstrap_mean(signed_return.tolist(), block_size=1, n_bootstrap=5000, seed=0)
        print(f"n={gate2.n_observations}, mean={gate2.point_estimate:+.4f}, p={gate2.p_value:.4f}")
        print(f"vs assumed cost={COST_PER_TRADE}pt -> exceeds? {gate2.point_estimate > COST_PER_TRADE}")
        logged_series = signed_return.tolist()

    print("\n=== Secondary horizons (descriptive, not gating) ===")
    for label in ["5d", "20d"]:
        res, sub = results[label]
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_SS_real_yield_vs_mnq",
        description="Daily real (TIPS, DFII10) yield change vs forward MNQ return -- discount-rate mechanism "
                    "for long-duration Nasdaq-100 growth-tech valuations, distinct from the already-tested "
                    "nominal yield-curve-slope recession-signal candidate",
        parameters={"alpha": ALPHA, "primary_horizon": PRIMARY_HORIZON, "predicted_sign": "negative"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(logged_series),
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon=PRIMARY_HORIZON,
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
