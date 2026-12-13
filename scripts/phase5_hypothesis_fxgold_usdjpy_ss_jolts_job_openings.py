"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis SS: JOLTS Job
Openings Rate (JTSJOR), employer-side labor-demand/discount-rate channel.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_SS_PREREGISTRATION.md`. Mirrors
EUR/USD Hypothesis NN's own exact construction (RESEARCH_RULES.md 0.11), sign
flipped for USD/JPY's own JPY-per-USD quoting convention (predicted
POSITIVE, not negative).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

ALPHA = 0.05
SYMBOL = "usdjpy"
JTSJOR_PATH = "data/external_macro/fred_jtsjor.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def load_jtsjor() -> pd.DataFrame:
    df = pd.read_csv(JTSJOR_PATH)
    df["month"] = pd.to_datetime(df["observation_date"]).dt.to_period("M").dt.to_timestamp()
    df["JTSJOR"] = pd.to_numeric(df["JTSJOR"], errors="coerce")
    df = df.dropna(subset=["JTSJOR"]).sort_values("month").reset_index(drop=True)
    level = df["JTSJOR"].to_numpy()
    df["openings_chg"] = np.r_[[np.nan], level[1:] - level[:-1]]
    return df.dropna(subset=["openings_chg"])[["month", "openings_chg"]]


def build_dataset(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    monthly = resample(minute, "MS")
    monthly = monthly.sort_values("timestamp").reset_index(drop=True)
    monthly = monthly.dropna(subset=["close"])
    monthly["month"] = pd.to_datetime(monthly["timestamp"]).dt.tz_localize(None).dt.to_period("M").dt.to_timestamp()

    openings = load_jtsjor()

    merged = monthly[["month", "close"]].merge(openings, on="month", how="inner").sort_values("month").reset_index(drop=True)
    log_close = np.log(merged["close"].to_numpy())
    merged["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    merged = merged[(merged["month"] >= pd.Timestamp(start)) & (merged["month"] <= pd.Timestamp(end))]
    return merged.dropna(subset=["openings_chg", "fwd_ret"]).reset_index(drop=True)


def run_gate(df: pd.DataFrame, label: str):
    x = df["openings_chg"].to_numpy()
    y = df["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)} calendar months")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading USD/JPY monthly closes (resampled from M1) + monthly JOLTS job openings rate...")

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
    print("HYPOTHESIS FXGOLD_USDJPY_SS RESULT: JTSJOR job-openings level change vs forward monthly USD/JPY return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_USDJPY_SS {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    from engine.fxgold_usdjpy_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_SS_jolts_job_openings",
        description="JOLTS Job Openings Rate (JTSJOR) month-over-month level change vs forward monthly "
                    "USD/JPY log return -- mirrors EUR/USD Hypothesis NN's own exact construction (NOT "
                    "SUPPORTED there and on GBP/USD), sign flipped for USD/JPY's own JPY-per-USD quoting "
                    "convention, employer-side labor-demand channel distinct from the already-closed QQ "
                    "(worker-side quits confidence)",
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
