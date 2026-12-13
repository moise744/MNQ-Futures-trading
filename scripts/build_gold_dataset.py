"""Extracts a clean daily gold futures (GC=F, COMEX continuous) close-price
CSV from the raw Yahoo Finance chart-API JSON response, for a new
candidate: gold as a safe-haven/flight-to-quality signal predicting MNQ
forward returns. Genuinely untested this project (confirmed via grep).

Mechanism (0.6): gold's use as a store of value/flight-to-quality asset
means rising gold prices during genuine risk-off episodes should reflect
elevated fear/uncertainty about broader risk assets -- a DISTINCT
mechanism from the already-closed "Dr. Copper" candidate (industrial-
growth demand, not fear). Gold strength should therefore NEGATIVELY
predict equity forward returns (rising gold = rising fear = equity
weakness ahead). Named loser: equity participants not monitoring the
safe-haven bid building in gold before it's reflected in equity prices.

Source: query1.finance.yahoo.com's public chart API (GC=F), no
authentication required, same proven pipeline as VIX/SKEW/DXY/BTC/QQQE/
SMH/N225/GDAXI/HYG/IEF/TNX/IRX/copper this session.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "gold" / "gold_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "gold" / "gold_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "gold_close": closes,
    })
    df = df.dropna(subset=["gold_close"]).sort_values("date").reset_index(drop=True)

    min_val, max_val = df["gold_close"].min(), df["gold_close"].max()
    # Gold futures known 2020-2023 range: ~$1,450 (early 2020 low) to ~$2,140 (Dec 2023 high).
    assert 1300.0 <= min_val <= 1700.0, f"Boundary check FAILED: min {min_val} outside plausible gold range"
    assert 1900.0 <= max_val <= 2300.0, f"Boundary check FAILED: max {max_val} outside plausible gold range"
    print(f"Boundary-case plausibility check passed: gold range {min_val:.2f}-{max_val:.2f}")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily gold observations written to {OUT_PATH}")


if __name__ == "__main__":
    main()
