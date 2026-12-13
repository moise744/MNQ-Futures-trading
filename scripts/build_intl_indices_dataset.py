"""Extracts clean daily Nikkei 225 (^N225) and DAX (^GDAXI) close-price CSVs
from raw Yahoo Finance chart-API JSON responses, for a new candidate:
cross-market overnight information spillover -- do Asian/European session
closes (which occur before the US cash open, and MNQ's own cash session)
predict MNQ's subsequent forward return?

Real academic grounding, genuinely searched (not folklore-only, unlike the
SMH lead-lag candidate): the "meteor shower vs. heat wave" literature on
volatility/return spillover across non-overlapping time-zone trading
sessions (Engle, Ito & Lin 1990 and the broader cross-market transmission
literature since), plus a directly on-topic recent paper (2025/2026,
"Turning cross index overnight returns into feasible forecasts of morning
gaps," ScienceDirect) that specifically examined DAX and Nikkei 225 as
overnight predictors -- found WEAK effects for both in that paper's own
summary (a useful prior-calibration signal, not assumed here, stated for
transparency). Named loser (0.6): US participants who trade the cash open
without incorporating information already revealed during the Asian/
European sessions that traded ahead of them.

Distinct from every other candidate this session: this is the first to use
genuinely independent, externally-observed FOREIGN EQUITY MARKET price
action (not MNQ's own overnight price action, which the already-closed
conditional-overnight-reversal candidate tested and disconfirmed) as the
leading signal.

Source: query1.finance.yahoo.com's public chart API, no authentication
required, same proven pipeline as VIX/SKEW/DXY/BTC/QQQE/SMH this session.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "intl_indices"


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
    # Nikkei 225 known 2020-2023 range: ~16,358 (2020 COVID low) to ~33,853 (2023 high).
    extract("n225_raw_2020_2023.json", "n225_daily_2020_2023.csv", "n225_close", (15000.0, 36000.0))
    # DAX known 2020-2023 range: ~8,255 (2020 COVID low) to ~16,794 (2023 high).
    extract("gdaxi_raw_2020_2023.json", "gdaxi_daily_2020_2023.csv", "gdaxi_close", (7500.0, 18000.0))


if __name__ == "__main__":
    main()
