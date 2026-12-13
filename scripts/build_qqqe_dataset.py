"""Extracts a clean daily QQQE (Direxion Nasdaq-100 Equal Weighted Index
Shares) close-price CSV from the raw Yahoo Finance chart-API JSON
response, for a genuinely new candidate: cap-weighted vs. equal-weight
Nasdaq-100 divergence (a market-breadth/concentration signal) --
confirmed via grep to be untested anywhere in this project's history.

Mechanism: MNQ tracks the CAP-weighted Nasdaq-100, heavily concentrated in
a handful of mega-cap names. QQQE tracks the SAME underlying universe but
EQUAL-weighted. Days/periods where the cap-weighted index outperforms the
equal-weight version by an unusual margin reflect a narrow, mega-cap-
concentrated move rather than broad-based participation -- a real, widely
-documented market-breadth concept (narrow rallies are considered less
durable/more fragile than broad ones). Named loser: participants who chase
a cap-weighted index move without checking whether it is broad-based or
concentrated in a few dominant names.

Source: query1.finance.yahoo.com's public chart API (QQQE), no
authentication required, same proven pipeline as VIX/SKEW/DXY/BTC this
session.

Verified via boundary/plausibility check: price range ($41-$90) is a
reasonable, non-outlier range for this ETF; a closer verification (same-
day correlation with MNQ's own returns, expected strongly positive since
both track Nasdaq-100-adjacent baskets) is performed directly in the
evidence-gathering script's own Check 1, functioning as a data-integrity
check and the actual research premise simultaneously.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "qqqe" / "qqqe_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "qqqe" / "qqqe_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "qqqe_close": closes,
    })
    df = df.dropna(subset=["qqqe_close"]).sort_values("date").reset_index(drop=True)

    min_val, max_val = df["qqqe_close"].min(), df["qqqe_close"].max()
    assert 30.0 <= min_val <= 55.0, f"Boundary check FAILED: min {min_val} outside plausible QQQE range"
    assert 75.0 <= max_val <= 110.0, f"Boundary check FAILED: max {max_val} outside plausible QQQE range"
    print(f"Boundary-case plausibility check passed: QQQE range {min_val:.2f}-{max_val:.2f}")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily QQQE observations written to {OUT_PATH}")


if __name__ == "__main__":
    main()
