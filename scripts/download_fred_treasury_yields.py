"""Download US Treasury constant-maturity yield series from FRED's public,
no-API-key CSV endpoint (RESEARCH_RULES.md 0.3's "new source, evidence-first
justification" standard -- justified by XAU/USD Phase 1 candidate #9,
prioritized #5 in the Phase 4 queue: gold vs. nominal yield-curve dynamics).

FRED's `fredgraph.csv` endpoint requires no registration and no API key --
confirmed reachable this session (HTTP 200) before committing to this as
the data source, per RESEARCH_RULES.md 0.18's blocked-data-access protocol (report
a block if one exists; this one did not).

Series: DGS10 (10-Year Treasury Constant Maturity Rate), DGS2 (2-Year),
DFII10 (10-Year Treasury Inflation-Indexed Security / TIPS real yield,
added for XAU/USD Hypothesis H6 -- starts 2003-01-02, fully covering the
XAU/USD corpus), DCOILWTICO (WTI crude oil spot price, added for
Hypothesis H24 -- sourced from a fresh WebSearch discovery pass over
academic gold-oil literature, not the existing repo corpus; starts 1986,
fully covering the XAU/USD corpus). All are business-day series;
non-trading-day gaps are normal, not an error. Saved to
`data/external_macro/`, one CSV per series, exactly as downloaded (no
transformation at download time -- transformation happens in the analysis
script that consumes this, keeping the raw source and the derived feature
separate, same discipline as the Dukascopy raw/compiled split).
"""
from __future__ import annotations

import sys
from pathlib import Path

import requests

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
SERIES = ["DGS10", "DGS2", "DFII10", "DCOILWTICO"]


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for series in SERIES:
        url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
        print(f"Fetching {series} from {url} ...")
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        out_path = DATA_DIR / f"fred_{series.lower()}.csv"
        out_path.write_bytes(resp.content)
        n_lines = resp.text.count("\n")
        print(f"  Saved {out_path} ({n_lines:,} lines)")
    print("\nDone. Source: FRED (Federal Reserve Bank of St. Louis), public CSV endpoint, no API key.")


if __name__ == "__main__":
    main()
