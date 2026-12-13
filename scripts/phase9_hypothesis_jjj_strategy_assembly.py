"""Phase 9 -- Hypothesis JJJ strategy assembly: frozen design (entry,
1-day hold, no stop -- confirmed best) assembled for RESEARCH_RULES.md 0.23's
standing disclosure requirements. Not logged against the variant budget.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import sharpe_ratio

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
DOLLAR_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dtwexbgs.csv"


def load_dollar() -> pd.Series:
    d = pd.read_csv(DOLLAR_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading MNQ {DEV_START} -> {DEV_END}...")
    minute = load_continuous_front_month(start=DEV_START, end=DEV_END, roll_adjust=True)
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
    merged["trade_return"] = merged["close"] - merged["prior_close"]
    valid = merged.dropna(subset=["dollar_change", "trade_return", "prior_close"]).reset_index(drop=True)

    trade_side = -np.sign(valid["dollar_change"])
    valid["trade_return"] = trade_side * valid["trade_return"]

    print("\n" + "=" * 70)
    print("AGGREGATE STATS (frozen design: entry, 1-day hold, NO STOP)")
    print("=" * 70)
    total = valid["trade_return"].sum()
    mean = valid["trade_return"].mean()
    win_rate = (valid["trade_return"] > 0).mean()
    sr = sharpe_ratio(valid["trade_return"].tolist())
    print(f"  n trades: {len(valid)}")
    print(f"  Total return: {total:+.2f} pts")
    print(f"  Mean per trade: {mean:+.4f} pts")
    print(f"  Win rate: {win_rate*100:.1f}%")
    print(f"  Sharpe (per-trade): {sr:+.4f}")

    print("\n" + "=" * 70)
    print("RESEARCH_RULES.md 0.23 -- DAY-TRADING (SAME-DAY CLOSEOUT) FEASIBILITY")
    print("=" * 70)
    print("  Entry: prior day's close. Exit: signal day's close.")
    print("  This construction crosses one full overnight session boundary -- NOT same-day closeable")
    print("  as currently constructed. For MNQ, 0.23's hard intraday-only requirement applies to the")
    print("  FINAL DEPLOYED strategy specifically -- this construction would NOT currently qualify as-is.")

    print("\n" + "=" * 70)
    print("RESEARCH_RULES.md 0.23 -- MONTHLY P&L CONSISTENCY")
    print("=" * 70)
    valid["month"] = valid["date"].dt.tz_localize(None).dt.to_period("M")
    monthly = valid.groupby("month")["trade_return"].sum()
    print(f"  Months with >=1 trade: {len(monthly)}")
    print(f"  Profitable months: {(monthly > 0).mean()*100:.1f}%")
    print(f"  Best month: {monthly.max():+.2f} pts ({monthly.idxmax()})")
    print(f"  Worst month: {monthly.min():+.2f} pts ({monthly.idxmin()})")
    print(f"  Mean monthly P&L: {monthly.mean():+.2f} pts")
    cum = monthly.cumsum()
    running_max = cum.cummax()
    drawdown = cum - running_max
    print(f"  Max cumulative (peak-to-trough) monthly drawdown: {drawdown.min():+.2f} pts")

    print("\n" + "=" * 70)
    print("STAGE 2 -- CAPITAL ESTIMATE (RESEARCH_RULES.md 0.1/0.14)")
    print("=" * 70)
    worst_trade = valid["trade_return"].min()
    print(f"  Worst single historical trade: {worst_trade:+.2f} pts")
    print(f"  In dollars (1 contract, $0.50/0.25pt tick value): ${worst_trade*(0.50/0.25):+.2f}")
    print(f"  No price stop (design confirmed best) -- sized against worst historical trade,")
    print(f"  same convention as the Monday-RTH strategy's own no-stop capital framework.")


if __name__ == "__main__":
    main()
