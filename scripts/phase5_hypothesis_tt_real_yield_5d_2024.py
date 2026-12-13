"""Phase 5 -- Hypothesis TT: Real Yield Change, 5-Day Horizon, 2024 Validation Block.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_TT_PREREGISTRATION.md` -- tests Hypothesis SS's
own secondary 5-day observation, genuinely out-of-sample on the untouched
2024 validation block.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial

ALPHA = 0.05
DFII10_PATH = "data/external_macro/fred_dfii10.csv"


def main():
    print("Loading real-yield (FRED DFII10) and MNQ daily closes, 2024 validation block ONLY...")
    dfii10 = pd.read_csv(DFII10_PATH)
    dfii10["date_only"] = pd.to_datetime(dfii10["observation_date"]).dt.date
    dfii10 = dfii10.sort_values("date_only")
    dfii10["real_yield_change"] = dfii10["DFII10"].diff()

    minute = load_continuous_front_month(start=date(2024, 1, 1), end=date(2024, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index()
    ts_col = daily.columns[0]
    daily["date_only"] = pd.to_datetime(daily[ts_col]).dt.date

    panel = daily[["date_only", "close"]].merge(
        dfii10[["date_only", "real_yield_change"]], on="date_only", how="inner"
    )
    panel = panel.sort_values("date_only").reset_index(drop=True)
    panel = panel.dropna(subset=["real_yield_change"])
    print(f"  {len(panel)} matched 2024 days")

    close_arr = panel["close"].to_numpy()
    h = 5
    panel["fwd_ret_5d"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]
    sub = panel.dropna(subset=["fwd_ret_5d", "real_yield_change"])

    res = block_bootstrap_correlation(sub["real_yield_change"].tolist(), sub["fwd_ret_5d"].tolist(),
                                       block_size=5, n_bootstrap=5000, seed=0)

    significant = res.p_value < ALPHA
    correctly_signed = res.point_estimate < 0
    supported = significant and correctly_signed

    print("\n" + "=" * 78)
    print("HYPOTHESIS TT RESULT: real-yield change -> 5d forward MNQ return, 2024 validation block")
    print("=" * 78)
    print(f"n={res.n_observations}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    print(f"significant={significant}, correctly_signed(negative)={correctly_signed}")
    print(f"=== DECISION: H_TT {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Comparison to SS (2020-2023 dev, 5d secondary observation) ===")
    print(f"{'':<30}{'n':>6}{'r':>10}{'p':>10}")
    print(f"{'SS (2020-2023 dev, 5d)':<30}{954:>6}{-0.0731:>10.4f}{0.0420:>10.4f}")
    print(f"{'TT (2024 validation, 5d)':<30}{res.n_observations:>6}{res.point_estimate:>10.4f}{res.p_value:>10.4f}")

    trial = log_trial(
        hypothesis_id="H_TT_real_yield_5d_2024_validation",
        description="Real (TIPS, DFII10) yield change vs 5-day forward MNQ return -- Hypothesis SS's own "
                    "secondary, non-gating observation, tested fresh and independently on the untouched 2024 "
                    "validation block, following the Hypothesis T / QQ precedent",
        parameters={"alpha": ALPHA, "horizon": "5d", "predicted_sign": "negative"},
        fold_or_split="2024 validation block",
        phase="5",
        n_bets=res.n_observations,
        sharpe_ratio=None,
        return_series=sub["fwd_ret_5d"].tolist(),
        return_series_horizon="5d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
