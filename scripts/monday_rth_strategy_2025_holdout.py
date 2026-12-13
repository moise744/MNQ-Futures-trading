"""Monday-RTH minimal strategy -- ONE-SHOT 2025 HOLDOUT TEST.

This is the project's single, one-shot 2025 holdout (RESEARCH_RULES.md 0.8), spent
here on the frozen Monday-RTH design, per the owner's own explicit
authorization (2026-08-14). It is touched exactly once, for this purpose,
and never again re-run with different parameters based on what this run
produces.

Implements EXACTLY the frozen design in
`reports/MONDAY_RTH_STRATEGY_FROZEN_DESIGN.md` (the V1 design -- unconditional
long at RTH open every Monday, 2xATR(14) stop reused verbatim from H_S,
exit at RTH close if not stopped, MEDIUM cost tier as primary), settled as
the final design per `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md` section 4
(V1/V2 equivalent, V3 rejected). NOT ONE parameter here differs from
`scripts/monday_rth_strategy_backtest.py` -- the only change is the date
range and which year's trades are reported.

Data is loaded continuously from 2020-01-01 so the causal ATR(14) series is
computed on real trailing history at the 2025 boundary, exactly as the
original design requires ("computed causally as of the prior trading day's
close") -- restricting the load window to 2025 alone would be a genuine
methodology change, not a neutral holdout scoping decision.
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
HOLDOUT_YEAR = 2025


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
    print("Loading MNQ 1-minute continuous front-month, 2020-2025 (ATR computed continuously; "
          "only 2025 trades reported -- the one-shot holdout year)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2025, 12, 31))
    m = build_corrected_trading_date(minute)

    daily = m.groupby("trading_date").agg(open=("open", "first"), high=("high", "max"),
                                           low=("low", "min"), close=("close", "last")).sort_index()
    highs, lows, closes = daily["high"].to_numpy(), daily["low"].to_numpy(), daily["close"].to_numpy()
    atr = wilder_atr(highs, lows, closes, ATR_PERIOD)
    daily["atr_prior"] = np.r_[np.nan, atr[:-1]]
    atr_by_date = daily["atr_prior"]

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    trades = []
    for d, day_bars in sorted(rth_by_date.items()):
        if d.year != HOLDOUT_YEAR:
            continue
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
    print(f"\nTotal Monday trades (2025 holdout): {len(tr)}")
    print(f"Exits via stop: {(tr['exit_reason'] == 'stop').sum()}   Exits at RTH close: {(tr['exit_reason'] == 'rth_close').sum()}")

    for tier, cost_pt in COST_TIERS_PT.items():
        tr[f"net_pts_{tier}"] = tr["gross_pts"] - cost_pt
    net_col = f"net_pts_{PRIMARY_COST_TIER}"

    print("\n" + "=" * 78)
    print("FULL TRADE-BY-TRADE LOG (2025 holdout)")
    print("=" * 78)
    show_cols = ["date", "entry_price", "exit_price", "gross_pts", net_col, "exit_reason"]
    print(tr[show_cols].to_string(index=False))

    print("\n" + "=" * 78)
    print("SUMMARY STATISTICS -- 2025 ONE-SHOT HOLDOUT")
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
    max_dd_pts = drawdown.min() if len(drawdown) else float("nan")
    max_dd_idx = drawdown.idxmin() if len(drawdown) else None
    if max_dd_idx is not None:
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
    print(f"MONTHLY P&L ({PRIMARY_COST_TIER} net) -- 2025 holdout")
    print("=" * 78)
    tr["year_month"] = pd.to_datetime(tr["date"]).dt.to_period("M")
    monthly = tr.groupby("year_month")[net_col].agg(["sum", "count"])
    print(monthly.to_string())

    n_months = len(monthly)
    pos_months = (monthly["sum"] > 0).sum()
    print(f"\nTotal months with >=1 trade: {n_months}")
    print(f"Profitable months: {pos_months}/{n_months} = {100*pos_months/n_months:.1f}%")
    if n_months:
        print(f"Worst month: {monthly['sum'].min():+.2f} pts ({monthly['sum'].idxmin()})")
        print(f"Best month: {monthly['sum'].max():+.2f} pts ({monthly['sum'].idxmax()})")
        print(f"Monthly mean/median: {monthly['sum'].mean():+.2f} / {monthly['sum'].median():+.2f} pts")
        print(f"Monthly std dev: {monthly['sum'].std():.2f} pts")

    tr.to_csv("reports/monday_rth_strategy_2025_holdout_trade_log.csv", index=False)
    print("\nFull trade log written to reports/monday_rth_strategy_2025_holdout_trade_log.csv")

    # Comparison against the dev+validation (2020-2024) figures already on record
    print("\n" + "=" * 78)
    print("COMPARISON vs. 2020-2024 (already on record, MONDAY_RTH_STRATEGY_BACKTEST_RESULTS.md)")
    print("=" * 78)
    print("2020-2024: n=254-257, win rate 60.2%, 68.3% of months profitable (per prior report)")
    print(f"2025 holdout: n={n}, win rate {100*wins.mean():.1f}%, "
          f"{100*pos_months/n_months:.1f}% of months profitable" if n_months else "2025 holdout: no qualifying trades")


if __name__ == "__main__":
    main()
