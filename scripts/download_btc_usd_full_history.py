"""XAU/USD track, Phase 5 (Hypothesis H58) -- full-history BTC-USD daily
dataset via Yahoo Finance's public chart API, the same no-auth source and
method already established and verified elsewhere in this project's own
history (`scripts/build_dxy_dataset_full_history.py`, for DXY).

Verified via boundary case before being trusted (this project's standing
discipline): Bitcoin's own well-documented historical extremes are a low
around $150-200 shortly after its 2014-2015 Yahoo-tracked launch, and an
all-time high exceeding $60,000 by November 2021 (well-documented,
comfortably conservative given materially higher prices since).
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import requests

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "btc_usd_raw_full_history.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "btc_usd_daily_full_history.csv"


def main():
    url = "https://query1.finance.yahoo.com/v8/finance/chart/BTC-USD"
    print(f"Fetching BTC-USD full history from {url} ...")
    resp = requests.get(url, params={"period1": 0, "period2": 2000000000, "interval": "1d"},
                        headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    resp.raise_for_status()
    RAW_PATH.write_bytes(resp.content)
    print(f"  Saved raw JSON to {RAW_PATH}")

    raw = resp.json()
    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_localize(None).normalize(),
        "btc_close": closes,
    })
    df = df.dropna(subset=["btc_close"]).sort_values("date").reset_index(drop=True)
    df = df.drop_duplicates(subset=["date"], keep="last")

    min_val, max_val = df["btc_close"].min(), df["btc_close"].max()
    assert 100.0 <= min_val <= 300.0, f"Boundary-case check FAILED: min {min_val} outside expected ~150-200 range"
    assert max_val >= 60000.0, f"Boundary-case check FAILED: max {max_val} below the documented Nov-2021 ATH (~$69k)"
    print(f"Boundary-case check passed: BTC-USD range ${min_val:.2f}-${max_val:,.2f} matches documented "
          "2014-15 lows (~$150-200) / at-least-Nov-2021-ATH (~$69k) territory")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily BTC-USD observations written to {OUT_PATH}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")


if __name__ == "__main__":
    main()
