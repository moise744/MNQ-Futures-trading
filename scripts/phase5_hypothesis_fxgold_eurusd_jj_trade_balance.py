"""FX & XAU/USD track, EUR/USD Phase 5 -- Hypothesis JJ: US trade balance
(BOPGSTB), trade-flow/capital-account channel.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_JJ_PREREGISTRATION.md`. A
genuinely new predictor and MECHANISM TYPE for this track's own discount-
rate-channel family -- a trade-flow channel, distinct from every rate/
labor/sentiment/manufacturing/housing predictor already tested. Predictor
is the month-over-month LEVEL CHANGE (BOPGSTB is a level series, not a
strictly-positive growth series). Predicted sign NEGATIVE for EUR/USD
(predictor rising = balance improving = dollar strength = EUR/USD falls).
Tested on EUR/USD first given USD/JPY's own critically scarce budget
(disclosed in the pre-registration).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

ALPHA = 0.05
SYMBOL = "eurusd"
BOPGSTB_PATH = "data/external_macro/fred_bopgstb.csv"

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def load_bopgstb() -> pd.DataFrame:
    df = pd.read_csv(BOPGSTB_PATH)
    df["month"] = pd.to_datetime(df["observation_date"]).dt.to_period("M").dt.to_timestamp()
    df["BOPGSTB"] = pd.to_numeric(df["BOPGSTB"], errors="coerce")
    df = df.dropna(subset=["BOPGSTB"]).sort_values("month").reset_index(drop=True)
    level = df["BOPGSTB"].to_numpy()
    df["trade_chg"] = np.r_[[np.nan], level[1:] - level[:-1]]
    return df.dropna(subset=["trade_chg"])[["month", "trade_chg"]]


def build_dataset(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    monthly = resample(minute, "MS")
    monthly = monthly.sort_values("timestamp").reset_index(drop=True)
    monthly = monthly.dropna(subset=["close"])
    monthly["month"] = pd.to_datetime(monthly["timestamp"]).dt.tz_localize(None).dt.to_period("M").dt.to_timestamp()

    trade = load_bopgstb()

    merged = monthly[["month", "close"]].merge(trade, on="month", how="inner").sort_values("month").reset_index(drop=True)
    log_close = np.log(merged["close"].to_numpy())
    merged["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]
    merged = merged[(merged["month"] >= pd.Timestamp(start)) & (merged["month"] <= pd.Timestamp(end))]
    return merged.dropna(subset=["trade_chg", "fwd_ret"]).reset_index(drop=True)


def run_gate(df: pd.DataFrame, label: str):
    x = df["trade_chg"].to_numpy()
    y = df["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)} calendar months")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading EUR/USD monthly closes (resampled from M1) + monthly US trade balance for trade-flow test...")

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
    print("HYPOTHESIS FXGOLD_EURUSD_JJ RESULT: BOPGSTB trade balance level change vs forward monthly EUR/USD return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_EURUSD_JJ {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    from engine.fxgold_eurusd_variant_budget import log_trial

    trial = log_trial(
        hypothesis_id="FXGOLD_EURUSD_JJ_trade_balance",
        description="US Trade Balance (BOPGSTB) month-over-month level change vs forward monthly EUR/USD log "
                    "return -- a genuinely new predictor and MECHANISM TYPE (trade-flow/capital-account "
                    "channel, distinct from this track's own discount-rate-channel family), raw-edge test "
                    "only, tested EUR/USD-first given USD/JPY's own critically scarce budget",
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
