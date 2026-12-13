"""Download the JOLTS Job Openings Rate (JTSJOL) from FRED's public,
no-API-key CSV endpoint. A genuinely distinct sub-component of the same
JOLTS survey already partly used on this track (JTSQUR, Quits Rate) --
Job Openings measures EMPLOYER-side labor demand/tightness, while Quits
measures WORKER-side confidence, a different informational channel within
the same release. Job Openings: Total Nonfarm, Percent, Monthly,
Seasonally Adjusted. History begins December 2000 (JOLTS survey
inception).
"""
from __future__ import annotations

from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["JTSJOR"]  # Job Openings: Rate (JTSJOR), Total Nonfarm, Percent, SA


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
    print("\nDone. Source: FRED / BLS JOLTS, public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
