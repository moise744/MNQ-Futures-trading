"""FX & XAU/USD track, EUR/USD Phase 5 -- Hypothesis S: April
calendar-month seasonality.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_S_PREREGISTRATION.md`. Closes the
final known coverage gap (EUR/USD and GBP/USD were never tested for this
calendar effect, only USD/JPY was, Hypothesis E -- a decisive dev-block
rejection). A generalized "April is seasonally dollar-strong" test, sign
flipped for EUR/USD's own USD-per-EUR quoting convention.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_eurusd_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "eurusd"
BLOCK_SIZE = 5

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily_returns(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.date
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"])
    close_arr = daily["close"].to_numpy()
    log_close = np.log(close_arr)
    daily["daily_ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    daily["month"] = pd.to_datetime(daily["date_only"]).dt.month
    return daily.dropna(subset=["daily_ret"])


def run_gate(daily: pd.DataFrame, label: str):
    april = daily[daily["month"] == 4]["daily_ret"].tolist()
    non_april = daily[daily["month"] != 4]["daily_ret"].tolist()
    n_aprils = daily[daily["month"] == 4]["date_only"].apply(lambda d: d.year).nunique()

    res = block_bootstrap_difference(
        april, non_april, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE,
        n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  April days: n={len(april)} (spanning {n_aprils} distinct years), mean={np.mean(april):+.6f}")
    print(f"  Non-April days: n={len(non_april)}, mean={np.mean(non_april):+.6f}")
    print(f"  Difference (April - non-April): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res, n_aprils


def main():
    print("Loading EUR/USD daily closes for calendar-month seasonality test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_daily = build_daily_returns(DEV_START, DEV_END)
    dev_res, dev_n_aprils = run_gate(dev_daily, "Development 2008-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate < 0  # predicted NEGATIVE
    gate1_pass = gate1_significant and gate1_correctly_signed

    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_daily = build_daily_returns(VAL_START, VAL_END)
    val_res, val_n_aprils = run_gate(val_daily, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed

    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed} "
          f"(only {val_n_aprils} distinct Aprils in this block -- small-sample caveat per pre-registration)")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_EURUSD_S RESULT: April vs non-April daily EUR/USD returns")
    print("=" * 78)
    print(f"Dev:  April n={len(dev_daily[dev_daily['month']==4])}, diff={dev_res.point_estimate:+.6f}, "
          f"p={dev_res.p_value:.4f}")
    print(f"Val:  April n={len(val_daily[val_daily['month']==4])}, diff={val_res.point_estimate:+.6f}, "
          f"p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_EURUSD_S {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    all_daily = pd.concat([dev_daily, val_daily])
    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_S_april_seasonality",
        description="April calendar-month daily return vs all-other-months daily return, EUR/USD -- "
                    "generalized 'April is seasonally dollar-strong' claim, mirrors USD/JPY-E exactly "
                    "(sign flipped for quoting convention), closes the final known coverage gap, "
                    "difference-of-means test via block_bootstrap_difference, raw-edge test only",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "block_size": BLOCK_SIZE,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=len(dev_daily),
        sharpe_ratio=None,
        return_series=dev_daily["daily_ret"].tolist(),
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
