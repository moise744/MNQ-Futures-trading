"""Phase 5 -- Hypothesis NNN: Google Trends "stock market crash" search
interest as a contrarian fear-extreme signal for MNQ. Implements EXACTLY
the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_NNN_PREREGISTRATION.md`. Dev and validation
blocks are fetched as two SEPARATE native single-request calls (each
independently confirmed to return native weekly resolution for its own
date span) -- never chunked or stitched together, avoiding Google
Trends' well-known relative-rescaling pitfall entirely. Bets are
naturally sequential/non-overlapping by construction (weekly signal,
weekly hold), matching Hypothesis MMM's own immune-by-design structure.
Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import pandas as pd
from pytrends.request import TrendReq

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

QUERY = "stock market crash"
DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
VALID_START = date(2024, 1, 1)
VALID_END = date(2024, 12, 31)
MATERIALITY_FLOOR = 2.0


def fetch_trends(start: date, end: date) -> pd.DataFrame:
    pytrends = TrendReq(hl="en-US", tz=360)
    pytrends.build_payload([QUERY], timeframe=f"{start} {end}", geo="US")
    df = pytrends.interest_over_time()
    if "isPartial" in df.columns:
        df = df[~df["isPartial"]]
    freq_days = (df.index[1] - df.index[0]).days
    assert freq_days == 7, f"Expected native weekly resolution, got {freq_days}-day spacing -- do not proceed"
    out = df[[QUERY]].reset_index()
    out.columns = ["week_start", "search_interest"]
    return out


def build_dataset(start: date, end: date) -> pd.DataFrame:
    minute = load_continuous_front_month(start=start - timedelta(days=10), end=end + timedelta(days=10))
    m = build_corrected_trading_date(minute)
    daily = m.groupby("trading_date").agg(open=("open", "first"), close=("close", "last")).sort_index()
    daily.index = pd.to_datetime(daily.index)

    trends = fetch_trends(start, end)
    trends = trends[(trends["week_start"] >= pd.Timestamp(start)) & (trends["week_start"] <= pd.Timestamp(end))].reset_index(drop=True)

    rows = []
    for _, row in trends.iterrows():
        sunday = row["week_start"]
        # Next Monday: the Monday of the week AFTER this search-interest bucket's own (Sunday-starting) week.
        next_monday = sunday + pd.Timedelta(days=8)  # Sunday + 8 days = the Monday of the FOLLOWING week
        week_dates = daily.index[(daily.index >= next_monday) & (daily.index < next_monday + pd.Timedelta(days=5))]
        if len(week_dates) == 0:
            continue
        entry_date = week_dates.min()
        exit_date = week_dates.max()
        if exit_date <= entry_date:
            continue
        entry_price = daily.loc[entry_date, "open"]
        exit_price = daily.loc[exit_date, "close"]
        rows.append({"week_start": sunday, "entry_date": entry_date, "exit_date": exit_date,
                      "search_interest": row["search_interest"],
                      "mnq_return": exit_price - entry_price})

    return pd.DataFrame(rows).sort_values("week_start").reset_index(drop=True)


def test_block(data: pd.DataFrame, threshold: float, label: str):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    subset = data[data["search_interest"] >= threshold].reset_index(drop=True)
    print(f"  Qualifying weeks: n={len(subset)} (of {len(data)} total weeks), threshold={threshold:.1f}")
    if len(subset) < 5:
        print("  Too few qualifying weeks to test meaningfully.")
        return None, None, []

    # Trade return: contrarian long on every qualifying (high-fear) week.
    trade_returns = subset["mnq_return"].tolist()
    corr = block_bootstrap_correlation(subset["search_interest"].tolist(), trade_returns,
                                        block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 1 correlation (search_interest vs. long trade return): r={corr.point_estimate:+.4f}  p={corr.p_value:.4f}")

    gate2 = block_bootstrap_mean(trade_returns, block_size=1, n_bootstrap=2000, seed=0)
    print(f"  Gate 2 (sequential, n={len(trade_returns)}): mean={gate2.point_estimate:+.4f}  "
          f"p={gate2.p_value:.4f}  vs floor {MATERIALITY_FLOOR}: "
          f"{'CLEARS' if gate2.point_estimate > MATERIALITY_FLOOR else 'short'}")
    return corr, gate2, trade_returns


def main():
    print(f"DEV BLOCK: {DEV_START} -> {DEV_END}")
    dev = build_dataset(DEV_START, DEV_END)
    threshold = dev["search_interest"].quantile(0.75)
    print(f"Frozen top-quartile search-interest threshold (dev block): {threshold:.1f}")

    dev_corr, dev_gate2, dev_trades = test_block(dev, threshold, "GATE 1/2 -- DEV BLOCK")

    gate1_pass = dev_corr is not None and dev_corr.significant_at_05 and dev_corr.point_estimate > 0
    gate2_pass = dev_gate2 is not None and dev_gate2.point_estimate > MATERIALITY_FLOOR
    print(f"\nGate 1 (dev correlation, predicted POSITIVE): {'PASS' if gate1_pass else 'FAIL'}")
    print(f"Gate 2 (dev sequential cost floor): {'PASS' if gate2_pass else 'FAIL'}")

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
        hypothesis_id="H_NNN_google_trends_crash_search_mnq",
        description="Google Trends 'stock market crash' weekly search interest as a contrarian fear-extreme "
                    "signal for MNQ -- predicted POSITIVE correlation (extreme fear-search -> stronger "
                    "contrarian-long outcome), naturally sequential (non-overlapping) weekly bet construction",
        parameters={"query": QUERY, "dev_start": str(DEV_START), "dev_end": str(DEV_END),
                    "valid_start": str(VALID_START), "valid_end": str(VALID_END),
                    "frozen_threshold": float(threshold)},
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
