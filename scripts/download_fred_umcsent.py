"""Download the University of Michigan: Consumer Sentiment index (UMCSENT)
from FRED's public, no-API-key CSV endpoint. A genuinely new data TYPE for
this track -- a survey-based consumer confidence/growth-expectations
leading indicator, distinct from AAII's own investor-sentiment survey
(Hypothesis Z/CC/BB family) and from every already-tested hard-data
release (CPI, NFP, ICSA). Monthly frequency, long public history.
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["UMCSENT"]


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
    print("\nDone. Source: FRED / University of Michigan Surveys of Consumers, public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
