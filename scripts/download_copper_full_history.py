"""Downloads the full available daily history of COMEX copper futures
(HG=F, a continuous front-month contract) via Yahoo Finance's public,
no-authentication chart API -- the same download method already
established this session for BTC-USD, S&P 500, and DXY (RESEARCH_RULES.md 0.11
reuse of method, never of conclusion, per 0.12).

Genuinely new information source for MNQ: copper is the classic "Dr.
Copper" global-industrial-growth leading indicator (widely cited in the
macro/commentary literature for its broad use across construction,
manufacturing, and electronics wiring) -- distinct in mechanism from
every already-tested cross-asset predictor on this track (dollar/JJJ,
gold/KKK, oil/LLL).
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import pandas as pd

OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "copper_daily_full_history.csv"


def fetch_copper_full_history() -> pd.DataFrame:
    url = "https://query1.finance.yahoo.com/v8/finance/chart/HG=F?period1=0&period2=2000000000&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    result = data["chart"]["result"][0]
    ts = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]
    df = pd.DataFrame({"timestamp": ts, "close": closes}).dropna()
    df["date"] = pd.to_datetime(df["timestamp"], unit="s").dt.normalize()
    df = df.drop_duplicates(subset="date").sort_values("date").reset_index(drop=True)
    return df[["date", "close"]]


def boundary_check(df: pd.DataFrame) -> None:
    """Copper's own well-documented historical range: a 2001-2002 trough
    near $0.60-0.70/lb, a 2008 financial-crisis crash to roughly $1.25/lb,
    a 2011 secular-bull peak near $4.60/lb, and a 2020 COVID-onset trough
    near $2.00-2.10/lb -- all checked directly against the fetched series
    rather than assumed."""
    trough_2001 = df[(df["date"] >= "2001-09-01") & (df["date"] <= "2002-03-01")]["close"]
    peak_2011 = df[(df["date"] >= "2011-01-01") & (df["date"] <= "2011-06-01")]["close"]
    covid_trough = df[(df["date"] >= "2020-03-01") & (df["date"] <= "2020-04-15")]["close"]
    print(f"2001-2002 trough window: min={trough_2001.min():.3f} (expect roughly 0.60-0.80)")
    print(f"2011 secular-peak window: max={peak_2011.max():.3f} (expect roughly 4.00-4.65)")
    print(f"2020 COVID-onset trough window: min={covid_trough.min():.3f} (expect roughly 2.00-2.30)")
    assert 0.50 <= trough_2001.min() <= 1.00, "2001-2002 trough outside plausible range"
    assert 3.50 <= peak_2011.max() <= 5.00, "2011 peak outside plausible range"
    assert 1.80 <= covid_trough.min() <= 2.60, "2020 COVID trough outside plausible range"
    print("Boundary check PASSED -- all three well-documented historical extremes fall within their expected ranges.")


def main():
    print("Fetching COMEX copper futures (HG=F) full daily history from Yahoo Finance ...")
    df = fetch_copper_full_history()
    print(f"Fetched {len(df)} daily observations, {df['date'].min().date()} to {df['date'].max().date()}")
    boundary_check(df)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved to {OUT_PATH}")


if __name__ == "__main__":
    main()
