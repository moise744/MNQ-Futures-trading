"""Download the Chicago Fed National Activity Index (CFNAI) from FRED's
public, no-API-key CSV endpoint. A genuinely new predictor and CONSTRUCTION
TYPE for this track's own discount-rate-channel family -- a broad
composite/diffusion index built from 85 individual monthly indicators
spanning production, employment, consumption/housing, and sales/orders/
inventories, distinct from every single-series predictor already tested
(RSAFS, INDPRO, HOUST, UMCSENT, JTSQUR, ICSA). Monthly frequency, long
public history from 1967.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["CFNAI"]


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
    print("\nDone. Source: FRED / Federal Reserve Bank of Chicago, public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
