"""MNQ_CAA1 -- a full historical P&L simulation under the ADOPTED execution
rules (entry: continuation-after-absorption at the prior RTH day's own
high/low; exit: 15-minute time exit, with the 3x-dev-p95 catastrophic
stop at 276.04 points / $552.08 per contract as a backstop, per v22.33;
cost: the disclosed 1.5-point round-turn assumption, per v22.10), broken
down by calendar day, ISO week, and calendar month.

IMPORTANT SCOPE NOTE: this is NOT a new hypothesis test and does not
change MNQ_CAA1's own classification (PROMISING/EXPLORATORY). It is a
concrete, honest demonstration of the already-validated Stage 1/2 record
-- applying the exact frozen rules already tested to the full available
history (2020-2025) to show what the resulting trade-by-trade P&L
actually looks like calendarized, for practical intuition. The dev/
validation split's own per-block volume threshold is preserved exactly
as originally computed (each block's own threshold from its own data
only, no cross-block leakage) -- this is a concatenation of the two
already-validated blocks' own trades, not a new construction.

1 MNQ Micro E-mini contract, $2/point. Position-sizing convention (from
v22.33): 1% of equity against the now-capped $552 max loss -> implied
account ~$55,200/contract; the $-figures below are per-contract, scale
linearly with however many contracts that account size supports.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)

HORIZON = 15
STOP_POINTS = 276.04  # 3x dev-block p95 15-min MAE (92.01pt), frozen per v22.33
ASSUMED_ROUNDTURN_COST_POINTS = 1.5
POINT_VALUE_USD = 2.0
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"

OUT_DIR = Path(__file__).resolve().parent.parent / "reports"
TRADES_CSV = OUT_DIR / "mnq_caa1_trade_log_2020_2025.csv"
DAILY_CSV = OUT_DIR / "mnq_caa1_daily_pnl_2020_2025.csv"
WEEKLY_CSV = OUT_DIR / "mnq_caa1_weekly_pnl_2020_2025.csv"
MONTHLY_CSV = OUT_DIR / "mnq_caa1_monthly_pnl_2020_2025.csv"


def get_block_events(rth_full: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(raw_block, vol_thresh)
    return marked[marked["test_dir"] != 0]


def simulate_trades(rth_full: pd.DataFrame, events: pd.DataFrame, block_label: str) -> pd.DataFrame:
    """For each event, walk the bar-by-bar path to HORIZON minutes, applying the frozen
    catastrophic stop as a backstop to the 15-minute time exit. Returns one row per trade."""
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
            "entry_ts": ts,
            "trade_date": ts.date(),
            "block": block_label,
            "direction": "LONG" if direction == 1 else "SHORT",
            "gross_pnl_pts": gross_pnl,
            "net_pnl_pts": net_pnl,
            "net_pnl_usd": net_pnl * POINT_VALUE_USD,
            "stopped_out": stopped_out,
        })
    return pd.DataFrame(rows)


def summarize_period(df: pd.DataFrame, period_col: str, label: str) -> pd.DataFrame:
    grouped = df.groupby(period_col).agg(
        n_trades=("net_pnl_usd", "count"),
        net_pnl_usd=("net_pnl_usd", "sum"),
        win_rate=("net_pnl_usd", lambda s: (s > 0).mean()),
    ).reset_index()
    grouped["cum_pnl_usd"] = grouped["net_pnl_usd"].cumsum()
    grouped["running_max_usd"] = grouped["cum_pnl_usd"].cummax()
    grouped["drawdown_usd"] = grouped["cum_pnl_usd"] - grouped["running_max_usd"]
    return grouped


def print_summary(grouped: pd.DataFrame, label: str):
    n_periods_with_trades = len(grouped)
    total_pnl = grouped["net_pnl_usd"].sum()
    win_periods = (grouped["net_pnl_usd"] > 0).sum()
    lose_periods = (grouped["net_pnl_usd"] < 0).sum()
    flat_periods = (grouped["net_pnl_usd"] == 0).sum()
    max_dd = grouped["drawdown_usd"].min()
    best = grouped.loc[grouped["net_pnl_usd"].idxmax()]
    worst = grouped.loc[grouped["net_pnl_usd"].idxmin()]
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    print(f"  Periods with >=1 trade: {n_periods_with_trades:,}")
    print(f"  Total net P&L: ${total_pnl:,.2f}")
    print(f"  Mean P&L per active period: ${grouped['net_pnl_usd'].mean():,.2f}, "
          f"median: ${grouped['net_pnl_usd'].median():,.2f}, std: ${grouped['net_pnl_usd'].std():,.2f}")
    print(f"  Winning periods: {win_periods} ({100*win_periods/n_periods_with_trades:.1f}%), "
          f"losing: {lose_periods} ({100*lose_periods/n_periods_with_trades:.1f}%), flat: {flat_periods}")
    print(f"  Best period: {best.iloc[0]} (${best['net_pnl_usd']:,.2f}, {int(best['n_trades'])} trades)")
    print(f"  Worst period: {worst.iloc[0]} (${worst['net_pnl_usd']:,.2f}, {int(worst['n_trades'])} trades)")
    print(f"  Max drawdown (peak-to-trough on the cumulative curve, this period granularity): ${max_dd:,.2f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    dev_events = get_block_events(rth, DEV_START, DEV_END)
    val_events = get_block_events(rth, VAL_START, VAL_END)

    dev_trades = simulate_trades(rth, dev_events, "dev")
    val_trades = simulate_trades(rth, val_events, "validation")
    trades = pd.concat([dev_trades, val_trades], ignore_index=True).sort_values("entry_ts").reset_index(drop=True)

    trades["entry_date"] = pd.to_datetime(trades["trade_date"])
    trades["iso_week"] = trades["entry_date"].dt.strftime("%G-W%V")
    trades["month"] = trades["entry_date"].dt.strftime("%Y-%m")

    print(f"\nTotal trades simulated: {len(trades):,} ({(trades['direction']=='LONG').sum():,} long, "
          f"{(trades['direction']=='SHORT').sum():,} short)")
    print(f"Stopped out by the catastrophic stop: {trades['stopped_out'].sum():,} "
          f"({100*trades['stopped_out'].mean():.2f}%)")
    print(f"Total net P&L, 1 contract, 2020-2025: ${trades['net_pnl_usd'].sum():,.2f}")
    print(f"Mean net P&L per trade: ${trades['net_pnl_usd'].mean():,.2f}, "
          f"win rate: {100*(trades['net_pnl_usd']>0).mean():.1f}%")

    daily = summarize_period(trades, "trade_date", "Daily")
    weekly = summarize_period(trades, "iso_week", "Weekly (ISO week)")
    monthly = summarize_period(trades, "month", "Monthly")

    print_summary(daily, "DAILY BREAKDOWN")
    print_summary(weekly, "WEEKLY BREAKDOWN")
    print_summary(monthly, "MONTHLY BREAKDOWN")

    total_trading_days = rth["trade_date"].nunique()
    print(f"\n{'=' * 78}\nSelectivity check\n{'=' * 78}")
    print(f"  Total RTH trading days in corpus (2020-2025): {total_trading_days:,}")
    print(f"  Days with >=1 MNQ_CAA1 signal: {daily.shape[0]:,} ({100*daily.shape[0]/total_trading_days:.1f}%)")
    print(f"  Mean signals per active day: {trades.groupby('trade_date').size().mean():.2f}")

    OUT_DIR.mkdir(exist_ok=True)
    trades.to_csv(TRADES_CSV, index=False)
    daily.to_csv(DAILY_CSV, index=False)
    weekly.to_csv(WEEKLY_CSV, index=False)
    monthly.to_csv(MONTHLY_CSV, index=False)
    print(f"\nWrote: {TRADES_CSV}\nWrote: {DAILY_CSV}\nWrote: {WEEKLY_CSV}\nWrote: {MONTHLY_CSV}")


if __name__ == "__main__":
    main()
