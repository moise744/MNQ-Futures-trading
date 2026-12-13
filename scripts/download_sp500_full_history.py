"""XAU/USD Phase 5 -- Hypothesis H62: download the S&P 500 (^GSPC) daily
close full history from Yahoo Finance's public, no-auth chart API --
reusing the exact download METHOD already established and verified this
session for BTC-USD and, in the MNQ track's own prior work, for DXY
(RESEARCH_RULES.md 0.11) -- a genuinely new instrument for this track: an equity-
index RETURN, distinct from H16's own VIX-based (options-implied
volatility) safe-haven co-movement test.
"""
from __future__ import annotations

import json
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "sp500_raw_full_history.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "sp500_daily_full_history.csv"


def main():
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC"
    params = {"period1": 0, "period2": int(time.time()), "interval": "1d"}
    print(f"Fetching S&P 500 (^GSPC) full history from {url} ...")
    resp = requests.get(url, params=params, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    RAW_PATH.write_text(json.dumps(data))
    print(f"  Saved raw JSON to {RAW_PATH}")

    result = data["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]
    df = pd.DataFrame({
        "date": [datetime.fromtimestamp(t, tz=timezone.utc).date() for t in timestamps],
        "close": closes,
    }).dropna().reset_index(drop=True)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)

    # Boundary-case check: the S&P 500's own well-documented 2008 financial-crisis trough (~666 on
    # 2009-03-06, checked WITHIN a window around that date, not the series' own global minimum, since
    # the full history extends back to 1970 when the index traded far lower) and its own subsequent
    # multi-year bull-market highs (well above 4000 by 2022) should both be present in the fetched series.
    trough_window = df[(df["date"] >= "2009-01-01") & (df["date"] <= "2009-06-30")]
    trough_min = trough_window["close"].min()
    max_val = df["close"].max()
    assert 600.0 <= trough_min <= 800.0, f"Boundary-case check FAILED: 2009-H1 trough {trough_min} outside expected range"
    assert max_val >= 4000.0, f"Boundary-case check FAILED: max close {max_val} below expected post-2022 high"
    print(f"Boundary-case check passed: 2009-H1 crisis-trough-consistent low ({trough_min:.2f}) and a "
          f"post-2022-bull-market-consistent high ({max_val:.2f}) both present in the fetched series.")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily S&P 500 observations written to {OUT_PATH}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")


if __name__ == "__main__":
    main()
