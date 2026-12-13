"""XAUUSD_ARLB1 + NARROW-Asian-range entry filter -- the CURRENT
recommended execution design (RESEARCH_RULES.md Sec 3a of XAUUSD_ARLB1_FINAL_
CONSOLIDATED_REPORT.md) -- a full historical P&L simulation under the
adopted rules, using the causally-verified live filter logic (engine/
live_signals.py, v22.229-230), broken down by calendar day, ISO week,
calendar month, and calendar year.

Extended through 2026-08-07 (the corpus's own newly-confirmed latest
coverage, v22.226) -- this run therefore covers MORE history than any
prior XAUUSD_ARLB1 P&L simulation, including the genuine out-of-sample
2026 holdout period.

Uses the exact same execution rules as the already-published unfiltered
simulation (xauusd_arlb1_daily_weekly_monthly_pnl.py): 60-minute time
exit, the 3x-dev-p95 catastrophic stop at 21.63 price units as a
backstop (v22.97), net of the corpus's own REAL bar-level bid/ask spread
at entry. The ONLY difference is the event population: restricted to the
causal NARROW-Asian-range tercile (90-trading-day trailing window,
v22.229's own canonical choice, matching engine/live_signals.py),
computed as one continuous rolling series (not per-block).

IMPORTANT SCOPE NOTE: not a new hypothesis test, does not change
XAUUSD_ARLB1's own classification (PROMISING/EXPLORATORY). 1 mini lot
(10oz, $10/point), the disclosed default sizing convention (v22.101).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.live_signals import xauusd_arlb1_causal_asian_threshold
from engine.xauusd_corpus import load_range
from xauusd_arlb1_asian_range_conditioning_evidence_gathering import build_asian_range_ratio
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
STOP_POINTS = 21.63
POINT_VALUE_USD = 10.0
CORPUS_END = "2026-08-07"

OUT_DIR = Path(__file__).resolve().parent.parent / "reports"
TRADES_CSV = OUT_DIR / "xauusd_arlb1_filtered_trade_log_2020_2026.csv"
DAILY_CSV = OUT_DIR / "xauusd_arlb1_filtered_daily_pnl_2020_2026.csv"
WEEKLY_CSV = OUT_DIR / "xauusd_arlb1_filtered_weekly_pnl_2020_2026.csv"
MONTHLY_CSV = OUT_DIR / "xauusd_arlb1_filtered_monthly_pnl_2020_2026.csv"
YEARLY_CSV = OUT_DIR / "xauusd_arlb1_filtered_yearly_pnl_2020_2026.csv"


def simulate_trades(block: pd.DataFrame, events: pd.DataFrame) -> pd.DataFrame:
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
    print(f"Loading XAU/USD Dukascopy corpus through {CORPUS_END}...")
    full = load_range("2020-01-01", "2026-12-31")
    labeled = build_labeled(full)
    print(f"  Corpus actually spans: {labeled.index.min()} .. {labeled.index.max()}")

    print("Computing causal Asian-range filter...")
    asian_ratio = build_asian_range_ratio(labeled)
    asian_thresh = xauusd_arlb1_causal_asian_threshold(asian_ratio)

    events_all = find_breakouts(labeled)
    events_all = events_all[events_all["break_dir"] != 0].copy()
    events_all["utc_date_ts"] = pd.to_datetime(events_all["utc_date"])
    events_all["asian_ratio"] = events_all["utc_date_ts"].map(asian_ratio)
    events_all["asian_cutoff"] = events_all["utc_date_ts"].map(asian_thresh)
    events = events_all[
        events_all["asian_ratio"].notna() & events_all["asian_cutoff"].notna()
        & (events_all["asian_ratio"] <= events_all["asian_cutoff"])
    ]
    print(f"Total filtered (NARROW-Asian-range) events: {len(events):,}")

    london = labeled[labeled["session"] == "london"]
    trades = simulate_trades(london, events).sort_values("entry_ts").reset_index(drop=True)
    trades["entry_date"] = pd.to_datetime(trades["trade_date"])
    trades["iso_week"] = trades["entry_date"].dt.strftime("%G-W%V")
    trades["month"] = trades["entry_date"].dt.strftime("%Y-%m")
    trades["year"] = trades["entry_date"].dt.strftime("%Y")

    print(f"\nTotal trades simulated: {len(trades):,} ({(trades['direction']=='LONG').sum():,} long, "
          f"{(trades['direction']=='SHORT').sum():,} short)")
    print(f"Stopped out by the catastrophic stop: {trades['stopped_out'].sum():,} ({100*trades['stopped_out'].mean():.2f}%)")
    print(f"Total net P&L, 1 mini lot, 2020-2026 YTD: ${trades['net_pnl_usd'].sum():,.2f}")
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
