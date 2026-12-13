"""XAUUSD_ARLB1 -- a full historical P&L simulation under the ADOPTED
execution rules (entry: fade the London session's own first close beyond
the Asian/Tokyo session's own high/low; exit: 60-minute time exit, with
the 3x-dev-p95 catastrophic stop at 21.63 price units as a backstop, per
v22.97; cost: the corpus's own REAL bar-level bid/ask spread at entry,
not a flat assumption), broken down by calendar day, ISO week, and
calendar month. Part of the owner-directed deployment-readiness audit.

IMPORTANT SCOPE NOTE: this is NOT a new hypothesis test and does not
change XAUUSD_ARLB1's own classification (PROMISING/EXPLORATORY). It is
a concrete, honest demonstration of the already-validated Stage 1/2
record, calendarized for practical intuition -- a concatenation of the
two already-validated blocks' own trades, not a new construction.

1 mini lot (10oz, $10/point), the disclosed default position-sizing
convention from v22.101 -- $-figures below scale linearly with lot size
(multiply by 10 for a standard 100oz lot, divide by 10 for a micro 1oz
lot, per the conversion table already published).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
STOP_POINTS = 21.63  # 3x dev-block p95 60-min MAE (7.21pt), frozen per v22.97
POINT_VALUE_USD = 10.0  # mini lot (10oz), disclosed default per v22.101
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"

OUT_DIR = Path(__file__).resolve().parent.parent / "reports"
TRADES_CSV = OUT_DIR / "xauusd_arlb1_trade_log_2020_2025.csv"
DAILY_CSV = OUT_DIR / "xauusd_arlb1_daily_pnl_2020_2025.csv"
WEEKLY_CSV = OUT_DIR / "xauusd_arlb1_weekly_pnl_2020_2025.csv"
MONTHLY_CSV = OUT_DIR / "xauusd_arlb1_monthly_pnl_2020_2025.csv"


def get_block_events(full: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_breakouts(block)
    return marked[marked["break_dir"] != 0], block


def simulate_trades(full_labeled: pd.DataFrame, events: pd.DataFrame, block: pd.DataFrame, block_label: str) -> pd.DataFrame:
    highs, lows, closes, spread = block["high"], block["low"], block["close"], block["spread"]
    idx_pos = {ts: i for i, ts in enumerate(block.index)}
    n = len(block)
    rows = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        direction = -row["break_dir"]  # fade direction
        entry_price = closes.iloc[pos]
        entry_spread = spread.iloc[pos]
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
        net_pnl = gross_pnl - entry_spread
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
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    dev_events, dev_block = get_block_events(labeled, DEV_START, DEV_END)
    val_events, val_block = get_block_events(labeled, VAL_START, VAL_END)

    dev_trades = simulate_trades(labeled, dev_events, dev_block, "dev")
    val_trades = simulate_trades(labeled, val_events, val_block, "validation")
    trades = pd.concat([dev_trades, val_trades], ignore_index=True).sort_values("entry_ts").reset_index(drop=True)

    trades["entry_date"] = pd.to_datetime(trades["trade_date"])
    trades["iso_week"] = trades["entry_date"].dt.strftime("%G-W%V")
    trades["month"] = trades["entry_date"].dt.strftime("%Y-%m")

    print(f"\nTotal trades simulated: {len(trades):,} ({(trades['direction']=='LONG').sum():,} long, "
          f"{(trades['direction']=='SHORT').sum():,} short)")
    print(f"Stopped out by the catastrophic stop: {trades['stopped_out'].sum():,} "
          f"({100*trades['stopped_out'].mean():.2f}%)")
    print(f"Total net P&L, 1 mini lot (10oz), 2020-2025: ${trades['net_pnl_usd'].sum():,.2f}")
    print(f"Mean net P&L per trade: ${trades['net_pnl_usd'].mean():,.2f}, "
          f"win rate: {100*(trades['net_pnl_usd']>0).mean():.1f}%")

    daily = summarize_period(trades, "trade_date", "Daily")
    weekly = summarize_period(trades, "iso_week", "Weekly (ISO week)")
    monthly = summarize_period(trades, "month", "Monthly")

    print_summary(daily, "DAILY BREAKDOWN")
    print_summary(weekly, "WEEKLY BREAKDOWN")
    print_summary(monthly, "MONTHLY BREAKDOWN")

    total_days = labeled.index.normalize().nunique()
    print(f"\n{'=' * 78}\nSelectivity / capacity check\n{'=' * 78}")
    print(f"  Total calendar days in corpus (2020-2025): {total_days:,}")
    print(f"  Days with >=1 XAUUSD_ARLB1 signal: {daily.shape[0]:,}")
    print(f"  Mean signals per active day: {trades.groupby('trade_date').size().mean():.2f}")
    print(f"  Max signals in a single day: {trades.groupby('trade_date').size().max()}")

    OUT_DIR.mkdir(exist_ok=True)
    trades.to_csv(TRADES_CSV, index=False)
    daily.to_csv(DAILY_CSV, index=False)
    weekly.to_csv(WEEKLY_CSV, index=False)
    monthly.to_csv(MONTHLY_CSV, index=False)
    print(f"\nWrote: {TRADES_CSV}\nWrote: {DAILY_CSV}\nWrote: {WEEKLY_CSV}\nWrote: {MONTHLY_CSV}")


if __name__ == "__main__":
    main()
