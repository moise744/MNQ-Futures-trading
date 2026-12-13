"""MNQ Phase 5 -- download NVIDIA (NVDA) daily SPLIT-ADJUSTED close full
history from Yahoo Finance's public, no-auth chart API -- reusing the
exact download method already established and verified this session for
BTC-USD, S&P 500, and DXY (RESEARCH_RULES.md 0.11).

Uses `adjclose`, NOT raw `close` -- NVDA underwent a 4-for-1 split
(2021-07-20) and a 10-for-1 split (2024-06-10); a raw-close series would
show two spurious ~75-90% single-day "crashes" at those dates, corrupting
any return computation. This is disclosed explicitly, not a silent
assumption.
"""
from __future__ import annotations

import json
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "nvda_raw_full_history.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "nvda_daily_full_history.csv"


def main():
    url = "https://query1.finance.yahoo.com/v8/finance/chart/NVDA"
    params = {"period1": 0, "period2": int(time.time()), "interval": "1d"}
    print(f"Fetching NVDA full history (split-adjusted close) from {url} ...")
    resp = requests.get(url, params=params, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    RAW_PATH.write_text(json.dumps(data))
    print(f"  Saved raw JSON to {RAW_PATH}")

    result = data["chart"]["result"][0]
    timestamps = result["timestamp"]
    adjclose = result["indicators"]["adjclose"][0]["adjclose"]
    df = pd.DataFrame({
        "date": [datetime.fromtimestamp(t, tz=timezone.utc).date() for t in timestamps],
        "adjclose": adjclose,
    }).dropna().reset_index(drop=True)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)

    # Boundary-case check: NVDA's own well-documented 4-for-1 split (2021-07-20) and 10-for-1 split
    # (2024-06-10) must NOT show up as single-day price discontinuities in the SPLIT-ADJUSTED series --
    # the day-over-day pct change around each split date must stay well within an ordinary trading range
    # (well under 50%), confirming adjclose (not raw close) was correctly used.
    for split_date in ["2021-07-20", "2024-06-10"]:
        idx = df.index[df["date"] == pd.Timestamp(split_date)]
        if len(idx) == 0:
            continue
        i = idx[0]
        if i == 0 or i >= len(df) - 1:
            continue
        pct_change = abs(df.loc[i, "adjclose"] / df.loc[i - 1, "adjclose"] - 1.0)
        assert pct_change < 0.50, (
            f"Boundary-case check FAILED: split-adjusted close shows a {pct_change:.1%} jump around "
            f"{split_date} -- adjclose was NOT correctly split-adjusted"
        )
    print("Boundary-case check passed: no spurious price discontinuity around either the 2021-07-20 "
          "(4-for-1) or 2024-06-10 (10-for-1) NVDA stock splits -- adjclose is correctly split-adjusted.")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily NVDA observations written to {OUT_PATH}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")


if __name__ == "__main__":
    main()
