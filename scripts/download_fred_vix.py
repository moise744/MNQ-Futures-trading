"""Download the CBOE Volatility Index (VIX) daily close from FRED's public,
no-API-key CSV endpoint -- justified by XAU/USD Phase 1 candidate #4
(safe-haven/risk-off co-movement), previously deprioritized in the Phase 4
queue for lacking an owned risk/vol proxy. Confirmed reachable this session
(HTTP 200, coverage back to 1990) before committing to it as the source.

A separate script from `download_fred_treasury_yields.py` (not folded into
it) -- that script is already cited by name in the H5/H6 pre-registrations
and results reports for the yield series specifically; keeping this series
in its own script preserves those citations' accuracy rather than silently
changing what a previously-referenced script fetches.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["VIXCLS"]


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
    print("\nDone. Source: FRED (Federal Reserve Bank of St. Louis), public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
