"""Monday-RTH minimal strategy -- descriptive trade-by-trade backtest.

Implements EXACTLY the frozen design in
`reports/MONDAY_RTH_STRATEGY_FROZEN_DESIGN.md`. Not a new hypothesis test
(no p-value decision rule) -- a descriptive strategy-assembly exercise,
per the owner's own explicit instruction. Every rule (entry, stop, exit,
sample) was fixed before this script computed any result.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

RTH_START = time(9, 30)
RTH_END = time(16, 0)
ATR_PERIOD = 14
ATR_MULTIPLE = 2.0
POINT_VALUE_USD = 2.0
COST_TIERS_PT = {"LOW": 0.5, "MEDIUM": 1.0, "HIGH": 2.0}
PRIMARY_COST_TIER = "MEDIUM"


def wilder_atr(high: np.ndarray, low: np.ndarray, close: np.ndarray, period: int) -> np.ndarray:
    n = len(close)
    tr = np.full(n, np.nan)
    tr[0] = high[0] - low[0]
    for i in range(1, n):
        tr[i] = max(high[i] - low[i], abs(high[i] - close[i - 1]), abs(low[i] - close[i - 1]))
    atr = np.full(n, np.nan)
    if n > period:
        atr[period - 1] = tr[:period].mean()
        for i in range(period, n):
            atr[i] = (atr[i - 1] * (period - 1) + tr[i]) / period
    return atr


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation, 2025 holdout excluded)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    m = build_corrected_trading_date(minute)

    # Daily OHLC profile per corrected trading_date, for causal ATR (matches H_S's own established convention).
    daily = m.groupby("trading_date").agg(open=("open", "first"), high=("high", "max"),
                                           low=("low", "min"), close=("close", "last")).sort_index()
    highs, lows, closes = daily["high"].to_numpy(), daily["low"].to_numpy(), daily["close"].to_numpy()
    atr = wilder_atr(highs, lows, closes, ATR_PERIOD)
    daily["atr_prior"] = np.r_[np.nan, atr[:-1]]  # causal: prior day's own ATR, no lookahead
    atr_by_date = daily["atr_prior"]

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    trades = []
    for d, day_bars in sorted(rth_by_date.items()):
        if d.weekday() != 0 or len(day_bars) < 30:
            continue
        atr_prior = atr_by_date.get(d)
        if atr_prior is None or pd.isna(atr_prior):
            continue

        entry_price = day_bars["open"].iloc[0]
        entry_ts = day_bars.index[0]
        stop_level = entry_price - ATR_MULTIPLE * atr_prior

        after_entry = day_bars.iloc[1:]  # bars strictly after the entry bar
        stop_hit = after_entry[after_entry["low"] <= stop_level]
        if len(stop_hit) > 0:
            exit_price = stop_level
            exit_ts = stop_hit.index[0]
            exit_reason = "stop"
        else:
            exit_price = day_bars["close"].iloc[-1]
            exit_ts = day_bars.index[-1]
            exit_reason = "rth_close"

        gross_pts = exit_price - entry_price
        trades.append({"date": d, "entry_ts": entry_ts, "exit_ts": exit_ts, "entry_price": entry_price,
                        "exit_price": exit_price, "stop_level": stop_level, "atr_prior": atr_prior,
                        "gross_pts": gross_pts, "exit_reason": exit_reason})

    tr = pd.DataFrame(trades).sort_values("date").reset_index(drop=True)
    print(f"\nTotal Monday trades: {len(tr)}")
    print(f"Exits via stop: {(tr['exit_reason'] == 'stop').sum()}   Exits at RTH close: {(tr['exit_reason'] == 'rth_close').sum()}")

    for tier, cost_pt in COST_TIERS_PT.items():
        tr[f"net_pts_{tier}"] = tr["gross_pts"] - cost_pt
    net_col = f"net_pts_{PRIMARY_COST_TIER}"

    print("\n" + "=" * 78)
    print(f"TRADE-BY-TRADE LOG (first 10 and last 10 of {len(tr)})")
    print("=" * 78)
    show_cols = ["date", "entry_price", "exit_price", "gross_pts", net_col, "exit_reason"]
    print(pd.concat([tr[show_cols].head(10), tr[show_cols].tail(10)]).to_string(index=False))

    print("\n" + "=" * 78)
    print("SUMMARY STATISTICS")
    print("=" * 78)
    n = len(tr)
    gross = tr["gross_pts"]
    net = tr[net_col]
    wins = net > 0
    print(f"n trades: {n}")
    print(f"Win rate (net, {PRIMARY_COST_TIER} cost): {100*wins.mean():.1f}% ({wins.sum()}/{n})")
    print(f"Gross mean/median: {gross.mean():+.2f} / {gross.median():+.2f} pts")
    print(f"Net mean/median ({PRIMARY_COST_TIER}): {net.mean():+.2f} / {net.median():+.2f} pts")
    for tier, cost_pt in COST_TIERS_PT.items():
        col = f"net_pts_{tier}"
        print(f"  Net total ({tier}, {cost_pt}pt RT): {tr[col].sum():+.2f} pts "
              f"(${tr[col].sum()*POINT_VALUE_USD:+,.2f}/contract)")

    # Equity curve, drawdown, losing streaks -- computed on the primary (MEDIUM) net series
    equity = net.cumsum()
    running_max = equity.cummax()
    drawdown = equity - running_max
    max_dd_pts = drawdown.min()
    max_dd_idx = drawdown.idxmin()
    print(f"\nMax drawdown ({PRIMARY_COST_TIER} net, equity curve): {max_dd_pts:.2f} pts "
          f"(${max_dd_pts*POINT_VALUE_USD:,.2f}/contract), occurring at trade #{max_dd_idx+1} ({tr['date'].iloc[max_dd_idx]})")

    is_loss = net <= 0
    streak, worst_streak, worst_streak_end = 0, 0, None
    for i, loss in enumerate(is_loss):
        if loss:
            streak += 1
            if streak > worst_streak:
                worst_streak = streak
                worst_streak_end = tr["date"].iloc[i]
        else:
            streak = 0
    print(f"Worst losing streak: {worst_streak} consecutive losing trades (ending {worst_streak_end})")

    print("\n" + "=" * 78)
    print(f"MONTHLY P&L ({PRIMARY_COST_TIER} net)")
    print("=" * 78)
    tr["year_month"] = pd.to_datetime(tr["date"]).dt.to_period("M")
    monthly = tr.groupby("year_month")[net_col].agg(["sum", "count"])
    print(monthly.to_string())

    n_months = len(monthly)
    pos_months = (monthly["sum"] > 0).sum()
    print(f"\nTotal months with >=1 trade: {n_months}")
    print(f"Profitable months: {pos_months}/{n_months} = {100*pos_months/n_months:.1f}%")
    print(f"Worst month: {monthly['sum'].min():+.2f} pts ({monthly['sum'].idxmin()})")
    print(f"Best month: {monthly['sum'].max():+.2f} pts ({monthly['sum'].idxmax()})")
    print(f"Monthly mean/median: {monthly['sum'].mean():+.2f} / {monthly['sum'].median():+.2f} pts")
    print(f"Monthly std dev: {monthly['sum'].std():.2f} pts")

    print("\n=== Monthly P&L distribution (deciles) ===")
    print(monthly["sum"].describe(percentiles=[0.1, 0.25, 0.5, 0.75, 0.9]).round(2).to_string())

    print("\n=== Year breakdown (descriptive) ===")
    tr["year"] = pd.to_datetime(tr["date"]).dt.year
    for yr, grp in tr.groupby("year"):
        yr_net = grp[net_col]
        print(f"  {yr}: n={len(grp)}, sum={yr_net.sum():+.2f}pt, mean={yr_net.mean():+.2f}pt, "
              f"win_rate={100*(yr_net>0).mean():.1f}%")

    tr.to_csv("reports/monday_rth_strategy_trade_log.csv", index=False)
    print("\nFull trade log written to reports/monday_rth_strategy_trade_log.csv")


if __name__ == "__main__":
    main()
