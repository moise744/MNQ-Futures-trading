"""Download the M2 Money Stock (M2SL, seasonally adjusted, monthly) from
FRED's public, no-API-key CSV endpoint -- a genuinely new mechanism family
for the XAU/USD track: monetary-debasement/money-supply-growth, distinct
from every already-tested inflation-related predictor (breakeven inflation
expectations, H43/H46/H47, market-PRICED expectations; real yields, H6, an
opportunity-cost channel) -- M2 growth measures actual money creation
directly, the classic "gold as a hedge against currency debasement"
mechanism, never before tested on this track.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["M2SL"]


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for series in SERIES:
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
        print(f"Fetching {series} from {url} ...")
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        out_path = DATA_DIR / f"fred_{series.lower()}.csv"
        out_path.write_bytes(resp.content)
        print(f"  Saved {out_path} ({resp.text.count(chr(10)):,} lines)")

    # Boundary-case check: the well-documented 2020-2021 COVID-stimulus M2 surge (the largest
    # peacetime money-supply expansion on record) should show up as a dramatically elevated
    # year-over-year growth rate relative to the series' own typical historical pace.
    df = pd.read_csv(DATA_DIR / "fred_m2sl.csv")
    df.columns = ["date", "m2sl"]
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)
    df["yoy_growth"] = df["m2sl"].pct_change(12)
    typical_yoy = df[(df["date"] >= "2003-01-01") & (df["date"] < "2020-01-01")]["yoy_growth"].mean()
    covid_yoy = df[(df["date"] >= "2020-06-01") & (df["date"] <= "2021-06-01")]["yoy_growth"].max()
    assert covid_yoy > typical_yoy * 2, (
        f"Boundary-case check FAILED: 2020-2021 COVID-era peak YoY M2 growth ({covid_yoy:.3f}) "
        f"is not more than double the pre-2020 typical YoY growth ({typical_yoy:.3f})"
    )
    print(f"Boundary-case check passed: pre-2020 typical YoY M2 growth ({typical_yoy:.3f}) vs. "
          f"2020-2021 COVID-stimulus peak YoY growth ({covid_yoy:.3f}) -- the well-documented "
          f"surge is clearly present in the fetched series.")
    print("\nDone. Source: FRED (Federal Reserve Bank of St. Louis), public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
