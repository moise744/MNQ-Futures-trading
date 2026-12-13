"""Phase 5 -- Hypothesis PPP: weekly initial jobless claims surprise
(rising claims) as a "bad-news-is-good-news" discount-rate signal for
MNQ. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_PPP_PREREGISTRATION.md`. Bets are naturally
sequential/non-overlapping by construction. Nothing here may be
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
ICSA_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_icsa.csv"


def load_claims() -> pd.DataFrame:
    d = pd.read_csv(ICSA_PATH)
    d.columns = ["date", "icsa"]
    d["date"] = pd.to_datetime(d["date"])
    d["icsa"] = pd.to_numeric(d["icsa"], errors="coerce")
    d = d.dropna(subset=["icsa"]).sort_values("date").reset_index(drop=True)
    d["claims_change"] = d["icsa"].diff()
    return d.dropna(subset=["claims_change"])


def build_dataset(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start - timedelta(days=14), end=end + timedelta(days=14))
    m = build_corrected_trading_date(minute)
    daily = m.groupby("trading_date").agg(open=("open", "first"), close=("close", "last")).sort_index()
    daily.index = pd.to_datetime(daily.index)

    claims = load_claims()
    claims = claims[(claims["date"] >= pd.Timestamp(start)) & (claims["date"] <= pd.Timestamp(end))].reset_index(drop=True)

    rows = []
    for _, row in claims.iterrows():
        week_ending_saturday = row["date"]
        release_thursday = week_ending_saturday + pd.Timedelta(days=5)
        next_monday = release_thursday + pd.Timedelta(days=4)  # Thursday + 4 = following Monday
        week_dates = daily.index[(daily.index >= next_monday) & (daily.index < next_monday + pd.Timedelta(days=5))]
        if len(week_dates) == 0:
            continue
        entry_date = week_dates.min()
        exit_date = week_dates.max()
        if exit_date <= entry_date:
            continue
        entry_price = daily.loc[entry_date, "open"]
        exit_price = daily.loc[exit_date, "close"]
        rows.append({"week_ending": week_ending_saturday, "entry_date": entry_date, "exit_date": exit_date,
                      "claims_change": row["claims_change"],
                      "mnq_return": exit_price - entry_price})

    return pd.DataFrame(rows).sort_values("week_ending").reset_index(drop=True)


def test_block(data: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    subset = data[data["claims_change"] >= threshold].reset_index(drop=True)
    print(f"  Qualifying weeks: n={len(subset)} (of {len(data)} total weeks), threshold={threshold:.0f}")
    if len(subset) < 5:
        print("  Too few qualifying weeks to test meaningfully.")
        return None, None, []

    trade_returns = subset["mnq_return"].tolist()  # long MNQ, unconditional direction
    corr = block_bootstrap_correlation(subset["claims_change"].tolist(), trade_returns,
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation (claims_change vs. long trade return): r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    gate2 = block_bootstrap_mean(trade_returns, block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 2 (sequential, n={len(trade_returns)}): mean={gate2.point_estimate:+.4f}  "
          f"p={gate2.p_value:.4f}  vs floor {MATERIALITY_FLOOR}: "
          f"{'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return corr, gate2, trade_returns


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    threshold = dev["claims_change"].quantile(0.75)
    print(f"Frozen top-quartile claims-increase threshold (dev block): {threshold:.0f}")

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
        hypothesis_id="H_PPP_jobless_claims_bad_news_good_news_mnq",
        description="Weekly initial jobless claims surprise (rising claims) as a bad-news-is-good-news "
                    "discount-rate signal for MNQ -- predicted POSITIVE correlation, naturally sequential "
                    "(non-overlapping) weekly bet construction",
        parameters={"dev_start": str(DEV_START), "dev_end": str(DEV_END), "valid_start": str(VALID_START),
                    "valid_end": str(VALID_END), "frozen_threshold": float(threshold)},
        fold_or_split="dev_2020_2023_then_validation_2024",
        phase="5",
        n_bets=len(dev_trades) if valid_trades is None else len(dev_trades) + len(valid_trades),
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="1_week_sequential",
    )
    print("\nTrial logged to reports/variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
