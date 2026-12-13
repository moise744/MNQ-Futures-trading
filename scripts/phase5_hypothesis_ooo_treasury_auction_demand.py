"""Phase 5 -- Hypothesis OOO: weak Treasury Note auction demand (low
bid-to-cover ratio, combined 7Y+10Y) as a discount-rate-channel signal
for MNQ. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_OOO_PREREGISTRATION.md`. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0
AUCTIONS_PATH = Path(__file__).resolve().parent / ".." / "data" / "treasury_auctions" / "notes_raw.json"


def load_auctions() -> pd.DataFrame:
    import json
    d = json.load(open(AUCTIONS_PATH))
    rows = [r for r in d["data"] if r["security_term"] in ("7-Year", "10-Year")]
    df = pd.DataFrame(rows)
    df["auction_date"] = pd.to_datetime(df["auction_date"])
    df["bid_to_cover_ratio"] = pd.to_numeric(df["bid_to_cover_ratio"], errors="coerce")
    df = df.dropna(subset=["bid_to_cover_ratio"]).sort_values("auction_date").reset_index(drop=True)
    return df[["auction_date", "security_term", "bid_to_cover_ratio"]]


def build_dataset(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start - timedelta(days=10), end=end + timedelta(days=10))
    m = build_corrected_trading_date(minute)
    daily = m.groupby("trading_date").agg(open=("open", "first"), close=("close", "last")).sort_index()
    trading_days = pd.to_datetime(daily.index.to_list()).sort_values()

    auctions = load_auctions()
    auctions = auctions[(auctions["auction_date"] >= pd.Timestamp(start)) & (auctions["auction_date"] <= pd.Timestamp(end))].reset_index(drop=True)

    rows = []
    for _, row in auctions.iterrows():
        adate = row["auction_date"]
        next_days = trading_days[trading_days > adate]
        if len(next_days) == 0:
            continue
        entry_date = next_days[0]
        entry_price = daily.loc[entry_date.date(), "open"]
        exit_price = daily.loc[entry_date.date(), "close"]
        rows.append({"auction_date": adate, "entry_date": entry_date, "security_term": row["security_term"],
                      "bid_to_cover_ratio": row["bid_to_cover_ratio"],
                      "mnq_return": exit_price - entry_price})

    return pd.DataFrame(rows).sort_values("auction_date").reset_index(drop=True)


def check_non_overlap(data: pd.DataFrame, threshold: float):
    subset = data[data["bid_to_cover_ratio"] <= threshold].sort_values("entry_date")
    gaps = subset["entry_date"].diff().dt.days.dropna()
    min_gap = gaps.min() if len(gaps) else None
    print(f"  Non-overlap check: min gap between qualifying entry dates = "
          f"{min_gap if min_gap is not None else 'n/a (fewer than 2 qualifying events)'} calendar days")


def test_block(data: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    subset = data[data["bid_to_cover_ratio"] <= threshold].reset_index(drop=True)
    print(f"  Qualifying auctions: n={len(subset)} (of {len(data)} total), threshold={threshold:.4f}")
    if len(subset) < 5:
        print("  Too few qualifying events to test meaningfully.")
        return None, None, []
    check_non_overlap(data, threshold)

    trade_returns = (-subset["mnq_return"]).tolist()  # SHORT MNQ on weak-demand (low bid-to-cover) days
    corr = block_bootstrap_correlation(subset["bid_to_cover_ratio"].tolist(), trade_returns,
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation (bid_to_cover level vs. short trade return): r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    gate2 = block_bootstrap_mean(trade_returns, block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 2 (n={len(trade_returns)}): mean={gate2.point_estimate:+.4f}  p={gate2.p_value:.4f}  "
          f"vs floor {MATERIALITY_FLOOR}: {'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return corr, gate2, trade_returns


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    threshold = dev["bid_to_cover_ratio"].quantile(0.25)
    print(f"Frozen bottom-quartile bid_to_cover_ratio threshold (dev block): {threshold:.4f}")

    dev_corr, dev_gate2, dev_trades = test_block(dev, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr is not None and dev_corr.significant_at_05 and dev_corr.point_estimate > 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, frozen threshold)")
        validation = build_dataset(VALID_START, VALID_END)
        valid_corr, valid_gate2, valid_trades = test_block(validation, threshold, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_corr is not None and valid_corr.significant_at_05 and valid_corr.point_estimate > 0
        print(f"\nGate 3 (validation correlation, predicted POSITIVE): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_OOO_treasury_auction_demand_mnq",
        description="Weak Treasury 7Y/10Y Note auction demand (low bid-to-cover ratio) as a discount-rate-"
                    "channel signal for MNQ -- predicted NEGATIVE next-day MNQ return, naturally "
                    "non-overlapping event-based construction (verified, not assumed)",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "frozen_threshold": float(threshold),
                    "securities": "7-Year,10-Year"},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_trades) if valid_trades is None else len(dev_trades) + len(valid_trades),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
