"""Download the Federal Reserve's Trade Weighted U.S. Dollar Index: Broad,
Goods and Services (DTWEXBGS) from FRED's public, no-API-key CSV endpoint.
A Fed-published series (not ICE-licensed), confirmed to return full history
(2006-present) unlike the ICE BofA series blocked in Hypothesis III's own
research -- see reference_ice_bofa_fred_blocked.md. Justified by MNQ
Hypothesis JJJ (dollar-strength/multinational-earnings-translation channel).
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["DTWEXBGS"]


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
    print("\nDone. Source: FRED / Federal Reserve Board H.10, public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
