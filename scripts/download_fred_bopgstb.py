"""Download the US International Trade in Goods and Services balance
(BOPGSTB) from FRED's public, no-API-key CSV endpoint. A genuinely new
predictor and MECHANISM TYPE for this track -- a trade-flow/capital-
account channel, distinct from every discount-rate/Fed-policy predictor
already tested (DGS10/DGS2/DFII10/ICSA/UMCSENT/RSAFS/INDPRO/HOUST/JTSQUR).
Monthly frequency, history from 1992-01.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["BOPGSTB"]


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
    print("\nDone. Source: FRED / BEA/Census Bureau international trade data, public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
