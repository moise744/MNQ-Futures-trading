"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis N: equity-selloff
carry-unwind barometer.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_N_PREREGISTRATION.md`. Predictor is
MNQ (CME Micro E-mini Nasdaq-100), reused as a broad US-equity-index proxy
(data only, never as a conclusion -- RESEARCH_RULES.md 0.11/0.12), since FRED's own
equity-index series are licensing-restricted to a ~10-year rolling window
(disclosed RESEARCH_RULES.md 0.18 blocker, checked directly this session).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_usdjpy_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "usdjpy"
BLOCK_SIZE = 5
SELLOFF_PERCENTILE = 10.0  # bottom decile of MNQ daily returns

DEV_START, DEV_END = "2020-01-01", "2023-12-31"
VAL_START, VAL_END = "2024-01-01", "2024-12-31"


def build_mnq_daily_returns(start: str, end: str) -> pd.DataFrame:
    mnq = load_continuous_front_month(start=start, end=end, roll_adjust=True)
    mnq = mnq.reset_index().rename(columns={"ts_event": "timestamp"})
    daily = mnq.set_index("timestamp")["close"].resample("1D").last().dropna()
    daily = daily.to_frame("close")
    daily["date_only"] = pd.to_datetime(daily.index).tz_localize(None)
    daily = daily.reset_index(drop=True).sort_values("date_only").reset_index(drop=True)
    log_close = np.log(daily["close"].to_numpy())
    daily["mnq_ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    daily = daily.dropna(subset=["mnq_ret"]).reset_index(drop=True)
    return daily[["date_only", "mnq_ret"]]


def build_usdjpy_daily_returns(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"])
    close_arr = daily["close"].to_numpy()
    log_close = np.log(close_arr)
    daily["usdjpy_ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    daily = daily.dropna(subset=["usdjpy_ret"]).reset_index(drop=True)
    return daily[["date_only", "usdjpy_ret"]]


def build_merged(start: str, end: str, threshold: float | None):
    mnq = build_mnq_daily_returns(start, end)
    fx = build_usdjpy_daily_returns(start, end)

    # Predictor is MNQ day t; response is USD/JPY's forward 1-day return, i.e. the
    # first USD/JPY trading day strictly after MNQ day t's own calendar date.
    fx = fx.sort_values("date_only").reset_index(drop=True)
    mnq = mnq.sort_values("date_only").reset_index(drop=True)

    merged = pd.merge_asof(
        mnq, fx.rename(columns={"date_only": "fx_date", "usdjpy_ret": "fwd_usdjpy_ret"}),
        left_on="date_only", right_on="fx_date", direction="forward", allow_exact_matches=False,
    )
    merged = merged.dropna(subset=["fwd_usdjpy_ret"]).reset_index(drop=True)

    if threshold is None:
        threshold = float(np.percentile(merged["mnq_ret"], SELLOFF_PERCENTILE))
    merged["is_selloff"] = merged["mnq_ret"] <= threshold
    return merged, threshold


def run_gate(merged: pd.DataFrame, label: str):
    group_a = merged[merged["is_selloff"]]["fwd_usdjpy_ret"].tolist()
    group_b = merged[~merged["is_selloff"]]["fwd_usdjpy_ret"].tolist()

    res = block_bootstrap_difference(
        group_a, group_b, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  Extreme-selloff days: n={len(group_a)}, mean fwd USD/JPY ret={np.mean(group_a):+.6f}")
    print(f"  Ordinary days: n={len(group_b)}, mean fwd USD/JPY ret={np.mean(group_b):+.6f}")
    print(f"  Difference (selloff - ordinary): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res


def main():
    print("Loading MNQ (equity-index proxy) and USD/JPY daily returns for equity-selloff "
          "carry-unwind barometer test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2020-2023)")
    print("=" * 78)
    dev_merged, threshold = build_merged(DEV_START, DEV_END, threshold=None)
    print(f"Frozen selloff threshold (10th pctile of dev-block MNQ daily returns): {threshold:+.6f}")
    dev_res = run_gate(dev_merged, "Development 2020-2023")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate < 0  # predicted NEGATIVE
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2024), same frozen threshold, reported regardless of Gate 1")
    print("=" * 78)
    val_merged, _ = build_merged(VAL_START, VAL_END, threshold=threshold)
    val_res = run_gate(val_merged, "Validation 2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_USDJPY_N RESULT: equity-selloff carry-unwind barometer")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.6f}, p={dev_res.p_value:.4f}, n_selloff={dev_merged['is_selloff'].sum()}")
    print(f"Val:  diff={val_res.point_estimate:+.6f}, p={val_res.p_value:.4f}, n_selloff={val_merged['is_selloff'].sum()}")
    print(f"=== DECISION: FXGOLD_USDJPY_N {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_N_equity_selloff_carry_unwind",
        description="MNQ (equity-index proxy) bottom-decile selloff day -> USD/JPY forward 1-day return, "
                    "block_bootstrap_difference -- carry-trade-funding/margin-liquidation risk-barometer "
                    "mechanism (seed #61), genuinely new predictor family (equity-index extreme moves), "
                    "raw-edge test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "block_size": BLOCK_SIZE,
            "selloff_percentile": SELLOFF_PERCENTILE, "frozen_threshold": threshold,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2020-2023 development block (MNQ-data-availability-driven, disclosed departure)",
        phase="5",
        n_bets=len(dev_merged),
        sharpe_ratio=None,
        return_series=dev_merged["fwd_usdjpy_ret"].tolist(),
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
