"""Phase 5 -- Hypothesis MMM: AAII weekly individual-investor sentiment
(Bull-Bear Spread) as a contrarian signal for MNQ. Implements EXACTLY the
frozen pre-registration in `reports/PHASE5_HYPOTHESIS_MMM_PREREGISTRATION.md`.
Bets are naturally sequential/non-overlapping by construction (weekly
signal, weekly hold) -- structurally immune to the pooled-vs-sequential
P&L bug found earlier this session. Nothing here may be adjusted based on
the result (RESEARCH_RULES.md 0.20).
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
AAII_PATH = Path(__file__).resolve().parent / ".." / "data" / "aaii_sentiment" / "sentiment_raw.xls"


def load_aaii() -> pd.DataFrame:
    xls = pd.ExcelFile(AAII_PATH)
    df = xls.parse("SENTIMENT", header=None, skiprows=4)
    df = df.iloc[:, :13]
    df.columns = ["date", "bullish", "neutral", "bearish", "total", "bull_8wk_ma",
                  "bull_bear_spread", "bull_avg", "bull_avg_plus_sd", "bull_avg_minus_sd",
                  "sp_high", "sp_low", "sp_close"]
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df["bull_bear_spread"] = pd.to_numeric(df["bull_bear_spread"], errors="coerce")
    df = df.dropna(subset=["bull_bear_spread"]).reset_index(drop=True)
    return df[["date", "bull_bear_spread"]]


def build_dataset(start: date, end: date) -> pd.DataFrame:
    # Load MNQ with a generous trailing/leading buffer so every AAII week's entry (next Monday)
    # and exit (that week's Friday) has real market data available, using this project's own
    # established corrected-trading-date construction (folds Sunday's Globex-reopen sliver
    # forward into Monday) -- a naive calendar-day resample was tried first and found to
    # mis-attribute Sunday's reopen sliver as a spurious "Sunday" trading day, contaminating the
    # intended Friday exit with the following week's own reopen price. Same bug class, same fix,
    # already established for H_S (`PHASE8_HYPOTHESIS_S_SUNDAY_CONTAMINATION_CRITICAL_FINDING.md`).
    minute = load_continuous_front_month(start=start - timedelta(days=10), end=end + timedelta(days=10))
    m = build_corrected_trading_date(minute)
    daily = m.groupby("trading_date").agg(open=("open", "first"), close=("close", "last")).sort_index()
    daily.index = pd.to_datetime(daily.index)

    aaii = load_aaii()
    aaii = aaii[(aaii["date"] >= pd.Timestamp(start)) & (aaii["date"] <= pd.Timestamp(end))].reset_index(drop=True)

    rows = []
    for _, row in aaii.iterrows():
        thursday = row["date"]
        # Next Monday: the Monday of the week AFTER the survey's own Thursday.
        days_to_next_monday = (7 - thursday.weekday()) % 7
        days_to_next_monday = days_to_next_monday if days_to_next_monday != 0 else 7
        next_monday = thursday + pd.Timedelta(days=days_to_next_monday)
        week_dates = daily.index[(daily.index >= next_monday) & (daily.index < next_monday + pd.Timedelta(days=5))]
        if len(week_dates) == 0:
            continue
        entry_date = week_dates.min()
        exit_date = week_dates.max()
        if exit_date <= entry_date:
            continue
        entry_price = daily.loc[entry_date, "open"]
        exit_price = daily.loc[exit_date, "close"]
        rows.append({"signal_date": thursday, "entry_date": entry_date, "exit_date": exit_date,
                      "bull_bear_spread": row["bull_bear_spread"],
                      "mnq_return": exit_price - entry_price})

    return pd.DataFrame(rows).sort_values("signal_date").reset_index(drop=True)


def test_block(data: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    subset = data[data["bull_bear_spread"].abs() >= threshold].reset_index(drop=True)
    print(f"  Qualifying weeks: n={len(subset)} (of {len(data)} total weeks)")
    corr = block_bootstrap_correlation(subset["bull_bear_spread"].tolist(), subset["mnq_return"].tolist(),
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation: r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    direction = -np.sign(subset["bull_bear_spread"])
    trade_returns = (direction * subset["mnq_return"]).tolist()
    if len(trade_returns) >= 5:
        gate2 = block_bootstrap_mean(trade_returns, block_size=1, n_bootstrap=2000, seed=0)
        print(f"  Gate 2 (sequential, n={len(trade_returns)}): mean={gate2.point_estimate:+.4f}  "
              f"p={gate2.p_value:.4f}  vs floor {MATERIALITY_FLOOR}: "
              f"{'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    else:
        gate2 = None
        print("  Too few qualifying weeks to test meaningfully.")
    return corr, gate2, trade_returns


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    threshold = dev["bull_bear_spread"].abs().quantile(0.75)
    print(f"Frozen top-quartile |bull_bear_spread| threshold (dev block): {threshold:.4f}")

    dev_corr, dev_gate2, dev_trades = test_block(dev, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr.significant_at_05 and dev_corr.point_estimate < 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev sequential cost floor): {'PASS' if gate2_pass else 'FAIL'}")

    valid_trades = None
    gate3_pass = False
    if gate1_pass and gate2_pass:
        print("\nDev gates passed -- proceeding to Gate 3 (validation block, frozen threshold)")
        validation = build_dataset(VALID_START, VALID_END)
        valid_corr, valid_gate2, valid_trades = test_block(validation, threshold, "GATE 3 -- VALIDATION BLOCK (2024)")
        gate3_pass = valid_corr.significant_at_05 and valid_corr.point_estimate < 0
        print(f"\nGate 3 (validation correlation, predicted NEGATIVE): {'PASS' if gate3_pass else 'FAIL'}")
    else:
        print("\nDev gates FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass and gate3_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = valid_trades if valid_trades is not None else dev_trades
    trial = log_trial(
        hypothesis_id="H_MMM_aaii_sentiment_contrarian_mnq",
        description="AAII weekly individual-investor Bull-Bear Spread as a contrarian signal for MNQ -- "
                    "predicted NEGATIVE correlation (extreme bullish spread -> weaker forward return), "
                    "naturally sequential (non-overlapping) weekly bet construction",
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
