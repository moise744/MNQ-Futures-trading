"""Download the CBOE Gold ETF Volatility Index (GVZ, "the gold VIX") daily
close from FRED's public, no-API-key CSV endpoint -- gold's own dedicated
options-implied volatility index (derived from GLD options), a genuinely
new information source for the XAU/USD track: every prior volatility test
(H12/H30) measured gold's own REALIZED volatility around scheduled events,
descriptively, with no options data owned to monetize it. GVZ is the direct
options-market analogue of the VIX/MNQ relationship that produced this
project's single strongest MNQ finding (Hypothesis XXXX and its own joint-
model family) -- never before tried on XAU/USD.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["GVZCLS"]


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
