"""FX & XAU/USD track, EUR/USD Phase 5 -- Hypothesis I: equity-selloff
risk-currency barometer.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_I_PREREGISTRATION.md`. Predictor is
MNQ (CME Micro E-mini Nasdaq-100), reused as a broad US-equity-index proxy
(data only, never as a conclusion -- RESEARCH_RULES.md 0.11/0.12), mirroring
USD/JPY-N's own infrastructure but testing a genuinely different,
EUR-appropriate mechanism (risk-currency selloff, not carry-funding
unwind) -- not a re-specification of N's own result (0.7).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_eurusd_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "eurusd"
BLOCK_SIZE = 5
# Reused verbatim from USD/JPY-N's own pre-registration -- a property of MNQ's
# own dev-block distribution alone, not pair-specific, so not re-derived here.
FROZEN_MNQ_THRESHOLD = -0.015793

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


def build_fx_daily_returns(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"])
    close_arr = daily["close"].to_numpy()
    log_close = np.log(close_arr)
    daily["fx_ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    daily = daily.dropna(subset=["fx_ret"]).reset_index(drop=True)
    return daily[["date_only", "fx_ret"]]


def build_merged(start: str, end: str):
    mnq = build_mnq_daily_returns(start, end)
    fx = build_fx_daily_returns(start, end)

    fx = fx.sort_values("date_only").reset_index(drop=True)
    mnq = mnq.sort_values("date_only").reset_index(drop=True)

    merged = pd.merge_asof(
        mnq, fx.rename(columns={"date_only": "fx_date", "fx_ret": "fwd_fx_ret"}),
        left_on="date_only", right_on="fx_date", direction="forward", allow_exact_matches=False,
    )
    merged = merged.dropna(subset=["fwd_fx_ret"]).reset_index(drop=True)
    merged["is_selloff"] = merged["mnq_ret"] <= FROZEN_MNQ_THRESHOLD
    return merged


def run_gate(merged: pd.DataFrame, label: str):
    group_a = merged[merged["is_selloff"]]["fwd_fx_ret"].tolist()
    group_b = merged[~merged["is_selloff"]]["fwd_fx_ret"].tolist()

    res = block_bootstrap_difference(
        group_a, group_b, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  Extreme-selloff days: n={len(group_a)}, mean fwd EUR/USD ret={np.mean(group_a):+.6f}")
    print(f"  Ordinary days: n={len(group_b)}, mean fwd EUR/USD ret={np.mean(group_b):+.6f}")
    print(f"  Difference (selloff - ordinary): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res


def main():
    print("Loading MNQ (equity-index proxy) and EUR/USD daily returns for equity-selloff "
          "risk-currency barometer test...")
    print(f"Using frozen MNQ selloff threshold from USD/JPY-N: {FROZEN_MNQ_THRESHOLD:+.6f}")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2020-2023)")
    print("=" * 78)
    dev_merged = build_merged(DEV_START, DEV_END)
    dev_res = run_gate(dev_merged, "Development 2020-2023")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate < 0  # predicted NEGATIVE
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2024), same frozen threshold, reported regardless of Gate 1")
    print("=" * 78)
    val_merged = build_merged(VAL_START, VAL_END)
    val_res = run_gate(val_merged, "Validation 2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_EURUSD_I RESULT: equity-selloff risk-currency barometer")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.6f}, p={dev_res.p_value:.4f}, n_selloff={dev_merged['is_selloff'].sum()}")
    print(f"Val:  diff={val_res.point_estimate:+.6f}, p={val_res.p_value:.4f}, n_selloff={val_merged['is_selloff'].sum()}")
    print(f"=== DECISION: FXGOLD_EURUSD_I {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_I_equity_selloff_risk_currency",
        description="MNQ (equity-index proxy) bottom-decile selloff day -> EUR/USD forward 1-day return, "
                    "block_bootstrap_difference -- risk-currency/flight-to-USD-safety mechanism, distinct "
                    "from USDJPY-N's own carry-funding-unwind mechanism, threshold reused verbatim from N "
                    "(not pair-specific), raw-edge test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "block_size": BLOCK_SIZE,
            "frozen_threshold": FROZEN_MNQ_THRESHOLD,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2020-2023 development block (MNQ-data-availability-driven, disclosed departure)",
        phase="5",
        n_bets=len(dev_merged),
        sharpe_ratio=None,
        return_series=dev_merged["fwd_fx_ret"].tolist(),
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
