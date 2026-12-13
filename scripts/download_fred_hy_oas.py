"""Download ICE BofA US High Yield Index Option-Adjusted Spread (HY OAS,
BAMLH0A0HYM2) daily series from FRED's public, no-API-key CSV endpoint --
justified by MNQ Hypothesis III (credit-spread/risk-appetite channel,
distinct from the just-closed rates-channel family FFF/GGG/HHH). Same
reusable pattern as download_fred_vix.py / download_fred_treasury_yields.py.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["BAMLH0A0HYM2"]


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for series in SERIES:
        # cosd= forces the full available history -- the bare endpoint without it was observed to
        # silently return only a recent default window (last ~3 years), not the full series.
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}&cosd=1990-01-01"
        print(f"Fetching {series} from {url} ...")
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        out_path = DATA_DIR / f"fred_{series.lower()}.csv"
        out_path.write_bytes(resp.content)
        print(f"  Saved {out_path} ({resp.text.count(chr(10)):,} lines)")
    print("\nDone. Source: FRED (Federal Reserve Bank of St. Louis), public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
