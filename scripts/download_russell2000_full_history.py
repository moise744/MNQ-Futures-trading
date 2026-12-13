"""Downloads the full available daily history of the Russell 2000 index
(^RUT) via Yahoo Finance's public, no-authentication chart API -- the
same download method already established this session for BTC-USD,
S&P 500, DXY, copper, and BDRY (RESEARCH_RULES.md 0.11 reuse of method, never of
conclusion, per 0.12).

Genuinely new information source and mechanism for MNQ: small-cap
(Russell 2000) vs. large-cap-growth (Nasdaq-100/MNQ) relative performance
is a classic market-breadth/leadership-divergence concept -- narrow
leadership (large caps far outperforming small caps) is a well-documented
technical warning sign of fragile, unsustainable market strength,
genuinely distinct from every cross-asset commodity/macro predictor
already tested on this track.
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import pandas as pd

OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "russell2000_daily_full_history.csv"


def fetch_russell2000_full_history() -> pd.DataFrame:
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%5ERUT?period1=0&period2=2000000000&interval=1d"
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
    """Russell 2000's own well-documented 2020 COVID-crash trough (roughly
    950-1000) and its own subsequent 2021 post-COVID recovery peak
    (roughly 2400) -- checked directly against the fetched series."""
    covid_trough = df[(df["date"] >= "2020-03-15") & (df["date"] <= "2020-03-25")]["close"]
    recovery_peak = df[(df["date"] >= "2021-01-01") & (df["date"] <= "2021-06-01")]["close"]
    print(f"2020 COVID-crash trough window: min={covid_trough.min():.1f} (expect roughly 950-1050)")
    print(f"2021 post-COVID recovery peak window: max={recovery_peak.max():.1f} (expect roughly 2200-2450)")
    assert 850 <= covid_trough.min() <= 1150, "2020 COVID trough outside plausible range"
    assert 2000 <= recovery_peak.max() <= 2600, "2021 recovery peak outside plausible range"
    print("Boundary check PASSED.")


def main():
    print("Fetching Russell 2000 (^RUT) full daily history from Yahoo Finance ...")
    df = fetch_russell2000_full_history()
    print(f"Fetched {len(df)} daily observations, {df['date'].min().date()} to {df['date'].max().date()}")
    boundary_check(df)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved to {OUT_PATH}")


if __name__ == "__main__":
    main()
