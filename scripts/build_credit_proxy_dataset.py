"""Extracts clean daily HYG (iShares High Yield Corporate Bond ETF) and IEF
(iShares 7-10 Year Treasury Bond ETF) close-price CSVs from raw Yahoo
Finance chart-API JSON responses -- a free ETF-based PROXY for the credit
spread, resolving (not silently working around) the already-disclosed HY
credit spread data blocker (`ACCESSIBLE_TRADING_EDGE_RESEARCH_MAP.md` /
RESEARCH_RULES.md 0.18): FRED's own OAS series (BAMLH0A0HYM2) is paywalled beyond a
rolling 3-year window and the full commercial ICE series was confirmed
inaccessible. HYG/IEF relative performance is a standard, widely-used free
substitute for the same underlying "credit stress" concept -- when HYG
underperforms IEF, that's consistent with widening credit spreads (rising
credit risk premium), the same direction of information the blocked OAS
series would have given, via price action instead of a direct spread
computation. This is a disclosed substitution, not the original candidate
re-tested with the original data -- reported as such.

Mechanism (0.6): Gilchrist & Zakrajsek (2012, American Economic Review),
"Credit Spreads and Business Cycle Fluctuations" -- a genuine, highly-cited,
top-journal source -- finds credit spreads are a leading indicator of
economic activity and, by extension, equity market stress; credit market
participants (different investor base, senior claim in the capital
structure) are argued to price deteriorating conditions before equity
markets fully react. Named loser: equity participants who don't monitor
credit markets and are caught by a stress episode credit markets flagged
first.

Source: query1.finance.yahoo.com's public chart API, no authentication
required, same proven pipeline as VIX/SKEW/DXY/BTC/QQQE/SMH/N225/GDAXI this
session.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "credit_proxy"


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
    # HYG known 2020-2023 range (unadjusted close): ~$66 (2020 COVID low) to ~$88 (2020 pre-COVID high).
    extract("hyg_raw_2020_2023.json", "hyg_daily_2020_2023.csv", "hyg_close", (60.0, 95.0))
    # IEF known 2020-2023 range: ~$92 (2023 high-rate low) to ~$122 (2020 low-rate high).
    extract("ief_raw_2020_2023.json", "ief_daily_2020_2023.csv", "ief_close", (85.0, 130.0))


if __name__ == "__main__":
    main()
