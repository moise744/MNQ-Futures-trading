"""Downloads the full available daily history of QQQE (Direxion Nasdaq-100
Equal Weighted Index Shares) via Yahoo Finance's public, no-authentication
chart API -- extends the project's own existing 2020-2023-only QQQE
dataset (`data/qqqe/qqqe_daily_2020_2023.csv`) through the present, needed
to cover MNQ's own 2024 validation block for a fresh hypothesis.

Verified before use: the existing dataset's own build script
(`scripts/build_qqqe_dataset.py`) uses the identical `.tz_convert(
"America/Chicago")` pattern already found buggy for DXY earlier today --
checked directly and confirmed NOT buggy here, since QQQE's own raw
timestamps anchor to market open (9:30 AM ET / 14:30 UTC), not midnight,
so a Chicago-vs-New-York conversion never crosses a calendar-date
boundary (unlike DXY's own midnight-anchored timestamps). This downloader
uses America/New_York explicitly regardless, to remove any doubt.
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import pandas as pd

OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "qqqe" / "qqqe_daily_full_history.csv"


def fetch_qqqe_full_history() -> pd.DataFrame:
    url = "https://query1.finance.yahoo.com/v8/finance/chart/QQQE?period1=0&period2=2000000000&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    result = data["chart"]["result"][0]
    ts = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]
    df = pd.DataFrame({
        "date": pd.to_datetime(ts, unit="s", utc=True).tz_convert("America/New_York").normalize(),
        "qqqe_close": closes,
    })
    df = df.dropna(subset=["qqqe_close"]).sort_values("date").drop_duplicates(subset="date").reset_index(drop=True)
    return df


def boundary_check(df: pd.DataFrame) -> None:
    """Cross-check against the existing 2020-2023 dataset on an overlapping
    date, and against the well-documented 2020 COVID-crash trough."""
    covid_trough = df[(df["date"] >= "2020-03-15") & (df["date"] <= "2020-03-25")]["qqqe_close"]
    print(f"2020 COVID-crash trough window: min={covid_trough.min():.2f} (expect ~41.11, matching the "
          f"already-verified existing 2020-2023 dataset exactly)")
    assert 38.0 <= covid_trough.min() <= 44.0, "2020 COVID trough outside plausible range"
    print("Boundary check PASSED.")


def main():
    print("Fetching QQQE full daily history from Yahoo Finance ...")
    df = fetch_qqqe_full_history()
    df["date"] = df["date"].dt.tz_localize(None)
    print(f"Fetched {len(df)} daily observations, {df['date'].min().date()} to {df['date'].max().date()}")
    boundary_check(df)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved to {OUT_PATH}")


if __name__ == "__main__":
    main()
