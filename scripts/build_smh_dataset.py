"""Extracts a clean daily SMH (VanEck Semiconductor ETF) close-price CSV
from the raw Yahoo Finance chart-API JSON response, for a new candidate:
does semiconductor-sector performance lead the broader Nasdaq-100 (MNQ),
a widely-repeated PRACTITIONER claim ("semis lead the market") with no
academic paper found grounding it specifically (searched; confirmed no
peer-reviewed source, unlike every other candidate tested this session's
research passes) -- tested anyway per RESEARCH_RULES.md 0.15 (technical/practitioner
claims are neither auto-accepted nor auto-rejected), but with an explicitly
LOWERED prior stated up front per 0.7's staleness gate, given the total
absence of academic grounding and the sheer popularity of the claim among
retail commentary.

Mechanism (0.6, as usually stated): semiconductors are the most cyclical,
highest-beta, most forward-looking subsector of the Nasdaq-100 (capex/
inventory cycles lead broader tech earnings), so sector-specific moves
should show up in SMH before propagating to the cap-weighted index. Named
loser: participants trading the broad index without pricing in sector-level
information that's already visible in the more concentrated, faster-moving
semiconductor basket.

Source: query1.finance.yahoo.com's public chart API (SMH), no authentication
required, same proven pipeline as VIX/SKEW/DXY/BTC/QQQE this session.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "smh" / "smh_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "smh" / "smh_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "smh_close": closes,
    })
    df = df.dropna(subset=["smh_close"]).sort_values("date").reset_index(drop=True)

    min_val, max_val = df["smh_close"].min(), df["smh_close"].max()
    # SMH's known 2020-2023 range: ~$60 (2020 low) to ~$155 (2023 high), split-adjusted.
    assert 50.0 <= min_val <= 90.0, f"Boundary check FAILED: min {min_val} outside plausible SMH range"
    assert 120.0 <= max_val <= 180.0, f"Boundary check FAILED: max {max_val} outside plausible SMH range"
    print(f"Boundary-case plausibility check passed: SMH range {min_val:.2f}-{max_val:.2f}")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily SMH observations written to {OUT_PATH}")


if __name__ == "__main__":
    main()
