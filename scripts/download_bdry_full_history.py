"""Downloads the full available daily history of BDRY (the Breakwave Dry
Bulk Shipping ETF, which holds dry-bulk freight futures contracts) via
Yahoo Finance's public, no-authentication chart API -- the same download
method already established this session for BTC-USD, S&P 500, DXY, and
copper (RESEARCH_RULES.md 0.11 reuse of method, never of conclusion, per 0.12).

Genuinely new information source and mechanism for MNQ: dry-bulk shipping
freight rates reflect the balance of global cargo demand (primarily
industrial/agricultural commodities: iron ore, coal, grain) against vessel
supply -- a classic macro leading indicator distinct from copper's
industrial-metal-specific demand story (already Discovery-tested and
closed as a clean, wrong-signed null, reports/COPPER_EVIDENCE_GATHERING.md)
and from oil's energy-cost channel (Hypothesis LLL). BDRY is a genuine,
freely-accessible, real-time market-priced proxy for this concept, though
disclosed explicitly as an ETF holding shipping FUTURES contracts (subject
to roll-cost/contango effects), not the raw Baltic Dry Index itself, which
has no clean free daily source.
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import pandas as pd

OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "bdry_daily_full_history.csv"


def fetch_bdry_full_history() -> pd.DataFrame:
    url = "https://query1.finance.yahoo.com/v8/finance/chart/BDRY?period1=0&period2=2000000000&interval=1d"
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
    """BDRY's own well-documented history: a sharp, well-publicized 2021
    dry-bulk freight boom (post-COVID supply-chain congestion, widely
    covered financial-press event) should show as a clear multi-month
    price surge relative to its own 2020 levels -- checked directly."""
    early_2020 = df[(df["date"] >= "2020-01-01") & (df["date"] <= "2020-04-01")]["close"]
    late_2021 = df[(df["date"] >= "2021-09-01") & (df["date"] <= "2021-12-01")]["close"]
    print(f"Early-2020 baseline window: mean={early_2020.mean():.2f}")
    print(f"Late-2021 freight-boom window: mean={late_2021.mean():.2f}")
    ratio = late_2021.mean() / early_2020.mean()
    print(f"Ratio: {ratio:.2f}x (expect a clear multi-fold increase, consistent with the well-documented "
          f"2021 dry-bulk freight-rate boom)")
    assert ratio > 1.5, "Expected 2021 freight boom not visible in the fetched series"
    print("Boundary check PASSED.")


def main():
    print("Fetching BDRY (Breakwave Dry Bulk Shipping ETF) full daily history from Yahoo Finance ...")
    df = fetch_bdry_full_history()
    print(f"Fetched {len(df)} daily observations, {df['date'].min().date()} to {df['date'].max().date()}")
    boundary_check(df)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved to {OUT_PATH}")


if __name__ == "__main__":
    main()
