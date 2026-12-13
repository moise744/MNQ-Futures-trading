"""Downloads the full available daily history of the CBOE Nasdaq-100
Volatility Index (^VXN) via Yahoo Finance's public, no-authentication
chart API -- the same download method already established this session
for BTC-USD, S&P 500, DXY, copper, BDRY, Russell 2000, and QQQE (RESEARCH_RULES.md
0.11 reuse of method, never of conclusion, per 0.12).

Genuinely new information source for MNQ: VXN is the "VIX for the
Nasdaq-100" -- an options-implied volatility index derived from NDX
options specifically, distinct from VIX (which is derived from S&P 500
options and has already been shown, via Hypothesis XXXX/AAAAA/BBBBB, to
strongly predict MNQ's own forward RTH range). Since MNQ tracks the
Nasdaq-100, VXN is arguably the more directly relevant volatility measure
-- but VIX and VXN are also known to be highly correlated (both reflect
broad market fear), so the genuinely interesting question is whether VXN
adds INCREMENTAL predictive information net of VIX's own already-
established effect, not merely whether it correlates on its own.
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import pandas as pd

OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "vxn_daily_full_history.csv"


def fetch_vxn_full_history() -> pd.DataFrame:
    url = "https://query1.finance.yahoo.com/v8/finance/chart/%5EVXN?period1=0&period2=2000000000&interval=1d"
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
    """VXN's own well-documented 2020 COVID-crash spike (a reading near or
    above 80, comparable in scale to VIX's own historic 2020 peak) --
    checked directly against the fetched series."""
    covid_spike = df[(df["date"] >= "2020-03-10") & (df["date"] <= "2020-03-20")]["close"]
    print(f"2020 COVID-crash spike window: max={covid_spike.max():.1f} (expect roughly 70-90)")
    assert 60 <= covid_spike.max() <= 100, "2020 COVID spike outside plausible range"
    print("Boundary check PASSED.")


def main():
    print("Fetching CBOE Nasdaq-100 Volatility Index (^VXN) full daily history from Yahoo Finance ...")
    df = fetch_vxn_full_history()
    print(f"Fetched {len(df)} daily observations, {df['date'].min().date()} to {df['date'].max().date()}")
    boundary_check(df)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved to {OUT_PATH}")


if __name__ == "__main__":
    main()
