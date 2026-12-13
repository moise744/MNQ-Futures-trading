"""Download Total Nonfarm Payroll Employment (PAYEMS) from FRED's public,
no-API-key CSV endpoint. FX Macro Nowcasting Program Session 7: the target
series for testing whether already-owned ICSA (weekly initial jobless
claims) can serve as a genuine leading footprint for the monthly NFP
payroll-change figure (Part I Sec 1 Question B), never previously built on
this project. Monthly frequency, level in thousands of persons, history
from 1939-01 (FRED's own full available history).
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["PAYEMS"]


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
    print("\nDone. Source: FRED / BLS Current Employment Statistics, public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
