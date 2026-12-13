"""Monday-RTH minimal strategy V3 -- descriptive trade-by-trade backtest.

Implements EXACTLY the frozen design in
`reports/MONDAY_RTH_STRATEGY_FROZEN_DESIGN_V3.md`. Single change from V1/V2:
the stop is now a FIXED point distance (2.0x the edge's own already-known
dev-block mean, 25.8171pt -> 51.6342pt), an account-risk convention, not a
market-structure/volatility one. Every other rule is identical to V1/V2.
"""
from __future__ import annotations

from datetime import date, time

import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.monday_rth_strategy_backtest import COST_TIERS_PT, PRIMARY_COST_TIER, POINT_VALUE_USD
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

RTH_START = time(9, 30)
RTH_END = time(16, 0)
FIXED_STOP_PTS = 2.0 * 25.8171  # 2x the edge's own already-published dev-block mean, not fit here


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation, 2025 holdout excluded)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    m = build_corrected_trading_date(minute)

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}
    print(f"Fixed stop distance: {FIXED_STOP_PTS:.4f} pts (2x the edge's own already-known dev-block mean)")

    trades = []
    for d, day_bars in sorted(rth_by_date.items()):
        if d.weekday() != 0 or len(day_bars) < 30:
            continue

        entry_price = day_bars["open"].iloc[0]
        entry_ts = day_bars.index[0]
        stop_level = entry_price - FIXED_STOP_PTS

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
                        "exit_price": exit_price, "stop_level": stop_level,
                        "gross_pts": gross_pts, "exit_reason": exit_reason})

    tr = pd.DataFrame(trades).sort_values("date").reset_index(drop=True)
    n = len(tr)
    print(f"\nTotal Monday trades: {n}")
    n_stop = (tr["exit_reason"] == "stop").sum()
    print(f"Exits via stop: {n_stop} ({100*n_stop/n:.1f}%)   Exits at RTH close: {n - n_stop}")

    for tier, cost_pt in COST_TIERS_PT.items():
        tr[f"net_pts_{tier}"] = tr["gross_pts"] - cost_pt
    net_col = f"net_pts_{PRIMARY_COST_TIER}"
    net = tr[net_col]
    wins = net > 0

    print("\n" + "=" * 78)
    print("SUMMARY STATISTICS (V3, fixed-point account-risk stop)")
    print("=" * 78)
    print(f"Win rate (net, {PRIMARY_COST_TIER} cost): {100*wins.mean():.1f}% ({wins.sum()}/{n})")
    print(f"Gross mean/median: {tr['gross_pts'].mean():+.2f} / {tr['gross_pts'].median():+.2f} pts")
    print(f"Net mean/median ({PRIMARY_COST_TIER}): {net.mean():+.2f} / {net.median():+.2f} pts")
    for tier, cost_pt in COST_TIERS_PT.items():
        col = f"net_pts_{tier}"
        print(f"  Net total ({tier}): {tr[col].sum():+.2f} pts (${tr[col].sum()*POINT_VALUE_USD:+,.2f}/contract)")

    equity = net.cumsum()
    drawdown = equity - equity.cummax()
    max_dd_pts = drawdown.min()
    max_dd_idx = drawdown.idxmin()
    print(f"\nMax drawdown: {max_dd_pts:.2f} pts (${max_dd_pts*POINT_VALUE_USD:,.2f}/contract), "
          f"trade #{max_dd_idx+1} ({tr['date'].iloc[max_dd_idx]})")

    is_loss = net <= 0
    streak, worst_streak, worst_streak_end = 0, 0, None
    for i, loss in enumerate(is_loss):
        if loss:
            streak += 1
            if streak > worst_streak:
                worst_streak, worst_streak_end = streak, tr["date"].iloc[i]
        else:
            streak = 0
    print(f"Worst losing streak: {worst_streak} (ending {worst_streak_end})")

    tr["year_month"] = pd.to_datetime(tr["date"]).dt.to_period("M")
    monthly = tr.groupby("year_month")[net_col].agg(["sum", "count"])
    n_months = len(monthly)
    pos_months = (monthly["sum"] > 0).sum()
    print(f"\nMonths: {n_months}, profitable: {pos_months} ({100*pos_months/n_months:.1f}%)")
    print(f"Worst month: {monthly['sum'].min():+.2f} ({monthly['sum'].idxmin()})   "
          f"Best month: {monthly['sum'].max():+.2f} ({monthly['sum'].idxmax()})")
    print(f"Monthly mean/median/std: {monthly['sum'].mean():+.2f} / {monthly['sum'].median():+.2f} / {monthly['sum'].std():.2f}")

    print("\n=== V1 / V2 / V3 comparison ===")
    print(f"{'':<28}{'V1 (2xATR full)':>18}{'V2 (2xATR RTH)':>18}{'V3 (fixed 51.6pt)':>20}")
    print(f"{'Stop hit rate':<28}{'1/254 (0.4%)':>18}{'1/254 (0.4%)':>18}{f'{n_stop}/{n} ({100*n_stop/n:.1f}%)':>20}")
    print(f"{'Net total (MEDIUM)':<28}{'+5793.79pt':>18}{'+5835.39pt':>18}{f'{tr[net_col].sum():+.2f}pt':>20}")
    print(f"{'Win rate':<28}{'60.2%':>18}{'60.2%':>18}{f'{100*wins.mean():.1f}%':>20}")
    print(f"{'Profitable months':<28}{'68.3%':>18}{'68.3%':>18}{f'{100*pos_months/n_months:.1f}%':>20}")
    print(f"{'Max drawdown':<28}{'-1067.96pt':>18}{'-1034.75pt':>18}{f'{max_dd_pts:.2f}pt':>20}")

    tr.to_csv("reports/monday_rth_strategy_v3_trade_log.csv", index=False)
    print("\nFull trade log written to reports/monday_rth_strategy_v3_trade_log.csv")


if __name__ == "__main__":
    main()
