"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis Q: Monday day-of-week
effect.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_Q_PREREGISTRATION.md`. A third,
structurally distinct calendar construction (day-of-week, not month-identity
like E or day-of-month-position like M).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample
from engine.fxgold_usdjpy_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "usdjpy"
BLOCK_SIZE = 5

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_daily_returns(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["close"])
    close_arr = daily["close"].to_numpy()
    log_close = np.log(close_arr)
    daily["daily_ret"] = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    daily = daily.dropna(subset=["daily_ret"]).reset_index(drop=True)
    daily["day_of_week"] = daily["date_only"].dt.dayofweek  # Monday=0
    return daily


def run_gate(daily: pd.DataFrame, label: str):
    monday = daily[daily["day_of_week"] == 0]["daily_ret"].tolist()
    other = daily[daily["day_of_week"] != 0]["daily_ret"].tolist()

    res = block_bootstrap_difference(
        monday, other, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"\n--- {label} ---")
    print(f"  Monday days: n={len(monday)}, mean={np.mean(monday):+.6f}")
    print(f"  Tue-Fri days: n={len(other)}, mean={np.mean(other):+.6f}")
    print(f"  Difference (Monday - Tue-Fri): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")
    return res


def main():
    print("Loading USD/JPY daily closes for Monday day-of-week seasonality test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_daily = build_daily_returns(DEV_START, DEV_END)
    dev_res = run_gate(dev_daily, "Development 2008-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate < 0  # predicted NEGATIVE
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_daily = build_daily_returns(VAL_START, VAL_END)
    val_res = run_gate(val_daily, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_USDJPY_Q RESULT: Monday day-of-week effect")
    print("=" * 78)
    print(f"Dev:  diff={dev_res.point_estimate:+.6f}, p={dev_res.p_value:.4f}")
    print(f"Val:  diff={val_res.point_estimate:+.6f}, p={val_res.p_value:.4f}")
    print(f"=== DECISION: FXGOLD_USDJPY_Q {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_Q_monday_day_of_week",
        description="Monday vs Tuesday-Friday daily USD/JPY return, block_bootstrap_difference -- classic "
                    "academic 'Monday effect'/'weekend effect' day-of-week seasonality, motivated by the "
                    "corpus's own repeated Monday-weakness/Tuesday-rebound observation, a third genuinely "
                    "distinct calendar construction (day-of-week, not month-identity or day-of-month-position), "
                    "raw-edge test",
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
