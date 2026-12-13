"""Discovery-phase (RESEARCH_RULES.md 0.15/0.20), budget-free evidence-gathering:
does Hypothesis TTTTTT's own already-validated daily-level insider-flow
"setup" (known STRICTLY before day t's own open, per its own frozen
construction) show a real, scalpable edge WITHIN day t itself -- i.e.,
can the multi-day mechanism be captured via a genuine 1-minute scalp
execution on the trigger day, with a small, research-derived stop, rather
than a multi-day hold?

DEV BLOCK ONLY (2020-2023) -- validation (2024) and the permanently-spent
2025 holdout are both deliberately untouched, matching this project's own
standing Discovery-phase discipline. Not a hypothesis test; no
variant-budget cost.
"""
from __future__ import annotations

import sys
from datetime import date

sys.path.insert(0, "..")
sys.path.insert(0, ".")

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_tttttt_ndx_insider_flow import load_insider_signal

DEV_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)


def build_qualifying_days(insider_signal: pd.Series) -> pd.DatetimeIndex:
    """Every day t where the insider-flow signal (known strictly before t)
    exceeds its own trailing 252-day causal median -- the exact frozen
    TTTTTT entry condition, WITHOUT the artificial 10-day non-overlap
    gating (which only exists to avoid overlapping multi-day POSITIONS --
    irrelevant if trades are same-day-only)."""
    trailing_median = insider_signal.rolling(252, min_periods=30).median()
    qualifying = insider_signal.index[(insider_signal > trailing_median) & trailing_median.notna()]
    # The signal used for day t is the reading dated t-1 (or earlier); the actual TRADING day is the
    # next available trading day after the signal date -- but since MNQ's own daily-close series (not
    # this signal series) defines the true trading calendar, this mapping is done downstream once we
    # have MNQ's own actual RTH trading dates.
    return qualifying


def main():
    print("Loading insider-flow signal ...")
    insider_signal = load_insider_signal()
    qualifying_signal_dates = build_qualifying_days(insider_signal)
    print(f"Signal dates where condition holds (unfiltered): {len(qualifying_signal_dates)}")

    print("\nLoading MNQ 1-minute RTH bars for the dev block (2020-2023) ...")
    rth = build_rth_bars(DEV_START, DEV_END)
    rth["trading_date"] = pd.to_datetime(rth["trading_date"])
    trading_dates = sorted(rth["trading_date"].unique())
    print(f"Total MNQ trading days in dev block: {len(trading_dates)}")

    # Map each qualifying SIGNAL date to the actual next MNQ trading day strictly after it (the day
    # the "go" decision is known before, matching TTTTTT's own frozen convention exactly).
    trading_dates_arr = np.array(trading_dates)
    rows = []
    for sig_date in qualifying_signal_dates:
        sig_ts = pd.Timestamp(sig_date)
        after = trading_dates_arr[trading_dates_arr > sig_ts]
        if len(after) == 0:
            continue
        trade_day = after[0]
        rows.append(trade_day)
    trade_days = sorted(set(rows))
    print(f"Distinct MNQ trading days qualifying as a 'go' day (dev block): {len(trade_days)} "
          f"of {len(trading_dates)} total ({len(trade_days)/len(trading_dates):.1%})")

    # For each qualifying trade day, compute the day's own open, close, and intraday MAE/MFE from a
    # long entered at the RTH open.
    day_stats = []
    for d in trade_days:
        day_bars = rth[rth["trading_date"] == d].sort_values("ny_time") if "ny_time" in rth.columns else rth[rth["trading_date"] == d]
        if len(day_bars) < 30:
            continue
        open_price = day_bars["open"].iloc[0]
        close_price = day_bars["close"].iloc[-1]
        low_price = day_bars["low"].min()
        high_price = day_bars["high"].max()
        mae = low_price - open_price   # most negative excursion from the open (long position)
        mfe = high_price - open_price
        same_day_ret = close_price - open_price
        day_stats.append({"date": d, "open": open_price, "close": close_price,
                           "mae": mae, "mfe": mfe, "same_day_ret": same_day_ret})

    df = pd.DataFrame(day_stats)
    print(f"\nQualifying days with usable intraday data: {len(df)}")

    print("\n--- Same-day (open-to-close) return on 'go' days ---")
    result = block_bootstrap_mean(df["same_day_ret"].tolist(), block_size=5)
    print(f"  mean={result.point_estimate:+.2f}pt  p={result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.2f},{result.ci_high:+.2f}]  win_rate={(df['same_day_ret']>0).mean():.3f}")

    print("\n--- MAE (Maximum Adverse Excursion) from the open, on 'go' days -- informs a small, "
          "research-derived stop distance ---")
    print(df["mae"].describe(percentiles=[0.1, 0.25, 0.5, 0.75, 0.9]))

    print("\n--- MFE (Maximum Favorable Excursion) from the open, on 'go' days ---")
    print(df["mfe"].describe(percentiles=[0.1, 0.25, 0.5, 0.75, 0.9]))

    return df


if __name__ == "__main__":
    main()
