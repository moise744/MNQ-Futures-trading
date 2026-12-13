"""Extracts a clean daily CBOE SKEW close-price CSV from the raw Yahoo Finance
chart-API JSON response (`data/skew/skew_raw_2020_2025.json`), for the new
SKEW-based tail-risk-hedging-demand candidate (`GENUINELY_NEW_MECHANISM_
FAMILIES_2026-08-07.md` Candidate 2) -- distinct from the already-tested and
already-falsified VIX-level regime candidate: SKEW measures the relative
price of far out-of-the-money puts vs. calls (tail-hedging demand), not the
overall level of expected volatility.

Source: query1.finance.yahoo.com's public chart API (^SKEW), no
authentication required -- the same technique already validated this
session for VIX data. Downloaded via:
    curl -sSL "https://query1.finance.yahoo.com/v8/finance/chart/%5ESKEW?period1=1577836800&period2=1767225600&interval=1d" \
      -A "Mozilla/5.0" -o data/skew/skew_raw_2020_2025.json

**Verified against a known ground-truth boundary case before being trusted**
(this project's standing "verify via boundary case" discipline): SKEW's
documented all-time closing high was reported at 161.86 on 2025-12-15. This
is checked as a SOFT verification (printed, not a hard `assert`) since the
web-search source for this specific figure was less unanimous/precise than
VIX's well-established 82.69 COVID-crash figure -- if it doesn't match
closely, that is investigated explicitly, not silently trusted either way.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "skew" / "skew_raw_2020_2025.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "skew" / "skew_daily_2020_2025.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "skew_close": closes,
    })
    df = df.dropna(subset=["skew_close"]).sort_values("date").reset_index(drop=True)

    # Boundary-case verification (soft): reported all-time high 161.86 on 2025-12-15.
    check_row = df[df["date"].dt.date.astype(str) == "2025-12-15"]
    if len(check_row) == 1:
        check_val = round(float(check_row["skew_close"].iloc[0]), 2)
        print(f"Boundary-case check: SKEW close on 2025-12-15 = {check_val} "
              f"(web-reported all-time high: 161.86) -- "
              f"{'MATCH' if abs(check_val - 161.86) < 0.5 else 'MISMATCH, investigate before trusting this data'}")
    else:
        print("Boundary-case check: 2025-12-15 row not found in this data pull -- skipping soft check")

    max_row = df.loc[df["skew_close"].idxmax()]
    print(f"Data's own max: {max_row['skew_close']:.2f} on {max_row['date'].date()}")
    print(f"Data's own min: {df['skew_close'].min():.2f} on {df.loc[df['skew_close'].idxmin(), 'date'].date()}")

    df.to_csv(OUT_PATH, index=False)
    print(f"\n{len(df)} daily SKEW observations written to {OUT_PATH}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")


if __name__ == "__main__":
    main()
