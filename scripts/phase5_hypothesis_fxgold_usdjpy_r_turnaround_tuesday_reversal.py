"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis R: Monday-to-Tuesday
reversal ("Turnaround Tuesday").

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_R_PREREGISTRATION.md`. A
structurally distinct construction from Hypothesis Q (lag-1 correlation
between Monday and the following Tuesday's own returns, not a two-group
mean-difference test).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation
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
    daily["day_of_week"] = daily["date_only"].dt.dayofweek
    return daily


def build_monday_tuesday_pairs(daily: pd.DataFrame) -> tuple[list, list]:
    """Pair Monday's own return with the immediately following (positionally
    adjacent) Tuesday's own return -- automatically skips weeks where a
    holiday breaks Monday-Tuesday adjacency, no explicit holiday calendar
    needed."""
    dow = daily["day_of_week"].to_numpy()
    ret = daily["daily_ret"].to_numpy()
    monday_rets, tuesday_rets = [], []
    for i in range(len(daily) - 1):
        if dow[i] == 0 and dow[i + 1] == 1:
            monday_rets.append(ret[i])
            tuesday_rets.append(ret[i + 1])
    return monday_rets, tuesday_rets


def run_gate(daily: pd.DataFrame, label: str):
    monday_rets, tuesday_rets = build_monday_tuesday_pairs(daily)
    res = block_bootstrap_correlation(monday_rets, tuesday_rets, block_size=BLOCK_SIZE, seed=0)
    print(f"\n--- {label} ---")
    print(f"  Monday-Tuesday pairs: n={len(monday_rets)}")
    print(f"  Correlation (Monday ret, following Tuesday ret): r={res.point_estimate:+.4f}, "
          f"p={res.p_value:.4f}, CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    return res, len(monday_rets)


def main():
    print("Loading USD/JPY daily closes for Turnaround Tuesday reversal test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_daily = build_daily_returns(DEV_START, DEV_END)
    dev_res, dev_n = run_gate(dev_daily, "Development 2008-2021")

    gate1_significant = dev_res.p_value < ALPHA
    gate1_correctly_signed = dev_res.point_estimate < 0  # predicted NEGATIVE
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_daily = build_daily_returns(VAL_START, VAL_END)
    val_res, val_n = run_gate(val_daily, "Validation 2022-2024")

    gate2_significant = val_res.p_value < ALPHA
    gate2_correctly_signed = val_res.point_estimate < 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_USDJPY_R RESULT: Turnaround Tuesday reversal")
    print("=" * 78)
    print(f"Dev:  r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}, n={dev_n}")
    print(f"Val:  r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}, n={val_n}")
    print(f"=== DECISION: FXGOLD_USDJPY_R {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    monday_rets, tuesday_rets = build_monday_tuesday_pairs(dev_daily)
    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_R_turnaround_tuesday_reversal",
        description="Monday daily return vs immediately-following Tuesday daily return, "
                    "block_bootstrap_correlation, predicted negative (reversal) -- Kathy Lien seed #85 "
                    "'Turnaround Tuesday', a structurally distinct lag-1 correlation construction from "
                    "Hypothesis Q's own two-group mean-difference test, raw-edge test",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "block_size": BLOCK_SIZE,
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=len(monday_rets),
        sharpe_ratio=None,
        return_series=tuesday_rets,
        return_series_horizon="1d",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
