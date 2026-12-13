"""Builds `data/external_macro/nvda_earnings_dates.csv` -- NVIDIA's actual
quarterly earnings-release dates, 2020-2023, sourced directly from SEC
EDGAR's own filing history (ground truth, not a third-party blog list).

Built for MNQ Hypothesis AA: does MNQ's own volatility regime show the
same scheduled-information-arrival compression/expansion pattern already
found around FOMC (V), NFP (W), and CPI (Z), around a single mega-cap
constituent's own earnings release -- a genuinely different, MNQ-native
mechanism family (single-stock concentration risk within a market-cap-
weighted growth index), sourced from a fresh WebSearch discovery pass, not
ported from the XAU/USD track (gold has no earnings).

Method: SEC's public `data.sec.gov/submissions/CIK<cik>.json` endpoint
lists every filing NVIDIA (CIK 0001045810) has made, including its
machine-readable "items" field -- 8-K Item 2.02 ("Results of Operations
and Financial Condition") is the exact SEC item code for an earnings
release, letting this script isolate genuine earnings 8-Ks from NVIDIA's
many other 8-K filings (executive changes, litigation, etc.) precisely,
not by guessing dates. The "recent" endpoint only covers filings from
2020-06-12 onward; the older filings are in a separate paginated file
(`CIK0001045810-submissions-001.json`, covering 1998-2020-06-10) --  both
were queried to cover the full 2020-2023 range without a gap.

One genuine, disclosed data point: 2022 shows FIVE 2.02 filings, not four
-- NVIDIA filed a preliminary Q2 FY23 results announcement on 2022-08-08
(warning of weak gaming-segment revenue ahead of full results on
2022-08-24) as its own separate Item 2.02 8-K. Both are kept, since both
are genuine "results of operations" disclosures that plausibly moved the
market, not a data error.

NVIDIA reports after the regular session closes (confirmed ~4:20-4:30pm
ET via public reporting), unlike FOMC/NFP/CPI's fixed intraday times --
Hypothesis AA's own pre-registration accounts for this with a different
window construction.
"""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import pandas as pd

OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
HEADERS = {"User-Agent": "Research research@example.com"}
CIK = "0001045810"


def _fetch(url: str) -> dict:
    req = urllib.request.Request(url, headers=HEADERS)
    r = urllib.request.urlopen(req, timeout=20)
    return json.loads(r.read())


def _earnings_dates_from(block: dict, start: str, end: str) -> list[str]:
    forms = block["form"]
    dates = block["filingDate"]
    items = block.get("items", [""] * len(forms))
    out = []
    for f, d, it in zip(forms, dates, items):
        if f == "8-K" and start <= d <= end and "2.02" in it.split(","):
            out.append(d)
    return out


def main():
    recent = _fetch(f"https://data.sec.gov/submissions/CIK{CIK}.json")["filings"]["recent"]
    older = _fetch(f"https://data.sec.gov/submissions/CIK{CIK}-submissions-001.json")

    dates = set()
    dates.update(_earnings_dates_from(recent, "2020-01-01", "2023-12-31"))
    dates.update(_earnings_dates_from(older, "2020-01-01", "2020-06-11"))

    out = pd.DataFrame({"earnings_release_date": sorted(dates)})
    out_path = OUT_DIR / "nvda_earnings_dates.csv"
    out.to_csv(out_path, index=False)
    print(f"{len(out)} NVIDIA earnings-release dates (SEC 8-K Item 2.02, 2020-2023) written to {out_path}")
    for d in out["earnings_release_date"]:
        print(f"  {d}")


if __name__ == "__main__":
    main()
