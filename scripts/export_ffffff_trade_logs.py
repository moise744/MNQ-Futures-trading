"""Exports the full H_FFFFFF trade log plus daily/weekly/monthly performance
CSVs, reusing the already-verified `characterize_decision_common.py` module
(byte-exact match to the frozen hypothesis's own published trade counts and
means). Budget-free (RESEARCH_RULES.md 0.14) -- pure reporting/export, not a new
hypothesis, no frozen construction touched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from scripts.characterize_decision_common import POINT_VALUE_USD, build_candidate, full_trading_calendar

MEDIUM_COST_PT = 1.0  # RESEARCH_RULES.md 0.4 MEDIUM tier, round-trip points
OUT_DIR = Path(__file__).resolve().parent.parent / "strategies" / "FFFFFF_prior_day_level_continuation_mnq"


def main():
    trades = build_candidate("FFFFFF").copy()
    cal = full_trading_calendar()

    trades["entry_ny"] = trades["entry_ts"].dt.tz_convert("America/New_York")
    trades["exit_ny"] = trades["exit_ts"].dt.tz_convert("America/New_York")
    trades["direction_label"] = trades["direction"].map({1.0: "LONG", -1.0: "SHORT"})
    trades["net_pts_medium"] = trades["trade_return"] - MEDIUM_COST_PT
    trades["net_usd_medium"] = trades["net_pts_medium"] * POINT_VALUE_USD
    trades["gross_usd"] = trades["trade_return"] * POINT_VALUE_USD

    # ---- 1. Full trade-level log ----
    trade_log = trades[[
        "date", "level_type", "direction_label", "entry_ny", "exit_ny", "holding_minutes",
        "entry_price", "stop_level", "exit_price", "exit_reason",
        "trade_return", "gross_usd", "net_pts_medium", "net_usd_medium", "mae", "mfe", "window",
    ]].copy()
    trade_log["entry_time_ny"] = trade_log["entry_ny"].dt.strftime("%Y-%m-%d %H:%M")
    trade_log["exit_time_ny"] = trade_log["exit_ny"].dt.strftime("%Y-%m-%d %H:%M")
    trade_log = trade_log.drop(columns=["entry_ny", "exit_ny"])
    trade_log = trade_log[[
        "date", "level_type", "direction_label", "entry_time_ny", "exit_time_ny", "holding_minutes",
        "entry_price", "stop_level", "exit_price", "exit_reason",
        "trade_return", "gross_usd", "net_pts_medium", "net_usd_medium", "mae", "mfe", "window",
    ]]
    trade_log.columns = [
        "date", "level_type", "direction", "entry_time_ny", "exit_time_ny", "holding_minutes",
        "entry_price", "stop_level", "exit_price", "exit_reason",
        "return_pts_gross", "return_usd_gross", "return_pts_net_medium", "return_usd_net_medium",
        "mae_pts", "mfe_pts", "window",
    ]
    trade_log = trade_log.sort_values(["date", "entry_time_ny"]).reset_index(drop=True)
    trade_log.to_csv(OUT_DIR / "trade_log.csv", index=False)
    print(f"trade_log.csv: {len(trade_log)} rows")

    # ---- 2. Daily performance (every trading day in the full calendar, incl. zero-trade days) ----
    idx = pd.Index(cal.tolist())
    gross_by_day = trades.groupby("date")["trade_return"].sum().reindex(idx, fill_value=0.0)
    n_by_day = trades.groupby("date").size().reindex(idx, fill_value=0)
    net_by_day = trades.assign(net=trades["trade_return"] - MEDIUM_COST_PT).groupby("date")["net"].sum().reindex(idx, fill_value=0.0)
    win_by_day = trades.groupby("date")["trade_return"].apply(lambda r: (r > 0).mean()).reindex(idx)

    daily = pd.DataFrame({
        "date": idx,
        "n_trades": n_by_day.values,
        "gross_pts": gross_by_day.round(2).values,
        "gross_usd": (gross_by_day * POINT_VALUE_USD).round(2).values,
        "net_pts_medium": net_by_day.where(n_by_day > 0, 0.0).round(2).values,
        "net_usd_medium": (net_by_day.where(n_by_day > 0, 0.0) * POINT_VALUE_USD).round(2).values,
        "win_rate": win_by_day.values,
    })
    daily.to_csv(OUT_DIR / "daily_performance.csv", index=False)
    print(f"daily_performance.csv: {len(daily)} rows ({int((daily['n_trades']>0).sum())} trading days with a trade)")

    # ---- 3. Weekly performance ----
    daily_indexed = daily.set_index(pd.to_datetime(daily["date"]))
    weekly_gross = daily_indexed["gross_pts"].resample("W-FRI").sum()
    weekly_net = daily_indexed["net_pts_medium"].resample("W-FRI").sum()
    weekly_n = daily_indexed["n_trades"].resample("W-FRI").sum()
    week_start = weekly_gross.index - pd.Timedelta(days=4)
    weekly = pd.DataFrame({
        "week_start": week_start.strftime("%Y-%m-%d"),
        "week_end": weekly_gross.index.strftime("%Y-%m-%d"),
        "n_trades": weekly_n.values,
        "gross_pts": weekly_gross.round(2).values,
        "gross_usd": (weekly_gross * POINT_VALUE_USD).round(2).values,
        "net_pts_medium": weekly_net.round(2).values,
        "net_usd_medium": (weekly_net * POINT_VALUE_USD).round(2).values,
    })
    weekly = weekly[weekly["n_trades"] > 0].reset_index(drop=True)  # drop weeks fully outside the sample
    weekly.to_csv(OUT_DIR / "weekly_performance.csv", index=False)
    print(f"weekly_performance.csv: {len(weekly)} rows")

    # ---- 4. Monthly performance ----
    trades_m = trades.copy()
    trades_m["yearmonth"] = pd.to_datetime(trades_m["date"]).dt.to_period("M")
    monthly_gross = trades_m.groupby("yearmonth")["trade_return"].sum()
    monthly_net = (trades_m["trade_return"] - MEDIUM_COST_PT).groupby(trades_m["yearmonth"]).sum()
    monthly_n = trades_m.groupby("yearmonth").size()
    monthly_win = trades_m.groupby("yearmonth")["trade_return"].apply(lambda r: (r > 0).mean())
    monthly_best = trades_m.groupby("yearmonth")["trade_return"].max()
    monthly_worst = trades_m.groupby("yearmonth")["trade_return"].min()
    monthly = pd.DataFrame({
        "year_month": monthly_gross.index.astype(str),
        "n_trades": monthly_n.values,
        "gross_pts": monthly_gross.round(2).values,
        "gross_usd": (monthly_gross * POINT_VALUE_USD).round(2).values,
        "net_pts_medium": monthly_net.round(2).values,
        "net_usd_medium": (monthly_net * POINT_VALUE_USD).round(2).values,
        "win_rate": monthly_win.round(4).values,
        "best_trade_pts": monthly_best.round(2).values,
        "worst_trade_pts": monthly_worst.round(2).values,
    })
    monthly.to_csv(OUT_DIR / "monthly_performance.csv", index=False)
    print(f"monthly_performance.csv: {len(monthly)} rows")

    print("\nAll 4 CSVs written to", OUT_DIR)


if __name__ == "__main__":
    main()
