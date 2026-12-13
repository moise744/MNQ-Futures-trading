"""Extracts a clean daily VIX close-price CSV from the raw Yahoo Finance chart-API JSON
response (`data/vix/vix_raw_2020_2023.json`), for the new VIX-level regime-conditioning
candidate (mechanism: Giot 2005 and related literature -- high VIX levels tend to precede
above-average subsequent equity returns, low VIX levels tend to precede below-average
returns; a forced-selling-exhaustion/complacency-correction mechanism, distinct from the
already-tested and already-rejected VIX-futures-roll-yield candidate, which is about
harvesting the term-structure premium from being short VIX itself, not about using VIX
LEVEL as an external conditioning signal for MNQ's own returns).

Source: query1.finance.yahoo.com's public chart API (^VIX), no authentication required for
this basic historical-quote endpoint. Downloaded once (2026-08-06) via:
    curl -sSL "https://query1.finance.yahoo.com/v8/finance/chart/%5EVIX?period1=1577836800&period2=1704067200&interval=1d" \
      -A "Mozilla/5.0" -o data/vix/vix_raw_2020_2023.json

**Verified against a known ground-truth boundary case before being trusted** (this project's
standing "verify via boundary case" discipline): VIX's own well-documented, widely-reported
all-time closing high was 82.69 on 2020-03-16 (the COVID-crash peak) -- this file's own value
for that exact date matches exactly, confirmed before any further use.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "vix" / "vix_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "vix" / "vix_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "vix_close": closes,
    })
    df = df.dropna(subset=["vix_close"]).sort_values("date").reset_index(drop=True)

    # Boundary-case verification: 2020-03-16 VIX close must be 82.69 (COVID-crash all-time high).
    check_row = df[df["date"].dt.date.astype(str) == "2020-03-16"]
    assert len(check_row) == 1, "2020-03-16 row missing -- cannot verify data integrity"
    check_val = round(float(check_row["vix_close"].iloc[0]), 2)
    assert check_val == 82.69, f"Boundary-case check FAILED: expected 82.69, got {check_val}"
    print(f"Boundary-case check passed: VIX close on 2020-03-16 = {check_val} (matches documented all-time high)")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily VIX observations written to {OUT_PATH}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")


if __name__ == "__main__":
    main()
