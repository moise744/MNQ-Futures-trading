"""Extracts a clean daily NDX (Nasdaq-100 CASH/spot index) close-price CSV
from the raw Yahoo Finance chart-API JSON response, for a genuinely new
candidate: futures-cash basis mean reversion -- a real, well-documented
academic finding (e.g. the mean-reversion-in-stock-index-futures
literature) distinct from the already-tested calendar spread (a spread
BETWEEN two futures contract months, not a basis between the futures
price and the underlying CASH index).

Source: query1.finance.yahoo.com's public chart API (^NDX), no
authentication required, same proven pipeline as VIX/SKEW/DXY/BTC/QQQE
this session.

Verified via boundary/plausibility check: range (6,994-16,907) matches
Nasdaq-100's well-documented 2020-2023 history (COVID-crash low near
7,000, late-2021 peak near 16,800-16,900).
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "ndx_spot" / "ndx_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "ndx_spot" / "ndx_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "ndx_close": closes,
    })
    df = df.dropna(subset=["ndx_close"]).sort_values("date").reset_index(drop=True)

    min_val, max_val = df["ndx_close"].min(), df["ndx_close"].max()
    assert 6000 <= min_val <= 8000, f"Boundary check FAILED: min {min_val} outside plausible NDX 2020 range"
    assert 15000 <= max_val <= 18000, f"Boundary check FAILED: max {max_val} outside plausible NDX 2021 peak range"
    print(f"Boundary-case plausibility check passed: NDX range {min_val:.2f}-{max_val:.2f}")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily NDX observations written to {OUT_PATH}")


if __name__ == "__main__":
    main()
