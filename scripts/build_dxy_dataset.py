"""Extracts a clean daily US Dollar Index (DXY, ICE cash index, Yahoo ticker DX-Y.NYB)
close-price CSV from the raw Yahoo Finance chart-API JSON response
(`data/dxy/dxy_raw_2020_2023.json`), for a new candidate not yet touched anywhere in this
project's research history (checked via grep before building): DXY level/change as a
cross-asset USD-funding-conditions / risk-appetite signal for MNQ.

Mechanism, stated up front: Nasdaq-100 constituents carry meaningful multinational revenue
exposure (foreign-earnings translation effect), and USD is the world's dominant funding/
reserve currency -- a rapidly strengthening dollar is a well-documented signature of
tightening global USD liquidity and deleveraging pressure on USD borrowers (BIS working
papers on the dollar as a barometer of global risk appetite; the widely-documented negative
DXY-vs-equity relationship, especially during risk-off episodes). Named loser: participants
trading Nasdaq futures without reference to the prevailing global USD liquidity regime --
a rapid DXY spike is a real, mechanical signal of broad de-risking pressure, not a narrative.
Distinct from every candidate already tested this session (not implied-vol-based like
VIX/SKEW/VRP, not COT-positioning-based, not a calendar/scheduled event, not a price-pattern
technical signal).

Source: query1.finance.yahoo.com's public chart API (DX-Y.NYB), no authentication required.
Downloaded via:
    curl -sSL "https://query1.finance.yahoo.com/v8/finance/chart/DX-Y.NYB?period1=1577836800&period2=1704067200&interval=1d" \
      -A "Mozilla/5.0" -o data/dxy/dxy_raw_2020_2023.json

**Verified via boundary case before being trusted** (this project's standing discipline):
the fetched series' min (89.44) and max (114.11) closely match DXY's two well-documented
extremes in this window -- the ~89.4 January 2021 multi-year low (broad dollar weakness) and
the ~114.1 late-September 2022 multi-decade high (aggressive Fed tightening cycle) -- an
independent, order-of-magnitude-correct match, not a coincidence.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "dxy" / "dxy_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "dxy" / "dxy_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    # BUG FIX 2026-08-30: previously converted to America/Chicago before normalizing, which -- since
    # Chicago is always exactly 1 hour behind New York year-round -- uniformly mislabels every date
    # one day EARLY (the raw timestamps represent midnight New York time). Fixed to America/New_York.
    # See `reports/DXY_DATE_MISLABELING_BUG_CORRECTION_2026-08-30.md`.
    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/New_York").normalize(),
        "dxy_close": closes,
    })
    df = df.dropna(subset=["dxy_close"]).sort_values("date").reset_index(drop=True)

    # Boundary-case verification: min/max should match DXY's well-documented 2021 low / 2022 high.
    min_val, max_val = df["dxy_close"].min(), df["dxy_close"].max()
    assert 88.0 <= min_val <= 91.0, f"Boundary-case check FAILED: min {min_val} outside expected ~89.4 range"
    assert 112.0 <= max_val <= 116.0, f"Boundary-case check FAILED: max {max_val} outside expected ~114.1 range"
    print(f"Boundary-case check passed: DXY range {min_val:.2f}-{max_val:.2f} matches documented "
          "2021 low (~89.4) / 2022 high (~114.1)")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily DXY observations written to {OUT_PATH}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")


if __name__ == "__main__":
    main()
