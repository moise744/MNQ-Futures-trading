"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis H: extreme
single-day move reversal -- third and final leg of this replication
(USD/JPY Hypothesis L, EUR/USD Hypothesis H).

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_H_PREREGISTRATION.md`, threshold
frozen fresh from GBP/USD's own development-block data.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
from engine.fx_corpus import load_range, resample
from engine.fxgold_gbpusd_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "gbpusd"
PCTILE_THRESHOLD = 99.0
FWD_DAYS = 5

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily_returns(start: str, end: str) -> pd.DataFrame:
    load_start = max(pd.to_datetime(start) - pd.Timedelta(days=14), pd.Timestamp("2008-01-01"))
    minute = load_range(SYMBOL, str(load_start), str(pd.to_datetime(end) + pd.Timedelta(days=14)))
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"])
    close_arr = daily["close"].to_numpy()
    log_close = np.log(close_arr)
    daily["daily_ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    daily[f"fwd_ret_{FWD_DAYS}d"] = np.r_[log_close[FWD_DAYS:] - log_close[:-FWD_DAYS], [np.nan] * FWD_DAYS]
    return daily.dropna(subset=["daily_ret"])


def restrict_to_window(daily: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    return daily[(daily["date_only"] >= pd.to_datetime(start)) & (daily["date_only"] <= pd.to_datetime(end))]


def main():
    print("Loading GBP/USD daily returns for extreme-move-reversal test...")
    full_daily = build_daily_returns(DEV_START, VAL_END)

    dev_daily = restrict_to_window(full_daily, DEV_START, DEV_END)
    threshold = np.percentile(dev_daily["daily_ret"].abs(), PCTILE_THRESHOLD)
    print(f"\nThreshold (frozen from GBP/USD's own dev block, {PCTILE_THRESHOLD}th percentile of |daily_ret|): "
          f"{threshold:.5f}")

    print("\n" + "=" * 78)
    print(f"GATE 1 -- Development block ({DEV_START} to {DEV_END})")
    print("=" * 78)
    dev_extreme = dev_daily[dev_daily["daily_ret"].abs() > threshold].dropna(subset=[f"fwd_ret_{FWD_DAYS}d"])
    print(f"  {len(dev_extreme)} qualifying extreme days (out of {len(dev_daily)} total)")
    dev_res = block_bootstrap_correlation(
        dev_extreme["daily_ret"].tolist(), dev_extreme[f"fwd_ret_{FWD_DAYS}d"].tolist(),
        block_size=1, n_bootstrap=5000, seed=0,
    )
    print(f"  r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}, "
          f"CI=[{dev_res.ci_low:+.4f},{dev_res.ci_high:+.4f}]")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate < 0  # predicted NEGATIVE
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print(f"GATE 2 -- Validation block ({VAL_START} to {VAL_END}), same frozen threshold, reported for transparency")
    print("=" * 78)
    val_daily = restrict_to_window(full_daily, VAL_START, VAL_END)
    val_extreme = val_daily[val_daily["daily_ret"].abs() > threshold].dropna(subset=[f"fwd_ret_{FWD_DAYS}d"])
    print(f"  {len(val_extreme)} qualifying extreme days (out of {len(val_daily)} total)")
    if len(val_extreme) <= 2:
        print("  NOTE: sample size <=2 -- any correlation computed here is a mathematical artifact, "
              "not a meaningful statistical result (pre-committed disclosure, see pre-registration Sec 5).")
    val_res = block_bootstrap_correlation(
        val_extreme["daily_ret"].tolist(), val_extreme[f"fwd_ret_{FWD_DAYS}d"].tolist(),
        block_size=1, n_bootstrap=5000, seed=0,
    )
    print(f"  r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}, "
          f"CI=[{val_res.ci_low:+.4f},{val_res.ci_high:+.4f}]")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_H RESULT: extreme-day signed return -> 5d forward GBP/USD log return")
    print("=" * 78)
    print(f"Dev:  n={dev_res.n_observations}, r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}")
    print(f"Val:  n={val_res.n_observations}, r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_GBPUSD_H {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_H_extreme_move_reversal",
        description="Extreme single-day move (top 1% |return|, GBP/USD's own dev-block-frozen threshold) "
                    "signed return vs 5-day forward GBP/USD log return -- third/final leg of this replication "
                    "(USD/JPY Hypothesis L, EUR/USD Hypothesis H), raw-edge test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "pctile_threshold": PCTILE_THRESHOLD,
            "fwd_days": FWD_DAYS, "frozen_threshold": float(threshold),
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split=f"{DEV_START}..{DEV_END} development block",
        phase="5",
        n_bets=dev_res.n_observations,
        sharpe_ratio=None,
        return_series=dev_extreme[f"fwd_ret_{FWD_DAYS}d"].tolist(),
        return_series_horizon="5d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
