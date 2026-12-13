"""Discovery-phase (RESEARCH_RULES.md 0.20), budget-free data characterization:
what actually distinguishes 2022 from 2020/2021/2023 on MNQ's own
1-minute data, beyond the realized-volatility level already tested and
falsified as a generalizing regime filter (Hypothesis AAAA)? No
profitability claim -- pure descriptive characterization to inform
whether a genuinely new, well-motivated hypothesis is worth the MNQ
track's last remaining variant-budget trial.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)


def main():
    print("Loading RTH-only 1-minute bars, full dev block...")
    rth = build_rth_bars(DEV_START, DEV_END)
    daily_close = rth.groupby("trading_date")["close"].last().sort_index()
    daily_open = rth.groupby("trading_date")["open"].first().sort_index()
    daily_high = rth.groupby("trading_date")["high"].max().sort_index()
    daily_low = rth.groupby("trading_date")["low"].min().sort_index()
    daily_range = daily_high - daily_low
    daily_change = daily_close.diff()
    daily_return_pct = daily_close.pct_change()

    years = pd.Series(daily_close.index).apply(lambda d: d.year)
    years.index = daily_close.index

    print(f"\n{'Year':<6}{'NetDrift(pt)':>14}{'MeanDailyChg':>14}{'MeanRange':>12}{'RealizedVol':>13}"
          f"{'Lag1AutoCorr':>14}{'%UpDays':>10}")
    for yr in sorted(years.unique()):
        mask = years == yr
        yr_close = daily_close[mask]
        yr_change = daily_change[mask].dropna()
        yr_range = daily_range[mask]
        net_drift = yr_close.iloc[-1] - yr_close.iloc[0]
        mean_chg = yr_change.mean()
        mean_range = yr_range.mean()
        realized_vol = yr_change.std()
        # lag-1 autocorrelation of daily point changes (trending vs mean-reverting signature)
        if len(yr_change) > 2:
            autocorr = yr_change.autocorr(lag=1)
        else:
            autocorr = float("nan")
        pct_up = (yr_change > 0).mean() * 100
        print(f"{yr:<6}{net_drift:>14,.1f}{mean_chg:>14.2f}{mean_range:>12.1f}{realized_vol:>13.2f}"
              f"{autocorr:>14.3f}{pct_up:>10.1f}")

    print("\nNote: 'NetDrift' = full-year close-to-close point change (trend/directionality).")
    print("'RealizedVol' = std dev of daily point changes (the variable already tested via AAAA).")
    print("'Lag1AutoCorr' = autocorrelation of consecutive daily point changes (trending>0, mean-reverting<0).")


if __name__ == "__main__":
    main()
