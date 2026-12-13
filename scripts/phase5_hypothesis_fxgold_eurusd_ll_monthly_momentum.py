"""FX & XAU/USD track, EUR/USD Phase 5 -- Hypothesis LL: monthly own-return
time-series momentum.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_LL_PREREGISTRATION.md`. Distinct
from the already-closed GBP/USD Hypothesis KK (weekly own-return
momentum, NOT SUPPORTED) -- a materially different horizon, matching the
academic time-series-momentum literature's own more typical
formation/holding window. No new data needed, monthly bars resampled
from the canonical M1 corpus.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

ALPHA = 0.05
SYMBOL = "eurusd"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_dataset(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    monthly = resample(minute, "MS")
    monthly["timestamp"] = pd.to_datetime(monthly["timestamp"]).dt.tz_localize(None)
    monthly = monthly.sort_values("timestamp").reset_index(drop=True)
    monthly = monthly.dropna(subset=["close"]).reset_index(drop=True)

    log_close = np.log(monthly["close"].to_numpy())
    month_ret = np.r_[[np.nan], log_close[1:] - log_close[:-1]]
    fwd_ret = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    monthly["month_ret"] = month_ret
    monthly["fwd_ret"] = fwd_ret

    monthly = monthly[(monthly["timestamp"] >= pd.Timestamp(start)) & (monthly["timestamp"] <= pd.Timestamp(end))]
    return monthly.dropna(subset=["month_ret", "fwd_ret"]).reset_index(drop=True)


def run_gate(df: pd.DataFrame, label: str):
    x = df["month_ret"].to_numpy()
    y = df["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)} months")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading EUR/USD monthly bars (resampled from M1) for own-return momentum test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_df = build_dataset(DEV_START, DEV_END)
    r1, p1, n1 = run_gate(dev_df, "Development 2008-2021")

    gate1_significant = p1 < ALPHA
    gate1_correctly_signed = r1 > 0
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
    print("HYPOTHESIS FXGOLD_EURUSD_LL RESULT: monthly own-return momentum vs forward monthly EUR/USD return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_EURUSD_LL {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    from engine.fxgold_eurusd_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_LL_monthly_momentum",
        description="Monthly own-return time-series momentum -- prior calendar month's own EUR/USD return "
                    "vs forward monthly return, distinct horizon from the already-closed GBP/USD weekly "
                    "momentum test (KK, NOT SUPPORTED), matching the academic literature's own more typical "
                    "formation/holding window, raw-edge test only",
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
        return_series_horizon="1mo",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
