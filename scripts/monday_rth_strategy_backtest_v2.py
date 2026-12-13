"""Monday-RTH minimal strategy V2 -- descriptive trade-by-trade backtest.

Implements EXACTLY the frozen design in
`reports/MONDAY_RTH_STRATEGY_FROZEN_DESIGN_V2.md`. Single change from V1:
the stop is now 2xATR(14) computed on RTH-ONLY daily bars, not full-day
bars -- fixes the diagnosed single-session-vs-multi-day-hold mismatch.
Every other rule is identical to V1, reused not re-derived.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.monday_rth_strategy_backtest import wilder_atr, COST_TIERS_PT, PRIMARY_COST_TIER, POINT_VALUE_USD
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

RTH_START = time(9, 30)
RTH_END = time(16, 0)
ATR_PERIOD = 14
ATR_MULTIPLE = 2.0


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation, 2025 holdout excluded)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    m = build_corrected_trading_date(minute)

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    # RTH-only daily OHLC profile, for the RTH-scoped ATR (the V2 fix).
    rth_daily = rth.groupby("trading_date").agg(open=("open", "first"), high=("high", "max"),
                                                 low=("low", "min"), close=("close", "last")).sort_index()
    highs, lows, closes = rth_daily["high"].to_numpy(), rth_daily["low"].to_numpy(), rth_daily["close"].to_numpy()
    atr = wilder_atr(highs, lows, closes, ATR_PERIOD)
    rth_daily["atr_prior"] = np.r_[np.nan, atr[:-1]]  # causal: prior day's own RTH-ATR, no lookahead
    atr_by_date = rth_daily["atr_prior"]
    print(f"RTH-ATR({ATR_PERIOD}) descriptive stats (for context, not a new parameter search):")
    print(rth_daily["atr_prior"].describe().round(2).to_string())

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

        after_entry = day_bars.iloc[1:]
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
    print("SUMMARY STATISTICS (V2, RTH-scoped ATR stop)")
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

    stop_count = (tr["exit_reason"] == "stop").sum()
    stop_rate_str = f"{stop_count}/{n} ({100*stop_count/n:.1f}%)"
    net_total_str = f"{tr[net_col].sum():+.2f}pt"
    win_rate_str = f"{100*wins.mean():.1f}%"
    pos_months_str = f"{100*pos_months/n_months:.1f}%"

    print("\n=== V1 vs V2 comparison ===")
    print(f"{'':<30}{'V1 (daily ATR)':>18}{'V2 (RTH ATR)':>18}")
    print(f"{'Stop hit rate':<30}{'1/254 (0.4%)':>18}{stop_rate_str:>18}")
    print(f"{'Net total (MEDIUM)':<30}{'+5793.79pt':>18}{net_total_str:>18}")
    print(f"{'Win rate':<30}{'60.2%':>18}{win_rate_str:>18}")
    print(f"{'Profitable months':<30}{'68.3%':>18}{pos_months_str:>18}")

    tr.to_csv("reports/monday_rth_strategy_v2_trade_log.csv", index=False)
    print("\nFull trade log written to reports/monday_rth_strategy_v2_trade_log.csv")


if __name__ == "__main__":
    main()
