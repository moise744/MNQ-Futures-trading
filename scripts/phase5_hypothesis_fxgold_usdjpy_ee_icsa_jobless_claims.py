"""FX & XAU/USD track, USD/JPY Phase 5 -- Hypothesis EE: weekly initial
jobless claims (ICSA), "bad news is good news" discount-rate channel.

Executed EXACTLY as pre-registered in
`reports/FXGOLD_USDJPY_PHASE5_HYPOTHESIS_EE_PREREGISTRATION.md`. A
genuinely new predictor for this track, reused only as a data source from
MNQ Hypothesis PPP (RESEARCH_RULES.md 0.11), never as a result-transfer (0.12) --
tested fresh on USD/JPY here for the first time.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample
from engine.fxgold_usdjpy_variant_budget import log_trial

ALPHA = 0.05
ICSA_PATH = "data/external_macro/fred_icsa.csv"
SYMBOL = "usdjpy"
FORWARD_TRADING_DAYS = 5

DEV_START, DEV_END = "2008-01-01", "2021-12-31"
VAL_START, VAL_END = "2022-01-01", "2024-12-31"


def load_icsa() -> pd.DataFrame:
    df = pd.read_csv(ICSA_PATH)
    df["date"] = pd.to_datetime(df["observation_date"])
    df = df.sort_values("date").reset_index(drop=True)
    df["ICSA"] = pd.to_numeric(df["ICSA"], errors="coerce")
    df["icsa_change"] = df["ICSA"].diff()
    return df.dropna(subset=["icsa_change"])[["date", "icsa_change"]]


def build_dataset(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True).dropna(subset=["close"])
    daily = daily.reset_index(drop=True)

    icsa = load_icsa()
    icsa = icsa[(icsa["date"] >= pd.Timestamp(start)) & (icsa["date"] <= pd.Timestamp(end))].reset_index(drop=True)

    rows = []
    for _, irow in icsa.iterrows():
        report_date = irow["date"]
        entry_idx = daily["date_only"].searchsorted(report_date, side="right") - 1
        if entry_idx < 0:
            continue
        exit_idx = entry_idx + FORWARD_TRADING_DAYS
        if exit_idx >= len(daily):
            continue
        close_entry = daily.loc[entry_idx, "close"]
        close_exit = daily.loc[exit_idx, "close"]
        fwd_ret = np.log(close_exit) - np.log(close_entry)
        rows.append({
            "report_date": report_date,
            "icsa_change": irow["icsa_change"],
            "fwd_ret": fwd_ret,
        })
    return pd.DataFrame(rows)


def run_gate(df: pd.DataFrame, label: str):
    x = df["icsa_change"].to_numpy()
    y = df["fwd_ret"].to_numpy()
    r, p = stats.pearsonr(x, y)
    print(f"\n--- {label} ---")
    print(f"  n={len(x)} ICSA weekly reports")
    print(f"  Pearson r={r:+.4f}, p={p:.4f}")
    return r, p, len(x)


def main():
    print("Loading USD/JPY daily closes + weekly ICSA (initial jobless claims) for discount-rate test...")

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
    print("HYPOTHESIS FXGOLD_USDJPY_EE RESULT: ICSA jobless-claims change vs forward 1-week USD/JPY return")
    print("=" * 78)
    print(f"Dev:  r={r1:+.4f}, p={p1:.4f}, n={n1}")
    print(f"Val:  r={r2:+.4f}, p={p2:.4f}, n={n2}")
    print(f"=== DECISION: FXGOLD_USDJPY_EE {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    trial = log_trial(
        hypothesis_id="FXGOLD_USDJPY_EE_icsa_jobless_claims",
        description="Weekly ICSA (initial jobless claims) week-over-week change vs forward 1-week USD/JPY "
                    "log return, 'bad news is good news' discount-rate channel -- a genuinely new predictor "
                    "for this track, data reused from MNQ Hypothesis PPP's own near-miss (0.11), never a "
                    "result-transfer (0.12), tested fresh on USD/JPY, raw-edge test only",
        parameters={
            "alpha": ALPHA, "predicted_sign": "negative", "forward_trading_days": FORWARD_TRADING_DAYS,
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
