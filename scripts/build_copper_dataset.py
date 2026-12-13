"""Extracts a clean daily copper futures (HG=F, COMEX continuous) close-
price CSV from the raw Yahoo Finance chart-API JSON response, for a new
candidate: "Dr. Copper" -- copper price as a leading indicator of
industrial/economic activity, a real, well-known macro heuristic (copper's
broad use across construction, manufacturing, and electronics makes its
price a widely-cited barometer of global industrial demand, cited by
economists and Fed officials alike) -- genuinely untested this project
(confirmed via grep).

Mechanism (0.6): copper demand is a leading indicator of industrial/
economic activity (construction starts, manufacturing PMI, EV/electronics
buildout all consume copper ahead of when that activity shows up in
broader economic data or equity prices); a rising/falling copper price
should therefore lead broader risk-asset sentiment, including equity index
forward returns. Named loser: equity participants not monitoring
industrial-commodity demand signals that price in economic conditions
before equity markets fully reflect them.

Source: query1.finance.yahoo.com's public chart API (HG=F), no
authentication required, same proven pipeline as VIX/SKEW/DXY/BTC/QQQE/
SMH/N225/GDAXI/HYG/IEF/TNX/IRX this session.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "copper" / "copper_raw_2020_2023.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "copper" / "copper_daily_2020_2023.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/Chicago").normalize(),
        "copper_close": closes,
    })
    df = df.dropna(subset=["copper_close"]).sort_values("date").reset_index(drop=True)

    min_val, max_val = df["copper_close"].min(), df["copper_close"].max()
    # Copper futures known 2020-2023 range: ~$2.00/lb (2020 COVID low) to ~$4.90/lb (2022 high).
    assert 1.5 <= min_val <= 3.0, f"Boundary check FAILED: min {min_val} outside plausible copper range"
    assert 3.5 <= max_val <= 6.0, f"Boundary check FAILED: max {max_val} outside plausible copper range"
    print(f"Boundary-case plausibility check passed: copper range {min_val:.2f}-{max_val:.2f}")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily copper observations written to {OUT_PATH}")


if __name__ == "__main__":
    main()
