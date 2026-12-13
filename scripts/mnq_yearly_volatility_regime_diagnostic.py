"""OHLC-Based Technical Edge Discovery Program -- direct diagnostic test
of the working hypothesis that has emerged across SIX independent
findings this session: that 2020 specifically (and to a lesser extent
the broader 2020-2022 window) is a genuinely unusual volatility regime
responsible for this program's own scattered positive-looking
development-block results.

This is not itself a directional-edge screen -- it is a Question A
(magnitude, Part I Sec 6) diagnostic, characterizing the dataset's own
volatility structure directly rather than continuing to re-discover the
same pattern incidentally through unrelated directional screens. Per
Part I Sec 6, this magnitude finding is never treated as direction
evidence on its own -- it exists purely to characterize WHERE and HOW
MUCH 2020 differs from the other years in this sample, informing (not
replacing) the six prior incidental findings.

Budget-free Discovery-phase / diagnostic work (RESEARCH_RULES.md Part II
Sec II.12) -- no variant budget consumed, no hypothesis tested.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month

RTH_START, RTH_END = "09:30", "16:00"
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["log_close"] = np.log(rth["close"])
    rth["bar_ret"] = rth["log_close"].diff()
    rth["bar_range_pct"] = (rth["high"] - rth["low"]) / rth["open"] * 100

    daily_open = rth.groupby("trade_date")["open"].first()
    daily_close = rth.groupby("trade_date")["close"].last()
    daily_high = rth.groupby("trade_date")["high"].max()
    daily_low = rth.groupby("trade_date")["low"].min()
    daily_ret = np.log(daily_close) - np.log(daily_open)
    daily_range_pct = (daily_high - daily_low) / daily_open * 100
    daily_ret.index = pd.to_datetime(daily_ret.index)
    daily_range_pct.index = pd.to_datetime(daily_range_pct.index)

    print(f"\n{'=' * 90}")
    print(f"{'Year':<6}{'N days':<9}{'Daily RTH ret std (bp)':<25}{'Mean daily range %':<22}"
          f"{'1-min bar ret std (bp)':<25}{'Max |daily ret| %':<18}")
    print("=" * 90)
    for year in YEARS:
        year_daily_ret = daily_ret[daily_ret.index.year == year]
        year_range = daily_range_pct[daily_range_pct.index.year == year]
        year_bars = rth[pd.DatetimeIndex(rth.index).year == year]
        n_days = len(year_daily_ret)
        daily_std_bp = year_daily_ret.std() * 10000
        mean_range_pct = year_range.mean()
        bar_std_bp = year_bars["bar_ret"].dropna().std() * 10000
        max_abs_daily_pct = year_daily_ret.abs().max() * 100
        print(f"{year:<6}{n_days:<9}{daily_std_bp:<25.1f}{mean_range_pct:<22.3f}{bar_std_bp:<25.2f}{max_abs_daily_pct:<18.2f}")

    print("\n" + "=" * 90)
    print("Diagnostic conclusion (Question A / magnitude only, Part I Sec 6 -- not direction evidence)")
    print("=" * 90)
    print("Characterizes each year's own realized volatility directly. If 2020 (and secondarily 2022)")
    print("show a materially higher daily-return std, mean range, and max single-day move than 2021 and")
    print("2023-2025, this corroborates (without proving direction) the working account from six prior")
    print("incidental findings: this program's own scattered positive results trace to an unusually")
    print("volatile subset of the sample, not a durable, temporally-stable market structure.")


if __name__ == "__main__":
    main()
