"""Phase 9 -- Hypothesis JJJ full trade-by-trade log, plus daily/weekly/
monthly aggregation, across the complete tested history (2020-2025:
dev + validation + holdout, combined for a full descriptive picture --
the 2025 segment was already independently checked in the prior
diagnostic, so combining here is a reporting exercise, not a new peek).
NOT logged against the variant budget -- pure reporting on an
already-fully-tested, frozen design.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month

FULL_START = date(2020, 1, 1)
FULL_END = date(2025, 12, 31)
DOLLAR_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dtwexbgs.csv"
OUT_DIR = Path(__file__).resolve().parent / ".." / "strategies" / "JJJ_dollar_strength_mnq"


def load_dollar() -> pd.Series:
    d = pd.read_csv(DOLLAR_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading MNQ {FULL_START} -> {FULL_END}...")
    minute = load_continuous_front_month(start=FULL_START, end=FULL_END, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    dollar = load_dollar()
    d_df = dollar.to_frame(name="dollar")
    d_df["date"] = d_df.index.normalize()

    merged = pd.merge(daily, d_df[["date", "dollar"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["dollar_change"] = merged["dollar"].diff()
    merged["prior_close"] = merged["close"].shift(1)
    merged["direction"] = -np.sign(merged["dollar_change"])
    merged["trade_return"] = merged["direction"] * (merged["close"] - merged["prior_close"])
    trades = merged.dropna(subset=["dollar_change", "trade_return"]).reset_index(drop=True)
    trades["side"] = trades["direction"].map({1.0: "LONG", -1.0: "SHORT"})
    trades["date_only"] = trades["date"].dt.tz_localize(None)

    # ---- Full daily trade log ----
    daily_log = trades[["date_only", "side", "dollar_change", "prior_close", "close", "trade_return"]].copy()
    daily_log.columns = ["date", "side", "dollar_change", "entry_price", "exit_price", "return_pts"]
    daily_path = OUT_DIR / "daily_trade_log.csv"
    daily_log.to_csv(daily_path, index=False)
    print(f"Saved {len(daily_log)} daily trades to {daily_path}")

    # ---- Weekly aggregation ----
    trades["week"] = trades["date_only"].dt.to_period("W")
    weekly = trades.groupby("week").agg(
        n_trades=("trade_return", "size"),
        total_return=("trade_return", "sum"),
        win_rate=("trade_return", lambda s: (s > 0).mean()),
    ).reset_index()
    weekly["week"] = weekly["week"].astype(str)
    weekly_path = OUT_DIR / "weekly_performance.csv"
    weekly.to_csv(weekly_path, index=False)
    print(f"Saved {len(weekly)} weekly rows to {weekly_path}")

    # ---- Monthly aggregation ----
    trades["month"] = trades["date_only"].dt.to_period("M")
    monthly = trades.groupby("month").agg(
        n_trades=("trade_return", "size"),
        total_return=("trade_return", "sum"),
        win_rate=("trade_return", lambda s: (s > 0).mean()),
        best_trade=("trade_return", "max"),
        worst_trade=("trade_return", "min"),
    ).reset_index()
    monthly["month"] = monthly["month"].astype(str)
    monthly_path = OUT_DIR / "monthly_performance.csv"
    monthly.to_csv(monthly_path, index=False)
    print(f"Saved {len(monthly)} monthly rows to {monthly_path}")

    # ---- Summary stats ----
    print("\n" + "=" * 70)
    print("FULL-HISTORY SUMMARY (2020-2025, dev+validation+holdout combined)")
    print("=" * 70)
    print(f"  Total trades: {len(trades)}")
    print(f"  Total return: {trades['trade_return'].sum():+.2f} pts")
    print(f"  Win rate: {(trades['trade_return']>0).mean()*100:.1f}%")
    print(f"  Best single trade: {trades['trade_return'].max():+.2f} pts on {trades.loc[trades['trade_return'].idxmax(),'date_only'].date()}")
    print(f"  Worst single trade: {trades['trade_return'].min():+.2f} pts on {trades.loc[trades['trade_return'].idxmin(),'date_only'].date()}")

    print(f"\n  Weekly: {len(weekly)} weeks, {(weekly['total_return']>0).mean()*100:.1f}% profitable weeks, "
          f"best week {weekly['total_return'].max():+.2f}, worst week {weekly['total_return'].min():+.2f}")
    print(f"  Monthly: {len(monthly)} months, {(monthly['total_return']>0).mean()*100:.1f}% profitable months, "
          f"best month {monthly['total_return'].max():+.2f}, worst month {monthly['total_return'].min():+.2f}")

    cum_m = monthly.set_index("month")["total_return"].cumsum()
    dd_m = (cum_m - cum_m.cummax())
    print(f"  Max cumulative (peak-to-trough) monthly drawdown: {dd_m.min():+.2f} pts")

    cum_w = weekly.set_index("week")["total_return"].cumsum()
    dd_w = (cum_w - cum_w.cummax())
    print(f"  Max cumulative (peak-to-trough) weekly drawdown: {dd_w.min():+.2f} pts")


if __name__ == "__main__":
    main()
