"""CRITICAL METHODOLOGY CHECK -- Hypothesis JJJ sequential (single-position)
backtest, vs. the original pooled (parallel/overlapping-position) figure
used throughout this candidate's own research and Pine Script. The pooled
computation sums trade_return[i] independently for EVERY qualifying day,
which implicitly assumes overlapping 1-day positions are possible -- not
achievable by a real single-position futures account. This script
simulates a genuine single-position sequential strategy (matching exactly
what the Pine Script actually implements): a new entry is only taken once
the prior position has fully closed. NOT logged against the variant
budget -- a correctness check on an already-tested candidate's own
reported figures, not a new hypothesis.
"""
from __future__ import annotations

from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import sharpe_ratio

FULL_START = date(2020, 1, 1)
FULL_END = date(2025, 12, 31)
DOLLAR_PATH = Path(__file__).resolve().parent / ".." / "data" / "external_macro" / "fred_dtwexbgs.csv"


def load_dollar() -> pd.Series:
    d = pd.read_csv(DOLLAR_PATH, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")["DTWEXBGS"], errors="coerce").dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading MNQ {FULL_START} -> {FULL_END}...")
    minute = load_continuous_front_month(start=FULL_START, end=FULL_END, roll_adjust=True)
    daily = minute.resample("1D").agg({"close": "last"}).dropna().reset_index()
    daily.columns = ["date", "close"]
    if daily["date"].dt.tz is None:
        daily["date"] = daily["date"].dt.tz_localize("UTC")
    daily["date"] = daily["date"].dt.normalize()

    dollar = load_dollar()
    d_df = dollar.to_frame(name="dollar")
    d_df["date"] = d_df.index.normalize()

    merged = pd.merge(daily, d_df[["date", "dollar"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["dollar_change"] = merged["dollar"].diff()
    merged["direction"] = -np.sign(merged["dollar_change"])
    valid = merged.dropna(subset=["dollar_change"]).reset_index(drop=True)

    # ---- ORIGINAL (pooled/parallel) computation, exactly as used throughout JJJ's own research ----
    valid["prior_close"] = valid["close"].shift(1)
    valid["pooled_trade_return"] = valid["direction"] * (valid["close"] - valid["prior_close"])
    pooled_valid = valid.dropna(subset=["pooled_trade_return"])
    pooled_total = pooled_valid["pooled_trade_return"].sum()
    pooled_n = len(pooled_valid)
    pooled_sharpe = sharpe_ratio(pooled_valid["pooled_trade_return"].tolist())
    pooled_winrate = (pooled_valid["pooled_trade_return"] > 0).mean()

    # ---- SEQUENTIAL (single-position, matching the Pine Script EXACTLY): a new entry is only
    #      taken once the prior position has fully closed (enter bar i close, exit bar i+1 close,
    #      next entry evaluated starting bar i+2) ----
    seq_trades = []
    i = 0
    n = len(valid)
    while i < n - 1:
        row = valid.iloc[i]
        if pd.isna(row["dollar_change"]) or row["direction"] == 0:
            i += 1
            continue
        entry_close = row["close"]
        exit_close = valid.iloc[i + 1]["close"]
        trade_return = row["direction"] * (exit_close - entry_close)
        seq_trades.append({"entry_date": row["date"], "exit_date": valid.iloc[i + 1]["date"],
                            "direction": row["direction"], "trade_return": trade_return})
        i += 2  # next entry only evaluated AFTER this position has closed -- matches the Pine Script exactly

    seq_df = pd.DataFrame(seq_trades)
    seq_total = seq_df["trade_return"].sum()
    seq_n = len(seq_df)
    seq_sharpe = sharpe_ratio(seq_df["trade_return"].tolist())
    seq_winrate = (seq_df["trade_return"] > 0).mean()

    print("\n" + "=" * 78)
    print("ORIGINAL POOLED (PARALLEL/OVERLAPPING-POSITION) FIGURE -- used throughout JJJ's own research")
    print("=" * 78)
    print(f"  n trades: {pooled_n}")
    print(f"  Total return: {pooled_total:+.2f} pts")
    print(f"  Win rate: {pooled_winrate*100:.1f}%")
    print(f"  Sharpe: {pooled_sharpe:+.4f}")

    print("\n" + "=" * 78)
    print("CORRECTED SEQUENTIAL (SINGLE-POSITION) FIGURE -- matches the Pine Script's actual behavior")
    print("=" * 78)
    print(f"  n trades: {seq_n}")
    print(f"  Total return: {seq_total:+.2f} pts")
    print(f"  Win rate: {seq_winrate*100:.1f}%")
    print(f"  Sharpe: {seq_sharpe:+.4f}")

    print("\n" + "=" * 78)
    print("COMPARISON")
    print("=" * 78)
    print(f"  Trade count ratio (sequential/pooled): {seq_n/pooled_n:.3f}")
    print(f"  Total return ratio (sequential/pooled): {seq_total/pooled_total:.3f}")
    print(f"  Sharpe ratio (sequential/pooled): {seq_sharpe/pooled_sharpe:.3f}")


if __name__ == "__main__":
    main()
