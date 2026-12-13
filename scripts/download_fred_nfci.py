"""Download the Chicago Fed National Financial Conditions Index (NFCI)
from FRED's public, no-API-key CSV endpoint. A genuinely new predictor
and mechanism TYPE for the MNQ track -- a broad, weekly-updated composite
financial-STRESS/tightness index (money markets, debt and equity markets,
and the banking system, ~105 individual indicators), distinct from every
already-tested series: CFNAI/INDPRO/RSAFS (real-economy ACTIVITY, not
financial conditions), VIX/VXN/GEX (options-market-specific volatility,
not broad financial-system stress), and the yield-curve-slope family
(a single rate relationship, not a composite). Weekly frequency, public
history from 1971.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["NFCI"]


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
