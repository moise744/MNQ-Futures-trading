"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis KK: weekly own-return
time-series momentum.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_KK_PREREGISTRATION.md`. A
genuinely new MECHANISM TYPE for this track -- the pair's own prior-week
return predicting its own next-week return, distinct from every macro/
cross-asset/positioning predictor already tested. No new data needed,
weekly bars resampled from the canonical M1 corpus.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

ALPHA = 0.05
SYMBOL = "gbpusd"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_dataset(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    weekly = resample(minute, "W-FRI")
    weekly["timestamp"] = pd.to_datetime(weekly["timestamp"]).dt.tz_localize(None)
    weekly = weekly.sort_values("timestamp").reset_index(drop=True)
    weekly = weekly.dropna(subset=["close"]).reset_index(drop=True)

    log_close = np.log(weekly["close"].to_numpy())
    week_ret = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    fwd_ret = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    weekly["week_ret"] = week_ret
    weekly["fwd_ret"] = fwd_ret

    weekly = weekly[(weekly["timestamp"] >= pd.Timestamp(start)) & (weekly["timestamp"] <= pd.Timestamp(end))]
    return weekly.dropna(subset=["week_ret", "fwd_ret"]).reset_index(drop=True)


def run_gate(df: pd.DataFrame, label: str):
    x = df["week_ret"].to_numpy()
    y = df["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)} weeks")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading GBP/USD weekly bars (resampled from M1) for own-return momentum test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_df = build_dataset(DEV_START, DEV_END)
    r1, p1, n1 = run_gate(dev_df, "Development 2008-2021")

    gate1_significant = p1 < ALPHA
    gate1_correctly_signed = r1 > 0  # predicted POSITIVE (momentum)
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_df = build_dataset(VAL_START, VAL_END)
    r2, p2, n2 = run_gate(val_df, "Validation 2022-2024")

    gate2_significant = p2 < ALPHA
    gate2_correctly_signed = r2 > 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_KK RESULT: weekly own-return momentum vs forward weekly GBP/USD return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_GBPUSD_KK {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    from engine.fxgold_gbpusd_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_KK_weekly_momentum",
        description="Weekly own-return time-series momentum -- prior week's own GBP/USD return vs forward "
                    "weekly return, a genuinely new MECHANISM TYPE (within-instrument momentum, distinct "
                    "from every macro/cross-asset/positioning predictor already tested), raw-edge test only",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive",
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=n1,
        sharpe_ratio=None,
        return_series=dev_df["fwd_ret"].tolist(),
        return_series_horizon="1w",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
