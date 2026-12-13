"""FX & XAU/USD track, EUR/USD Phase 5 -- Hypothesis X: monthly pivot
"magnet" effect.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_X_PREREGISTRATION.md`. A direct
cross-pair replication of USD/JPY Hypothesis Y, same predicted sign
(positive -- the magnet mechanism is quoting-convention-agnostic). No new
data.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample
from engine.fxgold_eurusd_variant_budget import log_trial

ALPHA = 0.05
SYMBOL = "eurusd"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def build_monthly(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    monthly = resample(minute, "MS")
    monthly = monthly.sort_values("timestamp").reset_index(drop=True)
    monthly = monthly.dropna(subset=["open", "high", "low", "close"])

    prior_high = monthly["high"].shift(1)
    prior_low = monthly["low"].shift(1)
    prior_close = monthly["close"].shift(1)
    pivot = (prior_high + prior_low + prior_close) / 3.0

    monthly["distance"] = pivot - prior_close
    log_close = np.log(monthly["close"].to_numpy())
    log_prior_close = np.log(prior_close.to_numpy())
    monthly["fwd_ret"] = log_close - log_prior_close

    return monthly.dropna(subset=["distance", "fwd_ret"])


def run_gate(monthly: pd.DataFrame, label: str):
    x = monthly["distance"].to_numpy()
    y = monthly["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)} calendar months")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading EUR/USD monthly OHLC (resampled from M1) for monthly-pivot magnet-effect test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_monthly = build_monthly(DEV_START, DEV_END)
    r1, p1, n1 = run_gate(dev_monthly, "Development 2008-2021")

    gate1_significant = p1 < ALPHA
    gate1_correctly_signed = r1 > 0  # predicted POSITIVE
    gate1_pass = gate1_significant and gate1_correctly_signed

    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(positive)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_monthly = build_monthly(VAL_START, VAL_END)
    r2, p2, n2 = run_gate(val_monthly, "Validation 2022-2024")

    gate2_significant = p2 < ALPHA
    gate2_correctly_signed = r2 > 0
    gate2_pass = gate2_significant and gate2_correctly_signed

    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(positive)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_EURUSD_X RESULT: monthly pivot distance vs forward monthly return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_EURUSD_X {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_X_monthly_pivot_magnet",
        description="Monthly pivot (prior month H+L+C / 3) minus prior month close, vs forward monthly log "
                    "return, EUR/USD -- a direct cross-pair replication of USD/JPY Hypothesis Y, same "
                    "predicted sign (the magnet mechanism is quoting-convention-agnostic), Pearson "
                    "correlation, raw-edge test only, no new data",
        parameters={
            "alpha": ALPHA, "predicted_sign": "positive",
            "dev_block": f"{DEV_START}..{DEV_END}", "val_block": f"{VAL_START}..{VAL_END}",
            "gate1_pass": bool(gate1_pass), "gate2_pass": bool(gate2_pass),
        },
        fold_or_split="2008-2021 development block",
        phase="5",
        n_bets=n1,
        sharpe_ratio=None,
        return_series=dev_monthly["fwd_ret"].tolist(),
        return_series_horizon="1mo",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
