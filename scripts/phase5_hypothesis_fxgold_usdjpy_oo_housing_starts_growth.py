"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis OO: housing starts
growth (HOUST), housing-sector-activity/discount-rate channel.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_OO_PREREGISTRATION.md`. Mirrors
EUR/USD Hypothesis FF's own exact construction (RESEARCH_RULES.md 0.11), sign
flipped for USD/JPY's own JPY-per-USD quoting convention (predicted
POSITIVE, not negative). Completes a deferred cross-pair replication step,
now that USD/JPY's own budget has been raised (40->50, 2026-09-01).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

ALPHA = 0.05
SYMBOL = "usdjpy"
HOUST_PATH = "data/external_macro/fred_houst.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def load_houst() -> pd.DataFrame:
    df = pd.read_csv(HOUST_PATH)
    df["month"] = pd.to_datetime(df["observation_date"]).dt.to_period("M").dt.to_timestamp()
    df["HOUST"] = pd.to_numeric(df["HOUST"], errors="coerce")
    df = df.dropna(subset=["HOUST"]).sort_values("month").reset_index(drop=True)
    log_houst = np.log(df["HOUST"].to_numpy())
    df["houst_growth"] = np.r_[[np.nan], log_houst[1:] - log_houst[:-1]]
    return df.dropna(subset=["houst_growth"])[["month", "houst_growth"]]


def build_dataset(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    monthly = resample(minute, "MS")
    monthly = monthly.sort_values("timestamp").reset_index(drop=True)
    monthly = monthly.dropna(subset=["close"])
    monthly["month"] = pd.to_datetime(monthly["timestamp"]).dt.tz_localize(None).dt.to_period("M").dt.to_timestamp()

    houst = load_houst()

    merged = monthly[["month", "close"]].merge(houst, on="month", how="inner").sort_values("month").reset_index(drop=True)
    log_close = np.log(merged["close"].to_numpy())
    merged["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    merged = merged[(merged["month"] >= pd.Timestamp(start)) & (merged["month"] <= pd.Timestamp(end))]
    return merged.dropna(subset=["houst_growth", "fwd_ret"]).reset_index(drop=True)


def run_gate(df: pd.DataFrame, label: str):
    x = df["houst_growth"].to_numpy()
    y = df["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)} calendar months")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading USD/JPY monthly closes (resampled from M1) + monthly HOUST housing starts for housing-sector test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_df = build_dataset(DEV_START, DEV_END)
    r1, p1, n1 = run_gate(dev_df, "Development 2008-2021")

    gate1_significant = p1 < ALPHA
    gate1_correctly_signed = r1 > 0  # predicted POSITIVE (JPY-per-USD convention)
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
    print("HYPOTHESIS FXGOLD_USDJPY_OO RESULT: HOUST housing starts log growth vs forward monthly USD/JPY return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_USDJPY_OO {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    from engine.fxgold_usdjpy_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_OO_housing_starts_growth",
        description="Housing Starts (HOUST) month-over-month log growth vs forward monthly USD/JPY log "
                    "return -- mirrors EUR/USD Hypothesis FF's own exact construction (NOT SUPPORTED there), "
                    "sign flipped for USD/JPY's own JPY-per-USD quoting convention, completing a deferred "
                    "cross-pair replication step now that USD/JPY's own budget has been raised",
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
