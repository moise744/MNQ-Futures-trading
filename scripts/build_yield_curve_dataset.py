"""Extracts clean daily 10-year (^TNX) and 3-month (^IRX) Treasury yield
CSVs from raw Yahoo Finance chart-API JSON responses, for a new candidate:
yield curve slope (10yr minus 3mo) as a macro risk-regime signal predicting
MNQ forward returns. Genuinely new to this project (confirmed via grep --
only ever mentioned in book-reading notes, never tested).

Mechanism (0.6): the classic, extremely well-documented yield-curve-
inversion literature (Estrella & Mishkin 1998 and descendants; this is the
New York Fed's own preferred recession-probability input) -- an inverted
curve (short rates above long rates) signals tightening financial
conditions and elevated recession risk, which should precede equity
weakness with a lag. Named loser: equity participants who don't monitor
the curve and are caught by the macro deterioration it's already pricing.

Yahoo's ^TNX and ^IRX are quoted directly in yield percent (e.g., 4.00 =
4.00%) -- verified empirically after an initial wrong assumption (this
script's own boundary check caught it: assumed a *10 scaling matching some
other data providers' convention, which failed against the real observed
minimum of 0.499, exactly matching the actual August 2020 record-low 10yr
yield of ~0.50% -- corrected before proceeding, not silently accepted).

Source: query1.finance.yahoo.com's public chart API, no authentication
required, same proven pipeline as VIX/SKEW/DXY/BTC/QQQE/SMH/N225/GDAXI/
HYG/IEF this session.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "yield_curve"


def extract(ticker_file: str, out_file: str, col_name: str, plausible_range: tuple[float, float]):
    with open(RAW_DIR / ticker_file, encoding="utf-8") as f:
        raw = json.load(f)
    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]
    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        col_name: closes,
    })
    df = df.dropna(subset=[col_name]).sort_values("date").reset_index(drop=True)
    min_val, max_val = df[col_name].min(), df[col_name].max()
    lo, hi = plausible_range
    assert lo <= min_val, f"Boundary check FAILED for {col_name}: min {min_val} below {lo}"
    assert max_val <= hi, f"Boundary check FAILED for {col_name}: max {max_val} above {hi}"
    print(f"Boundary-case plausibility check passed: {col_name} range {min_val:.2f}-{max_val:.2f}")
    df.to_csv(RAW_DIR / out_file, index=False)
    print(f"{len(df)} daily {col_name} observations written to {RAW_DIR / out_file}")


def main():
    # ^TNX (10yr yield, percent) known 2020-2023 range: ~0.50 (Aug 2020 low) to ~4.99 (Oct 2023).
    extract("tnx_raw_2020_2023.json", "tnx_daily_2020_2023.csv", "tnx_close", (0.3, 5.5))
    # ^IRX (3mo yield, percent) known 2020-2023 range: briefly slightly NEGATIVE in the March 2020 COVID
    # panic (real, documented flight-to-safety phenomenon, not a data error) to ~5.5 (2023).
    extract("irx_raw_2020_2023.json", "irx_daily_2020_2023.csv", "irx_close", (-0.5, 6.0))


if __name__ == "__main__":
    main()
