"""Extracts a clean daily BTC-USD close-price CSV from the raw Yahoo Finance
chart-API JSON response (`data/btc_raw_2020_2023.json`), for the crypto-
equity overnight-spillover candidate -- disclosed as the weakest-evidenced
candidate tested this session (real BTC-Nasdaq co-movement research exists,
but no specific lead-lag academic paper was found backing a predictive
claim; tested anyway with that limitation stated up front, same as the
Treasury auction candidate's own disclosed weak link).

Source: query1.finance.yahoo.com's public chart API (BTC-USD), no
authentication required -- the same technique already validated this
session for VIX and SKEW. Hourly data is capped at the last 730 days by
this endpoint (checked directly, confirmed unusable for the 2020-2023
window) -- daily data has full history, so the test is necessarily at
DAILY resolution, a real, disclosed precision loss versus the original
"overnight-hours-only" mechanism idea (crypto reacting during MNQ's own
thinner-liquidity hours specifically) -- this daily-lag version tests a
coarser but still honest version: does BTC's return on day t predict MNQ's
return on day t+1.

**Verified against a known ground-truth boundary case before being
trusted**: BTC's widely-documented 2021 all-time high (intraday, ~$69,000
on 2021-11-10) -- checked as a soft/order-of-magnitude verification, not an
exact-match assert, since exact daily-close figures vary slightly by data
vendor.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "btc_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "btc_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).normalize(),
        "btc_close": closes,
    })
    df = df.dropna(subset=["btc_close"]).sort_values("date").reset_index(drop=True)

    # Boundary-case check (soft): BTC's documented 2021 ATH was ~$69,000 around 2021-11-10.
    nov_2021 = df[(df["date"] >= "2021-11-08") & (df["date"] <= "2021-11-12")]
    if len(nov_2021):
        peak = nov_2021["btc_close"].max()
        print(f"Boundary-case check: max BTC close 2021-11-08 to 2021-11-12 = ${peak:,.0f} "
              f"(documented ATH ~$69,000) -- "
              f"{'MATCH (order of magnitude)' if 60000 <= peak <= 75000 else 'MISMATCH, investigate before trusting'}")

    df.to_csv(OUT_PATH, index=False)
    print(f"\n{len(df)} daily BTC-USD observations written to {OUT_PATH}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")


if __name__ == "__main__":
    main()
