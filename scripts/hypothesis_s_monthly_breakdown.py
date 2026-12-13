"""Monthly performance breakdown for Hypothesis S, both stop designs
(naive structural, ATR 2.0x14d), computed from the actual 2020-2023
development-block effective bets already validated in Phase 5-10. Feeds
the full-detail strategy reference document requested by the owner --
not a new hypothesis test, purely a descriptive summarization of results
already established.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.market_profile_value_area_evidence_gathering import compute_value_area, BUCKET_SIZE, VALUE_AREA_PCT

MIN_GAP = 5
POINT_VALUE_USD = 2.0
STOP_BUFFER_POINTS = 5.0
ATR_LEN = 14
ATR_MULT = 2.0


def wilder_atr(high, low, close, period):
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
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < 30:
            continue
        poc, vah, val = compute_value_area(g["close"].to_numpy(), g["volume"].to_numpy(), BUCKET_SIZE, VALUE_AREA_PCT)
        if poc is None:
            continue
        records.append({"date_only": day, "val": val, "close": g["close"].iloc[-1],
                         "low": g["low"].min(), "high": g["high"].max()})
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]

    highs = profile["high"].to_numpy()
    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()
    atr = wilder_atr(highs, lows, closes, ATR_LEN)
    profile["atr"] = np.r_[np.nan, atr[:-1]]

    fwd_min_low = np.full(len(profile), np.nan)
    fwd_exit_close = np.full(len(profile), np.nan)
    for i in range(len(profile) - 5):
        fwd_min_low[i] = lows[i + 1:i + 6].min()
        fwd_exit_close[i] = closes[i + 5]
    profile["fwd_min_low_5d"] = fwd_min_low
    profile["fwd_ret_5d"] = fwd_exit_close - closes
    profile["exit_date_row"] = np.r_[np.arange(5, len(profile)), [np.nan] * 5]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    profile_idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(profile_idx_by_date)

    selected_rows = []
    last_taken_idx = -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last_taken_idx >= MIN_GAP:
            selected_rows.append(row)
            last_taken_idx = row["row_idx"]
    eff = pd.DataFrame(selected_rows).reset_index(drop=True).dropna(
        subset=["fwd_ret_5d", "fwd_min_low_5d", "atr", "exit_date_row"])
    eff["exit_date_row"] = eff["exit_date_row"].astype(int)
    eff["exit_date"] = eff["exit_date_row"].apply(lambda i: profile["date_only"].iloc[i])

    eff["stop_naive"] = eff["low"] - STOP_BUFFER_POINTS
    eff["stop_atr"] = eff["close"] - ATR_MULT * eff["atr"]

    for label, stop_col, pnl_col in [("naive", "stop_naive", "pnl_naive"), ("atr", "stop_atr", "pnl_atr")]:
        stop_level = eff[stop_col].to_numpy()
        stop_dist = eff["close"].to_numpy() - stop_level
        would_stop = eff["fwd_min_low_5d"].to_numpy() <= stop_level
        eff[pnl_col] = np.where(would_stop, -stop_dist, eff["fwd_ret_5d"])
        eff[f"stopped_{label}"] = would_stop

    eff["entry_month"] = pd.to_datetime(eff["date_only"]).dt.to_period("M")

    print(f"Total effective bets: {len(eff)}\n")
    print(f"Date range: {eff['date_only'].min()} to {eff['date_only'].max()}")
    n_months = (pd.to_datetime(eff['date_only'].max()) - pd.to_datetime(eff['date_only'].min())).days / 30.44
    print(f"Approx span: {n_months:.1f} months -> {len(eff)/n_months:.2f} bets/month average\n")

    for label, pnl_col in [("NAIVE STOP", "pnl_naive"), ("ATR STOP", "pnl_atr")]:
        print(f"=== {label}: monthly P&L (points and USD, MNQ=$2/point) ===")
        monthly = eff.groupby("entry_month")[pnl_col].agg(["sum", "count", "mean"])
        monthly["sum_usd"] = monthly["sum"] * POINT_VALUE_USD
        print(monthly.round(2).to_string())
        print()
        print(f"Months with data: {len(monthly)}")
        print(f"Profitable months: {(monthly['sum'] > 0).sum()} ({(monthly['sum']>0).mean():.1%})")
        print(f"Losing months: {(monthly['sum'] < 0).sum()} ({(monthly['sum']<0).mean():.1%})")
        print(f"Best month: {monthly['sum'].idxmax()} = {monthly['sum'].max():+.2f} pts "
              f"(${monthly['sum'].max()*POINT_VALUE_USD:+.2f})")
        print(f"Worst month: {monthly['sum'].idxmin()} = {monthly['sum'].min():+.2f} pts "
              f"(${monthly['sum'].min()*POINT_VALUE_USD:+.2f})")
        print(f"Average bets/month: {monthly['count'].mean():.2f}")
        print(f"Max consecutive losing months: ", end="")
        signs = (monthly["sum"] < 0).astype(int).tolist()
        max_run, cur_run = 0, 0
        for s in signs:
            cur_run = cur_run + 1 if s else 0
            max_run = max(max_run, cur_run)
        print(max_run)
        print()


if __name__ == "__main__":
    main()
