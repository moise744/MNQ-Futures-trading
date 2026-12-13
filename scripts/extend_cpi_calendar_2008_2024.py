"""Extends `data/external_macro/cpi_release_dates.csv` from its own
existing 2020-2023 (MNQ-track) coverage back to 2008-01 and forward through
2024-12, matching the FX & XAU/USD track's own standard dev
(2008-2021)/validation (2022-2024) split.

Reuses `scripts/download_cpi_calendar.py`'s own exact, already-verified
method (RESEARCH_RULES.md 0.11) -- BLS's own per-release archive PDF at a
predictable URL, probed across the CPI release's own typical day-of-month
window (8-18, weekdays only). Spot-verified before running the full range:
the archive URL pattern resolves cleanly (HTTP 200) for real CPI release
dates as far back as 2008 (e.g. cpi_02202008.pdf, the actual January-2008
CPI release date), when the request includes the same Accept/Accept-
Language headers already used in the base script -- an initial probe
without those headers spuriously 403'd, confirming the WAF is header-
sensitive, not date-range-limited.
"""
from __future__ import annotations

import time
import urllib.request
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
START_YEAR, START_MONTH = 2008, 1
END_YEAR, END_MONTH = 2024, 12


def _exists(url: str) -> bool:
    req = urllib.request.Request(url, headers=HEADERS, method="HEAD")
    try:
        r = urllib.request.urlopen(req, timeout=15)
        return r.status == 200
    except Exception:
        return False


def _month_range(y0, m0, y1, m1):
    y, m = y0, m0
    while (y, m) <= (y1, m1):
        yield y, m
        m += 1
        if m > 12:
            m, y = 1, y + 1


def main():
    rows = []
    not_found_months = []
    for y, m in _month_range(START_YEAR, START_MONTH, END_YEAR, END_MONTH):
        first_of_month = date(y, m, 1)
        candidates = []
        d = first_of_month
        while d.month == m:
            if 8 <= d.day <= 18 and d.weekday() < 5:
                candidates.append(d)
            d += timedelta(days=1)

        found = None
        for cand in candidates:
            url = f"https://www.bls.gov/news.release/archives/cpi_{cand.month:02d}{cand.day:02d}{cand.year}.pdf"
            if _exists(url):
                found = cand
                break
            time.sleep(0.12)
        status = "FOUND" if found else "NOT FOUND"
        print(f"{y}-{m:02d}: {status} {found if found else ''}")
        if found:
            rows.append({"release_date": found.isoformat(), "release_month": f"{y}-{m:02d}"})
        else:
            not_found_months.append(f"{y}-{m:02d}")

    out = pd.DataFrame(rows).sort_values("release_date").reset_index(drop=True)
    out_path = OUT_DIR / "cpi_release_dates.csv"
    out.to_csv(out_path, index=False)
    expected = (END_YEAR - START_YEAR) * 12 + (END_MONTH - START_MONTH) + 1
    print(f"\n{len(out)} of {expected} months found, written to {out_path}")
    if not_found_months:
        print(f"NOT FOUND months ({len(not_found_months)}): {not_found_months}")


if __name__ == "__main__":
    main()
