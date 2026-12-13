"""FX & XAU/USD track, GBP/USD Phase 5 -- Hypothesis JJ: Chicago Fed
National Activity Index (CFNAI), broad composite discount-rate channel.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_GBPUSD_PHASE5_HYPOTHESIS_JJ_PREREGISTRATION.md`. A
genuinely new predictor and CONSTRUCTION TYPE for this track's own
discount-rate-channel family -- a broad composite/diffusion index (85
underlying monthly indicators), distinct from every single-series
predictor already tested (RSAFS/INDPRO/HOUST/UMCSENT/JTSQUR/ICSA/BOPGSTB).
Predictor is the RAW LEVEL (CFNAI is already a standardized, zero-centered
index; differencing it would discard its own intended interpretation).
Predicted sign NEGATIVE for GBP/USD. Tested on GBP/USD first given the
other two pairs' own tighter budgets (disclosed in the pre-registration).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

ALPHA = 0.05
SYMBOL = "gbpusd"
CFNAI_PATH = "data/external_macro/fred_cfnai.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def load_cfnai() -> pd.DataFrame:
    df = pd.read_csv(CFNAI_PATH)
    df["month"] = pd.to_datetime(df["observation_date"]).dt.to_period("M").dt.to_timestamp()
    df["cfnai_level"] = pd.to_numeric(df["CFNAI"], errors="coerce")
    return df.dropna(subset=["cfnai_level"])[["month", "cfnai_level"]]


def build_dataset(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    monthly = resample(minute, "MS")
    monthly = monthly.sort_values("timestamp").reset_index(drop=True)
    monthly = monthly.dropna(subset=["close"])
    monthly["month"] = pd.to_datetime(monthly["timestamp"]).dt.tz_localize(None).dt.to_period("M").dt.to_timestamp()

    cfnai = load_cfnai()

    merged = monthly[["month", "close"]].merge(cfnai, on="month", how="inner").sort_values("month").reset_index(drop=True)
    log_close = np.log(merged["close"].to_numpy())
    merged["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    merged = merged[(merged["month"] >= pd.Timestamp(start)) & (merged["month"] <= pd.Timestamp(end))]
    return merged.dropna(subset=["cfnai_level", "fwd_ret"]).reset_index(drop=True)


def run_gate(df: pd.DataFrame, label: str):
    x = df["cfnai_level"].to_numpy()
    y = df["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)} calendar months")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading GBP/USD monthly closes (resampled from M1) + monthly CFNAI for broad-composite-activity test...")

    print("\n" + "=" * 78)
    print("GATE 1 -- Development block (2008-2021)")
    print("=" * 78)
    dev_df = build_dataset(DEV_START, DEV_END)
    r1, p1, n1 = run_gate(dev_df, "Development 2008-2021")

    gate1_significant = p1 < ALPHA
    gate1_correctly_signed = r1 < 0  # predicted NEGATIVE
    gate1_pass = gate1_significant and gate1_correctly_signed
    print(f"\nGate 1: significant={gate1_significant}, correctly_signed(negative)={gate1_correctly_signed}")
    print(f"Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print("\n" + "=" * 78)
    print("GATE 2 -- Validation block (2022-2024), reported regardless of Gate 1 for transparency")
    print("=" * 78)
    val_df = build_dataset(VAL_START, VAL_END)
    r2, p2, n2 = run_gate(val_df, "Validation 2022-2024")

    gate2_significant = p2 < ALPHA
    gate2_correctly_signed = r2 < 0
    gate2_pass = gate2_significant and gate2_correctly_signed
    print(f"\nGate 2: significant={gate2_significant}, correctly_signed(negative)={gate2_correctly_signed}")
    print(f"Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass

    print("\n" + "=" * 78)
    print("HYPOTHESIS FXGOLD_GBPUSD_JJ RESULT: CFNAI level vs forward monthly GBP/USD return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_GBPUSD_JJ {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    from engine.fxgold_gbpusd_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_GBPUSD_JJ_cfnai_composite_activity",
        description="Chicago Fed National Activity Index (CFNAI) raw level vs forward monthly GBP/USD log "
                    "return -- a genuinely new predictor and CONSTRUCTION TYPE (broad 85-indicator composite/"
                    "diffusion index, distinct from every single-series predictor already tested), "
                    "discount-rate channel, raw-edge test only, tested GBP/USD-first given the other two "
                    "pairs' own tighter budgets",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative",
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
