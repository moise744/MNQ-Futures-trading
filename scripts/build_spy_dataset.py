"""Extracts a clean daily SPY (S&P 500 ETF) close-price CSV from the raw
Yahoo Finance chart-API JSON response, for a new candidate: Nasdaq-100 vs.
S&P 500 relative strength ("tech leadership" rotation) predicting MNQ
forward returns. Genuinely new to this project (confirmed via grep) --
distinct from the already-tested QQQE (internal cap-vs-equal-weight
comparison within the Nasdaq-100 itself) and SMH (single-sector
leadership) candidates: this compares MNQ's own broader growth/tech
universe against the broad market.

Mechanism (0.6): a widely-discussed practitioner/institutional concept --
periods of strong tech/growth outperformance vs. the broad market
("leadership") are commonly framed as either self-reinforcing (momentum,
capital rotating further into outperformers) or as a stretched condition
due for mean-reversion (rotation back to laggards). Tested honestly for
both directions. Named loser: participants trading the rotation
mechanically in either direction without evidence for which one actually
holds.

Source: query1.finance.yahoo.com's public chart API (SPY), no
authentication required, same proven pipeline as every other Template A
candidate this session.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "spy" / "spy_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "spy" / "spy_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "spy_close": closes,
    })
    df = df.dropna(subset=["spy_close"]).sort_values("date").reset_index(drop=True)

    min_val, max_val = df["spy_close"].min(), df["spy_close"].max()
    # SPY known 2020-2023 range: ~$218 (2020 COVID low) to ~$476 (2023 high).
    assert 190.0 <= min_val <= 250.0, f"Boundary check FAILED: min {min_val} outside plausible SPY range"
    assert 420.0 <= max_val <= 500.0, f"Boundary check FAILED: max {max_val} outside plausible SPY range"
    print(f"Boundary-case plausibility check passed: SPY range {min_val:.2f}-{max_val:.2f}")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily SPY observations written to {OUT_PATH}")


if __name__ == "__main__":
    main()
