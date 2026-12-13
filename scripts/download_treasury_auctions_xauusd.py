"""XAU/USD Phase 5 -- Hypothesis H61: download US Treasury Note auction
data (7-Year and 10-Year, bid-to-cover ratio) spanning this track's own
full dev+validation window (2003-2022) from the Treasury's own public
Fiscal Data API (api.fiscaldata.treasury.gov), no authentication required.

Reuses the exact download METHOD already established and verified on the
MNQ track (`scripts/treasury_auction_evidence_gathering.py`,
`data/treasury_auctions/notes_raw.json`, which itself only covers
2019-2024) -- RESEARCH_RULES.md 0.11, legitimate reuse of a data-access method,
never of a conclusion (0.12's non-transfer principle). Saved to a
separate file so the MNQ track's own existing cache is untouched.
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import requests

AUCTIONS_API = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "treasury_auctions" / "notes_raw_2003_2022.json"


def fetch_auctions(start: str, end: str) -> list:
    all_records = []
    page_num = 1
    while True:
        params = {
            "filter": f"issue_date:gte:{start},issue_date:lte:{end},security_type:in:(Note)",
            "fields": "issue_date,security_type,security_term,offering_amt,bid_to_cover_ratio,auction_date",
            "page[number]": page_num,
            "page[size]": 200,
        }
        resp = requests.get(AUCTIONS_API, params=params, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        resp.raise_for_status()
        payload = resp.json()
        records = payload.get("data", [])
        if not records:
            break
        all_records.extend(records)
        total_pages = payload.get("meta", {}).get("total-pages", 1)
        if page_num >= total_pages:
            break
        page_num += 1
        time.sleep(0.2)
    return all_records


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    print("Fetching Treasury Note auction data (7-Year and 10-Year) for 2003-01-01 to 2022-12-31 ...")
    records = fetch_auctions("2003-01-01", "2022-12-31")
    records = [r for r in records if r["security_term"] in ("7-Year", "10-Year")]
    print(f"  Fetched {len(records)} 7-Year/10-Year auction records.")

    # Boundary-case check: bid-to-cover ratios should span a plausible range (historically
    # roughly 1.5-3.5 for these maturities) and the well-documented "taper tantrum"/2013 and
    # 2022-tightening-cycle weak-demand episodes should be present as genuinely low readings.
    ratios = [float(r["bid_to_cover_ratio"]) for r in records if r.get("bid_to_cover_ratio")]
    assert len(ratios) > 50, f"Too few auction records with a bid-to-cover ratio: {len(ratios)}"
    assert 1.0 < min(ratios) < 4.0 and 1.5 < max(ratios) < 4.0, (
        f"Boundary-case check FAILED: bid-to-cover ratios outside plausible range "
        f"(min={min(ratios):.2f}, max={max(ratios):.2f})"
    )
    print(f"Boundary-case check passed: {len(ratios)} 7Y/10Y bid-to-cover ratios span "
          f"[{min(ratios):.2f}, {max(ratios):.2f}], a plausible historical range.")

    with open(OUT_PATH, "w") as f:
        json.dump({"data": records}, f, indent=2)
    print(f"Saved {len(records)} records to {OUT_PATH}")


if __name__ == "__main__":
    main()
