"""MNQ_CAA1 + LOW-overnight-range entry filter -- the CURRENT recommended
execution design (RESEARCH_RULES.md Sec 3a of MNQ_CAA1_STAGE3_DEPLOYMENT_
READINESS.md) -- a full historical P&L simulation under the adopted
rules, using the causally-verified live filter logic (engine/
live_signals.py, v22.227-230), broken down by calendar day, ISO week,
calendar month, and calendar year.

Uses the exact same execution rules as the already-published unfiltered
simulation (mnq_caa1_daily_weekly_monthly_pnl.py): 15-minute time exit,
the 3x-dev-p95 catastrophic stop at 276.04 points/$552.08 per contract
(v22.33), the disclosed 1.5-point round-turn cost assumption (v22.10).
The ONLY difference is the event population: restricted to the causal
LOW-overnight-range tercile (90-trading-day trailing window, v22.228's
own canonical choice, matching engine/live_signals.py), computed as one
continuous rolling series across 2020-2025 (not per-block, since the
threshold is now genuinely causal -- there is no reason to split it by
block anymore).

IMPORTANT SCOPE NOTE: not a new hypothesis test, does not change
MNQ_CAA1's own classification (PROMISING/EXPLORATORY). 1 MNQ Micro
E-mini contract, $2/point.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.live_signals import (
    find_absorption_tests_causal,
    mnq_caa1_causal_orange_threshold,
    mnq_caa1_causal_vol_threshold,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range

HORIZON = 15
STOP_POINTS = 276.04
ASSUMED_ROUNDTURN_COST_POINTS = 1.5
POINT_VALUE_USD = 2.0

OUT_DIR = Path(__file__).resolve().parent.parent / "reports"
TRADES_CSV = OUT_DIR / "mnq_caa1_filtered_trade_log_2020_2025.csv"
DAILY_CSV = OUT_DIR / "mnq_caa1_filtered_daily_pnl_2020_2025.csv"
WEEKLY_CSV = OUT_DIR / "mnq_caa1_filtered_weekly_pnl_2020_2025.csv"
MONTHLY_CSV = OUT_DIR / "mnq_caa1_filtered_monthly_pnl_2020_2025.csv"
YEARLY_CSV = OUT_DIR / "mnq_caa1_filtered_yearly_pnl_2020_2025.csv"


def simulate_trades(rth_full: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
    highs, lows, closes = rth_full["high"], rth_full["low"], rth_full["close"]
    idx_pos = {ts: i for i, ts in enumerate(rth_full.index)}
    n = len(rth_full)
    rows = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        direction = row["test_dir"]
        entry_price = closes.iloc[pos]
        end_pos = min(pos + HORIZON, n - 1)
        highs_fwd = highs.iloc[pos + 1:end_pos + 1].to_numpy()
        lows_fwd = lows.iloc[pos + 1:end_pos + 1].to_numpy()
        closes_fwd = closes.iloc[pos + 1:end_pos + 1].to_numpy()
        if len(closes_fwd) == 0:
            continue
        if direction == 1:
            running_mae = np.maximum.accumulate(entry_price - lows_fwd)
            close_pnl = closes_fwd - entry_price
        else:
            running_mae = np.maximum.accumulate(highs_fwd - entry_price)
            close_pnl = entry_price - closes_fwd

        hit = np.where(running_mae >= STOP_POINTS)[0]
        stopped_out = len(hit) > 0
        gross_pnl = -STOP_POINTS if stopped_out else close_pnl[min(HORIZON, len(close_pnl)) - 1]
        net_pnl = gross_pnl - ASSUMED_ROUNDTURN_COST_POINTS
        rows.append({
            "entry_ts": ts, "trade_date": ts.date(), "direction": "LONG" if direction == 1 else "SHORT",
            "gross_pnl_pts": gross_pnl, "net_pnl_pts": net_pnl, "net_pnl_usd": net_pnl * POINT_VALUE_USD,
            "stopped_out": stopped_out,
        })
    return pd.DataFrame(rows)


def summarize_period(df: pd.DataFrame, period_col: str) -> pd.DataFrame:
    grouped = df.groupby(period_col).agg(
        n_trades=("net_pnl_usd", "count"), net_pnl_usd=("net_pnl_usd", "sum"),
        win_rate=("net_pnl_usd", lambda s: (s > 0).mean()),
    ).reset_index()
    grouped["cum_pnl_usd"] = grouped["net_pnl_usd"].cumsum()
    grouped["running_max_usd"] = grouped["cum_pnl_usd"].cummax()
    grouped["drawdown_usd"] = grouped["cum_pnl_usd"] - grouped["running_max_usd"]
    return grouped


def print_summary(grouped: pd.DataFrame, label: str):
    n = len(grouped)
    total_pnl = grouped["net_pnl_usd"].sum()
    win_periods = (grouped["net_pnl_usd"] > 0).sum()
    lose_periods = (grouped["net_pnl_usd"] < 0).sum()
    max_dd = grouped["drawdown_usd"].min()
    best = grouped.loc[grouped["net_pnl_usd"].idxmax()]
    worst = grouped.loc[grouped["net_pnl_usd"].idxmin()]
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    print(f"  Periods with >=1 trade: {n:,}")
    print(f"  Total net P&L: ${total_pnl:,.2f}")
    print(f"  Mean P&L per active period: ${grouped['net_pnl_usd'].mean():,.2f}, median: ${grouped['net_pnl_usd'].median():,.2f}")
    print(f"  Winning periods: {win_periods} ({100*win_periods/n:.1f}%), losing: {lose_periods} ({100*lose_periods/n:.1f}%)")
    print(f"  Best period: {best.iloc[0]} (${best['net_pnl_usd']:,.2f}, {int(best['n_trades'])} trades)")
    print(f"  Worst period: {worst.iloc[0]} (${worst['net_pnl_usd']:,.2f}, {int(worst['n_trades'])} trades)")
    print(f"  Max drawdown (this granularity): ${max_dd:,.2f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    daily_hi = rth.groupby("trade_date")["high"].max()
    daily_lo = rth.groupby("trade_date")["low"].min()
    dates_sorted = sorted(daily_hi.index)
    prior_hi = {d: np.nan for d in dates_sorted}
    prior_lo = {d: np.nan for d in dates_sorted}
    for i in range(1, len(dates_sorted)):
        prior_hi[dates_sorted[i]] = daily_hi[dates_sorted[i - 1]]
        prior_lo[dates_sorted[i]] = daily_lo[dates_sorted[i - 1]]
    rth["prior_day_high"] = rth["trade_date"].map(prior_hi)
    rth["prior_day_low"] = rth["trade_date"].map(prior_lo)

    vol_avg = rth["volume"].rolling(20 * 390, min_periods=390).mean().shift(1)
    rth["vol_ratio"] = rth["volume"] / vol_avg
    vol_thresh = mnq_caa1_causal_vol_threshold(rth["vol_ratio"])
    evaluated = find_absorption_tests_causal(rth, vol_thresh)

    print("Computing causal overnight-range filter...")
    orange = build_daily_overnight_range(full, rth)
    orange["orange_avg20"] = orange["overnight_range"].shift(1).rolling(20).mean()
    daily_orange_ratio = orange["overnight_range"] / orange["orange_avg20"]
    orange_thresh = mnq_caa1_causal_orange_threshold(daily_orange_ratio)

    evaluated["trade_date_ts"] = pd.to_datetime(evaluated["trade_date"])
    evaluated["orange_ratio"] = evaluated["trade_date_ts"].map(daily_orange_ratio)
    evaluated["orange_cutoff"] = evaluated["trade_date_ts"].map(orange_thresh)
    events = evaluated[
        (evaluated["test_dir"] != 0) & evaluated["orange_ratio"].notna() & evaluated["orange_cutoff"].notna()
        & (evaluated["orange_ratio"] <= evaluated["orange_cutoff"])
    ]
    print(f"Total filtered (LOW-overnight-range) events: {len(events):,}")

    trades = simulate_trades(rth, events).sort_values("entry_ts").reset_index(drop=True)
    trades["entry_date"] = pd.to_datetime(trades["trade_date"])
    trades["iso_week"] = trades["entry_date"].dt.strftime("%G-W%V")
    trades["month"] = trades["entry_date"].dt.strftime("%Y-%m")
    trades["year"] = trades["entry_date"].dt.strftime("%Y")

    print(f"\nTotal trades simulated: {len(trades):,} ({(trades['direction']=='LONG').sum():,} long, "
          f"{(trades['direction']=='SHORT').sum():,} short)")
    print(f"Stopped out by the catastrophic stop: {trades['stopped_out'].sum():,} ({100*trades['stopped_out'].mean():.2f}%)")
    print(f"Total net P&L, 1 contract, 2020-2025: ${trades['net_pnl_usd'].sum():,.2f}")
    print(f"Mean net P&L per trade: ${trades['net_pnl_usd'].mean():,.2f}, win rate: {100*(trades['net_pnl_usd']>0).mean():.1f}%")

    daily = summarize_period(trades, "trade_date")
    weekly = summarize_period(trades, "iso_week")
    monthly = summarize_period(trades, "month")
    yearly = summarize_period(trades, "year")

    print_summary(daily, "DAILY BREAKDOWN")
    print_summary(weekly, "WEEKLY BREAKDOWN")
    print_summary(monthly, "MONTHLY BREAKDOWN")
    print_summary(yearly, "YEARLY BREAKDOWN")

    print(f"\n{'=' * 78}\nYearly detail\n{'=' * 78}")
    for _, r in yearly.iterrows():
        print(f"  {r['year']}: {int(r['n_trades'])} trades, ${r['net_pnl_usd']:,.2f}, win rate {100*r['win_rate']:.1f}%")

    print(f"\n{'=' * 78}\nMonthly detail (all {len(monthly)} active months)\n{'=' * 78}")
    losing_months = (monthly["net_pnl_usd"] < 0).sum()
    print(f"  Losing months: {losing_months}/{len(monthly)} ({100*losing_months/len(monthly):.1f}%)")

    OUT_DIR.mkdir(exist_ok=True)
    trades.to_csv(TRADES_CSV, index=False)
    daily.to_csv(DAILY_CSV, index=False)
    weekly.to_csv(WEEKLY_CSV, index=False)
    monthly.to_csv(MONTHLY_CSV, index=False)
    yearly.to_csv(YEARLY_CSV, index=False)
    print(f"\nWrote: {TRADES_CSV}\nWrote: {DAILY_CSV}\nWrote: {WEEKLY_CSV}\nWrote: {MONTHLY_CSV}\nWrote: {YEARLY_CSV}")


if __name__ == "__main__":
    main()
