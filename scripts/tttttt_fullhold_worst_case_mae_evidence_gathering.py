"""Discovery-phase (RESEARCH_RULES.md 0.15/0.20), budget-free evidence-gathering.

Four independent translation attempts have now shown that any stop tight
enough to plausibly matter destroys TTTTTT's own edge (v17.423, v17.424,
v17.428, v17.429). This checks the natural remaining question directly,
rather than assuming an answer: what does the actual, full-10-day-hold
worst-case Maximum Adverse Excursion look like across the whole "go"
population -- i.e., what is the research-derived answer to "how wide
would a stop have to be to function purely as a tail-risk backstop
(never binding on any legitimate trade, only protecting against a
genuinely unprecedented move)"? RESEARCH_RULES.md 0.1's own principle ("the
market determines the stop, never the reverse") applies here too: if the
data itself says the correct stop distance is very wide, that is the
honest research answer, not a failure to find a "real" stop.

Reuses TTTTTT's own exact frozen go-day/sequential-trade construction
(RESEARCH_RULES.md 0.11). DEV BLOCK ONLY (2020-2023). Not a hypothesis test; no
variant-budget cost.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, ".")

import numpy as np
import pandas as pd

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import load_insider_signal, build_daily_close

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)
ENTRY_MEDIAN_WINDOW = 252
HOLD_DAYS = 10


def build_sequential_trades_with_mae(daily_low: pd.Series, daily_close: pd.Series,
                                      insider_signal: pd.Series, trailing_median: pd.Series) -> pd.DataFrame:
    """Genuinely sequential (non-overlapping) trades, exactly matching the
    already-established TTTTTT convention -- entry at day t's open (proxied
    here by day t-1's close, since MNQ trades near-continuously and this
    project's own already-published trade series treats close-to-close as
    the tradable unit), tracking the FULL 10-trading-day-hold MAE against
    the daily LOW series (a conservative, worst-case adverse-excursion
    proxy -- the true intrabar MAE could only be more extreme, never less,
    so this is a lower bound on how tight a truly safe stop could be)."""
    dates = daily_close.index.sort_values()
    rows = []
    i = 0
    while i < len(dates) - HOLD_DAYS:
        t = dates[i]
        before = insider_signal.index[insider_signal.index < t]
        if len(before) == 0 or t not in trailing_median.index or pd.isna(trailing_median.loc[before[-1]] if before[-1] in trailing_median.index else np.nan):
            i += 1
            continue
        signal_date = before[-1]
        if signal_date not in trailing_median.index:
            i += 1
            continue
        sig_val = insider_signal.loc[signal_date]
        med_val = trailing_median.loc[signal_date]
        if pd.isna(med_val) or sig_val <= med_val:
            i += 1
            continue

        entry_price = daily_close.iloc[i]
        hold_window = daily_low.iloc[i + 1: i + 1 + HOLD_DAYS]
        exit_price = daily_close.iloc[i + HOLD_DAYS]
        mae = float(hold_window.min() - entry_price) if len(hold_window) > 0 else 0.0
        trade_return = exit_price - entry_price
        rows.append({"date": t, "mae": mae, "trade_return": trade_return})
        i += HOLD_DAYS  # advance past the full hold -- genuinely non-overlapping
    return pd.DataFrame(rows)


def main():
    print("Loading insider-flow signal and MNQ daily OHLC (dev block) ...")
    insider_signal = load_insider_signal()
    trailing_median = insider_signal.rolling(ENTRY_MEDIAN_WINDOW, min_periods=30).median()

    rth = build_rth_bars(DEV_START, DEV_END)
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    daily_low = rth.groupby("trading_date")["low"].min().sort_index()
    daily_low.index = pd.to_datetime(daily_low.index)
    daily_close = build_daily_close(DEV_START, DEV_END)

    df = build_sequential_trades_with_mae(daily_low, daily_close, insider_signal, trailing_median)
    print(f"n sequential trades: {len(df)}")
    print(f"\nFull 10-day-hold MAE distribution (points, negative=adverse, LOW-based lower bound):")
    for q in [0.0, 0.01, 0.05, 0.10, 0.25, 0.50]:
        print(f"  {int(q*100)}th percentile: {df['mae'].quantile(q):+.2f}")
    worst = df["mae"].min()
    print(f"\nWorst observed (0th percentile / true min): {worst:+.2f}pt")
    print(f"A catastrophic-backstop stop at 2x the worst observed: {2*worst:+.2f}pt")
    print(f"A catastrophic-backstop stop at 1.5x the worst observed: {1.5*worst:+.2f}pt")

    # Does a stop at 1.5x/2x the worst-observed level EVER bind, by construction? (rhetorical check --
    # by definition it cannot bind on any trade already in this dev-block sample, since it is wider than
    # every trade's own MAE.)
    n_would_bind_15x = (df["mae"] <= 1.5 * worst).sum()
    n_would_bind_2x = (df["mae"] <= 2.0 * worst).sum()
    print(f"\nTrades that would have hit a 1.5x-worst-observed stop: {n_would_bind_15x} of {len(df)}")
    print(f"Trades that would have hit a 2x-worst-observed stop: {n_would_bind_2x} of {len(df)}")
    print(f"\nUnstopped mean trade return: {df['trade_return'].mean():+.2f}pt, win rate {(df['trade_return']>0).mean():.1%}")


if __name__ == "__main__":
    main()
