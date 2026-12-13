"""Full historical P&L simulation for the MNQ multi-day extreme-move
reversal candidate's own HIGH-volume subset (v22.128-135, this
program's own strongest MARGINAL lead), calendarized by day/week/month
-- following the exact same pattern already established for `MNQ_CAA1`
(`mnq_caa1_daily_weekly_monthly_pnl.py`) and `XAUUSD_ARLB1`
(`xauusd_arlb1_daily_weekly_monthly_pnl.py`), directly so the owner's
own new monthly-consistency deployment bar (RESEARCH_RULES.md Sec 6,
[[feedback_require_monthly_consistency]]) can be checked on this
candidate too, exactly as it was checked (and failed) for the other two.

Construction: identical to the already-published Discovery-phase
result (v22.133-135) -- causal 3-day-window z-scored extreme-move
event, top/bottom decile, split into within-pooled-sample volume
terciles (v22.133's own convention), HIGH-volume tercile only, 3-day
hold (v22.132's own preferred holding period), net of the disclosed
1.5-point MNQ round-turn cost (v22.134). 1 MNQ Micro contract, $2/point.

IMPORTANT SCOPE NOTE: this is NOT a new hypothesis test and does not
change the candidate's own classification (MARGINAL). It is a concrete
calendarized demonstration of the already-published Discovery-phase
record, needed specifically to check monthly consistency and monthly
correlation against `MNQ_CAA1`/`XAUUSD_ARLB1` -- the same purpose the
owner's own already-published `_daily_weekly_monthly_pnl.py` scripts
served for those two candidates.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import EXTREME_DECILE, build_daily_closes, build_signal
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import build_daily_volume, build_volume_zscore

HOLD_DAYS = 3
ROUND_TURN_COST_POINTS = 1.5
POINT_VALUE_USD = 2.0  # 1 MNQ Micro contract

OUT_DIR = Path(__file__).resolve().parent.parent / "reports"
TRADES_CSV = OUT_DIR / "mnq_multiday_highvol_trade_log_2020_2025.csv"
DAILY_CSV = OUT_DIR / "mnq_multiday_highvol_daily_pnl_2020_2025.csv"
WEEKLY_CSV = OUT_DIR / "mnq_multiday_highvol_weekly_pnl_2020_2025.csv"
MONTHLY_CSV = OUT_DIR / "mnq_multiday_highvol_monthly_pnl_2020_2025.csv"


def build_trades(signal: pd.DataFrame, vol_z: pd.Series, daily_hilo: pd.DataFrame) -> pd.DataFrame:
    valid = signal.dropna(subset=["z"])
    lo, hi = valid["z"].quantile(EXTREME_DECILE), valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])
    vol_hi_thresh = events["vol_z"].quantile(2 / 3)
    high_events = events[events["vol_z"] >= vol_hi_thresh]

    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)
    rows = []
    for ts, row in high_events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HOLD_DAYS >= n:
            continue
        fade_dir = -row["direction"]
        entry_price = daily_hilo["close"].iloc[pos]
        exit_ts = daily_hilo.index[pos + HOLD_DAYS]
        exit_price = daily_hilo["close"].iloc[pos + HOLD_DAYS]
        gross_pts = (exit_price - entry_price) * fade_dir
        net_pts = gross_pts - ROUND_TURN_COST_POINTS
        rows.append({
            "entry_date": ts, "exit_date": exit_ts,
            "direction": "LONG" if fade_dir == 1 else "SHORT",
            "gross_pnl_pts": gross_pts, "net_pnl_pts": net_pts,
            "net_pnl_usd": net_pts * POINT_VALUE_USD,
        })
    trades = pd.DataFrame(rows).sort_values("entry_date").reset_index(drop=True)
    trades["entry_date"] = pd.to_datetime(trades["entry_date"])
    trades["iso_week"] = trades["entry_date"].dt.strftime("%G-W%V")
    trades["month"] = trades["entry_date"].dt.strftime("%Y-%m")
    return trades


def summarize_period(df: pd.DataFrame, period_col: str) -> pd.DataFrame:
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
    n_periods = len(grouped)
    total_pnl = grouped["net_pnl_usd"].sum()
    win_periods = (grouped["net_pnl_usd"] > 0).sum()
    lose_periods = (grouped["net_pnl_usd"] < 0).sum()
    max_dd = grouped["drawdown_usd"].min()
    best = grouped.loc[grouped["net_pnl_usd"].idxmax()]
    worst = grouped.loc[grouped["net_pnl_usd"].idxmin()]
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    print(f"  Periods with >=1 trade: {n_periods}")
    print(f"  Total net P&L: ${total_pnl:,.2f}")
    print(f"  Winning periods: {win_periods} ({100*win_periods/n_periods:.1f}%), "
          f"losing: {lose_periods} ({100*lose_periods/n_periods:.1f}%)")
    print(f"  Best period: {best.iloc[0]} (${best['net_pnl_usd']:,.2f})")
    print(f"  Worst period: {worst.iloc[0]} (${worst['net_pnl_usd']:,.2f})")
    print(f"  Max drawdown: ${max_dd:,.2f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    trades = build_trades(signal, vol_z, daily_hilo)
    print(f"\nTotal trades: {len(trades)} ({(trades['direction']=='LONG').sum()} long, "
          f"{(trades['direction']=='SHORT').sum()} short)")
    print(f"Total net P&L: ${trades['net_pnl_usd'].sum():,.2f}")
    print(f"Mean net P&L/trade: ${trades['net_pnl_usd'].mean():,.2f}, win rate: "
          f"{100*(trades['net_pnl_usd']>0).mean():.1f}%")

    daily = summarize_period(trades.assign(trade_date=trades["entry_date"].dt.date), "trade_date")
    weekly = summarize_period(trades, "iso_week")
    monthly = summarize_period(trades, "month")

    print_summary(daily, "DAILY BREAKDOWN")
    print_summary(weekly, "WEEKLY BREAKDOWN")
    print_summary(monthly, "MONTHLY BREAKDOWN")

    print(f"\n{'=' * 78}\nYearly breakdown\n{'=' * 78}")
    trades["year"] = trades["entry_date"].dt.year
    yearly = trades.groupby("year")["net_pnl_usd"].agg(["count", "sum"])
    print(yearly.to_string())

    OUT_DIR.mkdir(exist_ok=True)
    trades.to_csv(TRADES_CSV, index=False)
    daily.to_csv(DAILY_CSV, index=False)
    weekly.to_csv(WEEKLY_CSV, index=False)
    monthly.to_csv(MONTHLY_CSV, index=False)
    print(f"\nWrote: {TRADES_CSV}\nWrote: {DAILY_CSV}\nWrote: {WEEKLY_CSV}\nWrote: {MONTHLY_CSV}")


if __name__ == "__main__":
    main()
