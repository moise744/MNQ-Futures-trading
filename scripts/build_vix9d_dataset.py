"""Extracts a clean daily VIX9D (CBOE 9-day implied volatility index) close-price
CSV from the raw Yahoo Finance chart-API JSON response, for a genuinely new
candidate: VIX term-structure SLOPE (VIX9D vs VIX, near-term minus
medium-term implied vol) -- confirmed via grep to be untested anywhere in
this project's history, distinct from the already-tested VIX LEVEL
candidate and the already-excluded VIX-futures-roll-yield candidate.

Mechanism: VIX9D > VIX (a "backwardated" near curve, near-term fear
elevated relative to medium-term) is a specific, different informational
state than the LEVEL of either index alone -- it signals acute,
near-dated stress (e.g., in the days just before/during a known shock),
distinct from a generally elevated volatility regime. Named loser:
participants who react only to VIX's own level and miss the specific
near-vs-medium-term inversion signal.

Source: query1.finance.yahoo.com's public chart API (^VIX9D), no
authentication required, same proven pipeline as VIX/SKEW/DXY this
session.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "vix9d" / "vix9d_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "vix9d" / "vix9d_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "vix9d_close": closes,
    })
    df = df.dropna(subset=["vix9d_close"]).sort_values("date").reset_index(drop=True)

    min_val, max_val = df["vix9d_close"].min(), df["vix9d_close"].max()
    # Boundary check: VIX9D should peak HIGHER than VIX's own 82.69 COVID-crash close, since near-term
    # implied vol typically spikes hardest in acute stress -- a real, independently-verifiable property.
    assert max_val > 82.69, f"Boundary-case check FAILED: VIX9D max {max_val} should exceed VIX's own 82.69 peak"
    print(f"Boundary-case check passed: VIX9D range {min_val:.2f}-{max_val:.2f}, peaks above VIX's own "
          "82.69 COVID-crash high, consistent with near-term vol spiking hardest in acute stress")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily VIX9D observations written to {OUT_PATH}")


if __name__ == "__main__":
    main()
