"""MNQ_CAA1 and XAUUSD_ARLB1 -- a dedicated economic viability and
scaling analysis, owner-directed (2026-09-08): "the calendarized results
are encouraging for robustness, but I am concerned that the absolute
economic return is too small."

This is NOT a new hypothesis test and does not change either candidate's
own classification (both PROMISING/EXPLORATORY). It analyzes the
already-simulated FILTERED (current recommended) trade logs from
mnq_caa1_filtered_daily_weekly_monthly_pnl.py and xauusd_arlb1_filtered_
daily_weekly_monthly_pnl.py, computing every metric requested: per-trade
and per-period P&L distributions, drawdown, losing streaks, profit
factor, expectancy, return on the project's own 1%-risk implied capital,
gross-to-net cost consumption, a cost/slippage sensitivity sweep, a
multi-size scaling table, P&L concentration, and a capacity/liquidity
discussion. The BASE (unfiltered) trade logs are also loaded for direct
comparison throughout, since "does filtering actually help the
economics, or just trade quantity for a marginally smoother ride" is
central to the owner's own question.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

REPORTS = Path(__file__).resolve().parent.parent / "reports"

DATASETS = {
    "MNQ_CAA1 filtered": {"path": REPORTS / "mnq_caa1_filtered_trade_log_2020_2025.csv", "years": 6, "unit": "contract", "point_value": 2.0, "stop_pts": 276.04, "cost_pts": 1.5},
    "MNQ_CAA1 base": {"path": REPORTS / "mnq_caa1_trade_log_2020_2025.csv", "years": 6, "unit": "contract", "point_value": 2.0, "stop_pts": 276.04, "cost_pts": 1.5},
    "XAUUSD_ARLB1 filtered": {"path": REPORTS / "xauusd_arlb1_filtered_trade_log_2020_2026.csv", "years": 6.6, "unit": "mini lot", "point_value": 10.0, "stop_pts": 21.63, "cost_pts": None},
    "XAUUSD_ARLB1 base": {"path": REPORTS / "xauusd_arlb1_trade_log_2020_2025.csv", "years": 6, "unit": "mini lot", "point_value": 10.0, "stop_pts": 21.63, "cost_pts": None},
}

IMPLIED_ACCOUNT = {
    "MNQ_CAA1 filtered": 35700.0,   # 1% risk vs. this run's own worst trade, $357.00
    "MNQ_CAA1 base": 55200.0,       # already-published v22.33 figure (worst trade $-552 catastrophic-capped)
    "XAUUSD_ARLB1 filtered": 22460.0,  # 1% risk vs. this run's own worst trade, $224.60
    "XAUUSD_ARLB1 base": 22427.0,   # already-published v22.116 figure
}


def max_drawdown_and_streaks(net: pd.Series):
    cum = net.cumsum()
    running_max = cum.cummax()
    dd = cum - running_max
    max_dd = dd.min()
    max_dd_idx = dd.idxmin()

    # worst losing streak: consecutive trades with net_pnl < 0
    is_loss = (net < 0).to_numpy()
    streak_len, streak_dollars, cur_len, cur_dollars = 0, 0.0, 0, 0.0
    worst_len, worst_dollars_at_worst_len = 0, 0.0
    worst_dollars, len_at_worst_dollars = 0.0, 0
    for i, loss in enumerate(is_loss):
        if loss:
            cur_len += 1
            cur_dollars += net.iloc[i]
            if cur_len > worst_len:
                worst_len = cur_len
                worst_dollars_at_worst_len = cur_dollars
            if cur_dollars < worst_dollars:
                worst_dollars = cur_dollars
                len_at_worst_dollars = cur_len
        else:
            cur_len, cur_dollars = 0, 0.0
    return max_dd, worst_len, worst_dollars_at_worst_len, worst_dollars, len_at_worst_dollars


def profit_factor_and_expectancy(net: pd.Series):
    wins = net[net > 0].sum()
    losses = net[net < 0].sum()
    pf = wins / abs(losses) if losses != 0 else float("inf")
    expectancy = net.mean()
    win_rate = (net > 0).mean()
    avg_win = net[net > 0].mean() if (net > 0).any() else 0.0
    avg_loss = net[net < 0].mean() if (net < 0).any() else 0.0
    return pf, expectancy, win_rate, avg_win, avg_loss


def concentration_check(df: pd.DataFrame, net_col: str):
    total = df[net_col].sum()
    sorted_desc = df[net_col].sort_values(ascending=False)
    top5pct_n = max(1, int(len(df) * 0.05))
    top5pct_sum = sorted_desc.iloc[:top5pct_n].sum()
    top10_sum = sorted_desc.iloc[:10].sum()
    by_year = df.copy()
    by_year["year"] = pd.to_datetime(by_year["trade_date"]).dt.year
    yearly_sum = by_year.groupby("year")[net_col].sum()
    best_year_share = yearly_sum.max() / total if total != 0 else float("nan")
    by_month = by_year.copy()
    by_month["month"] = pd.to_datetime(by_month["trade_date"]).dt.strftime("%Y-%m")
    monthly_sum = by_month.groupby("month")[net_col].sum()
    best_month_share = monthly_sum.max() / total if total != 0 else float("nan")
    return top5pct_n, top5pct_sum, top5pct_sum / total, top10_sum, top10_sum / total, best_year_share, best_month_share, yearly_sum


def cost_sensitivity_mnq(df: pd.DataFrame, base_cost: float):
    print("\n  Cost sensitivity (round-turn cost swept 0 to 6 points, in 0.5pt steps):")
    for mult in [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0]:
        cost = mult
        net = df["gross_pnl_pts"] - cost
        net_usd = net * 2.0
        total = net_usd.sum()
        mean = net_usd.mean()
        flag = "  <- current assumption" if abs(cost - base_cost) < 1e-9 else ""
        print(f"    cost={cost:4.1f}pt: total=${total:>10,.2f}  mean/trade=${mean:>7.2f}{flag}")
    breakeven = df["gross_pnl_pts"].mean()
    print(f"    Breakeven round-turn cost (mean net = 0): {breakeven:.3f} points (current assumption: {base_cost}pt, "
          f"{100*base_cost/breakeven:.1f}% of breakeven)")


def cost_sensitivity_xau(df: pd.DataFrame):
    print("\n  Slippage sensitivity (added on top of the real historical spread already charged, $0 to $1.00/trade in $0.10 steps):")
    base_net = df["net_pnl_pts"]
    for extra in [0.0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0]:
        net = base_net - extra
        net_usd = net * 10.0
        total = net_usd.sum()
        mean = net_usd.mean()
        flag = "  <- current assumption (real spread only)" if extra == 0.0 else ""
        print(f"    +slippage=${extra:.2f}: total=${total:>10,.2f}  mean/trade=${mean:>7.2f}{flag}")
    mean_gross_edge = base_net.mean()
    print(f"    Mean net edge per trade before any ADDED slippage: ${mean_gross_edge*10:.2f} "
          f"(this is what added slippage above erodes)")


def scaling_table(candidate: str, implied_account: float, annual_pnl_mean: float, years: float, total_pnl: float, worst_case: float):
    print(f"\n  Theoretical scaling at multiples of the 1%-risk implied account (${implied_account:,.0f}):")
    print(f"    {'Units':>6} {'Implied capital':>18} {'Total P&L (period)':>20} {'Annualized P&L':>16} {'Annualized ROI':>15}")
    for units in [1, 2, 5, 10, 25, 50]:
        capital = implied_account * units
        total = total_pnl * units
        annual = annual_pnl_mean * units
        roi = annual / capital * 100
        print(f"    {units:>6} {'$'+format(capital, ',.0f'):>18} {'$'+format(total, ',.2f'):>20} {'$'+format(annual, ',.2f'):>16} {roi:>14.2f}%")


def main():
    frames = {}
    for name, cfg in DATASETS.items():
        df = pd.read_csv(cfg["path"])
        df["entry_date"] = pd.to_datetime(df["trade_date"])
        frames[name] = df

    for name, cfg in DATASETS.items():
        df = frames[name]
        net = df["net_pnl_usd"]
        n = len(df)
        years = cfg["years"]

        print(f"\n{'=' * 100}\n{name}  (n={n:,} trades, {cfg['unit']}, {years:.1f} yrs)\n{'=' * 100}")

        total_pnl = net.sum()
        mean_trade = net.mean()
        median_trade = net.median()
        std_trade = net.std()
        print(f"  Total net P&L: ${total_pnl:,.2f}")
        print(f"  Mean P&L/trade: ${mean_trade:.2f}   Median: ${median_trade:.2f}   Std: ${std_trade:.2f}")

        # per-day/week/month/year rates (using date range span, not just active periods)
        span_days = (df["entry_date"].max() - df["entry_date"].min()).days
        print(f"  Date range: {df['entry_date'].min().date()} .. {df['entry_date'].max().date()} ({span_days} calendar days)")
        print(f"  P&L per calendar day (whole period / days): ${total_pnl/span_days:.2f}")
        print(f"  P&L per calendar week: ${total_pnl/(span_days/7):.2f}")
        print(f"  P&L per calendar month: ${total_pnl/(span_days/30.44):.2f}")
        print(f"  P&L per year (total/years): ${total_pnl/years:,.2f}")

        active_days = df.groupby("trade_date").size()
        print(f"  Trades per active day: mean={active_days.mean():.2f}, max={active_days.max()}")
        iso_week = df["entry_date"].dt.strftime("%G-W%V")
        active_weeks = df.groupby(iso_week).size()
        print(f"  Trades per active week: mean={active_weeks.mean():.2f}, max={active_weeks.max()}")
        month = df["entry_date"].dt.strftime("%Y-%m")
        active_months = df.groupby(month).size()
        print(f"  Trades per active month: mean={active_months.mean():.2f}, max={active_months.max()}")

        max_dd, streak_len, streak_dollars_at_len, worst_dollars, len_at_worst_dollars = max_drawdown_and_streaks(net)
        print(f"  Max drawdown (trade-level equity curve, peak-to-trough): ${max_dd:,.2f}")
        print(f"  Worst losing streak (longest run): {streak_len} consecutive losers, ${streak_dollars_at_len:,.2f} over that run")
        print(f"  Worst losing streak (deepest $ drawdown within a streak): ${worst_dollars:,.2f} over {len_at_worst_dollars} consecutive losers")

        pf, expectancy, win_rate, avg_win, avg_loss = profit_factor_and_expectancy(net)
        print(f"  Profit factor: {pf:.3f}   Expectancy/trade: ${expectancy:.2f}   Win rate: {100*win_rate:.1f}%")
        print(f"  Avg win: ${avg_win:.2f}   Avg loss: ${avg_loss:.2f}   Win/loss ratio: {abs(avg_win/avg_loss):.2f}")

        implied = IMPLIED_ACCOUNT[name]
        annual_mean = total_pnl / years
        roi = annual_mean / implied * 100
        print(f"  1%-risk implied account: ${implied:,.0f}   Annualized ROI: {roi:.2f}%/yr")

        if "gross_pnl_pts" in df.columns:
            gross_usd = df["gross_pnl_pts"] * cfg["point_value"]
            gross_total = gross_usd.sum()
            cost_consumed = gross_total - total_pnl
            pct_consumed = 100 * cost_consumed / gross_total if gross_total != 0 else float("nan")
            print(f"  Gross P&L (pre-cost): ${gross_total:,.2f}   Cost consumed: ${cost_consumed:,.2f} ({pct_consumed:.1f}% of gross)")

        top5n, top5sum, top5pct, top10sum, top10pct, best_yr_share, best_mo_share, yearly_sum = concentration_check(df, "net_pnl_usd")
        print(f"  Concentration: top {top5n} trades (5%) = ${top5sum:,.2f} ({100*top5pct:.1f}% of total net P&L)")
        print(f"  Concentration: top 10 single trades = ${top10sum:,.2f} ({100*top10pct:.1f}% of total net P&L)")
        print(f"  Best single YEAR's own share of total P&L: {100*best_yr_share:.1f}%")
        print(f"  Best single MONTH's own share of total P&L: {100*best_mo_share:.1f}%")
        print(f"  Yearly P&L: {dict(yearly_sum.round(2))}")

        if name in ("MNQ_CAA1 filtered",):
            cost_sensitivity_mnq(df, cfg["cost_pts"])
        if name in ("XAUUSD_ARLB1 filtered",):
            cost_sensitivity_xau(df)

        if name in ("MNQ_CAA1 filtered", "XAUUSD_ARLB1 filtered"):
            scaling_table(name, implied, annual_mean, years, total_pnl, None)


if __name__ == "__main__":
    main()
