"""Builds `data/external_macro/cpi_release_dates.csv` -- the actual
historical release dates of BLS's Consumer Price Index (CPI) report,
8:30am ET. Reuses the exact same proven approach as
`scripts/download_nfp_calendar.py` (BLS's own per-release archive PDF at
a predictable URL, `bls.gov/news.release/archives/cpi_<MMDDYYYY>.pdf`,
confirmed reachable directly before writing this script), adapted for
CPI's own release-date pattern: unlike NFP's "first Friday" convention,
CPI has no clean day-of-week rule -- it is typically released any weekday
around the 10th-16th of the month, so candidate dates are probed across a
wider day-of-month window (days 8-18) rather than anchored to a specific
weekday.

Built for MNQ Hypothesis Z (pre/post-CPI volatility regime) -- the first
test of this specific scheduled-event type on EITHER track (XAU/USD's own
H12/H30 covered FOMC and NFP only).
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
START_YEAR, START_MONTH = 2020, 1
END_YEAR, END_MONTH = 2023, 12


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
    for y, m in _month_range(START_YEAR, START_MONTH, END_YEAR, END_MONTH):
        first_of_month = date(y, m, 1)
        # CPI has no clean day-of-week rule -- probe every weekday in days 8-18 of the month,
        # the CPI release's own typical window, extended slightly for delayed releases.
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
            time.sleep(0.15)  # politeness delay between probes to a government server
        status = "FOUND" if found else "NOT FOUND"
        print(f"{y}-{m:02d}: {status} {found if found else ''}")
        if found:
            rows.append({"release_date": found.isoformat(), "release_month": f"{y}-{m:02d}"})

    out = pd.DataFrame(rows).sort_values("release_date").reset_index(drop=True)
    out_path = OUT_DIR / "cpi_release_dates.csv"
    out.to_csv(out_path, index=False)
    print(f"\n{len(out)} of {(END_YEAR - START_YEAR) * 12 + (END_MONTH - START_MONTH) + 1} months found, "
          f"written to {out_path}")


if __name__ == "__main__":
    main()
