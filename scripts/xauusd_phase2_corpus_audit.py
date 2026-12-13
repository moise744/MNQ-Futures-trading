"""XAU/USD Phase 2 -- corpus audit (RESEARCH_RULES.md 0.8, §4 Phase 2).

Runs data-grounded checks the Phase 2 split-design decision should be based
on, rather than asserting regime boundaries from general knowledge alone:
  1. Bar-timestamp convention spot-check (bar-open, 60s grid).
  2. Weekend vs. intraday gap classification.
  3. Flat-bar (volume==0) percentage per year.
  4. Spread sanity (min/max/mean/median, negative-spread count).
  5. Annual return & annualized realized volatility, to describe the
     regime landscape empirically for the split-design report.

Read-only. No hypothesis tested, no strategy backtested (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.xauusd_corpus import load_all, resample

pd.set_option("display.width", 140)


def main():
    print("Loading full XAU/USD corpus...")
    df = load_all()
    print(f"Loaded {len(df):,} rows, {df['timestamp'].min()} -> {df['timestamp'].max()}\n")

    # --- 1. Bar-timestamp convention spot-check ---
    print("=" * 70)
    print("1. BAR-TIMESTAMP CONVENTION SPOT-CHECK")
    print("=" * 70)
    seconds = df["timestamp"].dt.second
    print(f"  All timestamps at :00 seconds (bar-boundary aligned): {(seconds == 0).all()}")
    sample = df.iloc[100:105][["timestamp", "open", "close"]]
    print(f"  Sample consecutive bars:\n{sample.to_string(index=False)}")

    # --- 2. Gap classification ---
    print("\n" + "=" * 70)
    print("2. GAP CLASSIFICATION (weekend vs. intraday)")
    print("=" * 70)
    ts = df["timestamp"]
    diffs = ts.diff().dt.total_seconds()
    gap_mask = diffs > 60
    weekday_before_gap = ts.shift(1)[gap_mask].dt.dayofweek  # 4 = Friday
    is_weekend_gap = weekday_before_gap.isin([4, 5, 6])  # gap starts Fri/Sat/Sun -> plausibly the weekly close
    n_gaps = int(gap_mask.sum())
    n_weekend = int(is_weekend_gap.sum())
    n_intraday = n_gaps - n_weekend
    print(f"  Total gaps (>60s between consecutive bars): {n_gaps:,}")
    print(f"  Classified as weekly-close-window gaps: {n_weekend:,}")
    print(f"  Classified as intraday gaps: {n_intraday:,}")

    gap_starts = ts.shift(1)[gap_mask]
    gap_ends = ts[gap_mask]
    gap_minutes = diffs[gap_mask] / 60
    gap_df = pd.DataFrame({"gap_start": gap_starts.values, "gap_end": gap_ends.values, "minutes": gap_minutes.values})
    intraday_gaps = gap_df[~is_weekend_gap.values].sort_values("minutes", ascending=False)
    print(f"\n  Top 10 largest INTRADAY gaps (weekday-internal, not weekly close):")
    print(intraday_gaps.head(10).to_string(index=False))

    # --- 3. Flat-bar % per year ---
    print("\n" + "=" * 70)
    print("3. FLAT-BAR (volume==0) PERCENTAGE PER YEAR")
    print("=" * 70)
    df["year"] = df["timestamp"].dt.year
    flat_by_year = df.groupby("year")["volume"].apply(lambda s: (s == 0).mean() * 100)
    print(flat_by_year.round(2).to_string())

    # --- 4. Spread sanity ---
    print("\n" + "=" * 70)
    print("4. SPREAD SANITY")
    print("=" * 70)
    spread = df["spread"]
    print(f"  min={spread.min():.4f}  max={spread.max():.4f}  mean={spread.mean():.4f}  median={spread.median():.4f}")
    n_negative = int((spread < 0).sum())
    print(f"  Negative spreads (bad-quote flag): {n_negative:,} ({n_negative/len(df)*100:.4f}%)")
    n_zero = int((spread == 0).sum())
    print(f"  Zero spreads: {n_zero:,} ({n_zero/len(df)*100:.4f}%)")

    # --- 5. Annual return & realized vol, for regime description ---
    print("\n" + "=" * 70)
    print("5. ANNUAL RETURN & ANNUALIZED REALIZED VOLATILITY (regime landscape)")
    print("=" * 70)
    daily = resample(df, "1D")
    daily["date"] = daily["timestamp"].dt.date
    daily["year"] = daily["timestamp"].dt.year
    daily["logret"] = np.log(daily["close"] / daily["close"].shift(1))
    yearly = daily.groupby("year").agg(
        start_price=("close", "first"),
        end_price=("close", "last"),
        ann_vol=("logret", lambda x: x.std() * np.sqrt(252)),
    )
    yearly["return_pct"] = (yearly["end_price"] / yearly["start_price"] - 1) * 100
    print(yearly[["start_price", "end_price", "return_pct", "ann_vol"]].round(3).to_string())

    print("\nDone.")


if __name__ == "__main__":
    main()
