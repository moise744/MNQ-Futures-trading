"""Extends `data/external_macro/nfp_release_dates.csv` (originally 2004-2018,
already extended once to 2023-12 by `download_nfp_calendar.py`) through
2024-12, so the same calendar covers this track's own standard 2022-2024
validation block in full.

A separate script from `download_nfp_calendar.py` (not modified in place),
preserving that script's own already-cited 2004-2023 output exactly as
existing reports reference it -- the same convention already established
for `extend_fomc_calendar_2021_2025.py` vs. `download_fomc_calendar.py`.

Reuses the identical, already-verified BLS archived-PDF-probe method
(`bls.gov/news.release/archives/empsit_<MMDDYYYY>.pdf`, HTTP 200 = ground
truth) -- no new data-access method, just extending the same verified
approach one more calendar year.
"""
from __future__ import annotations

import time
import urllib.request
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
OUT_PATH = OUT_DIR / "nfp_release_dates.csv"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
START_YEAR, START_MONTH = 2024, 1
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
    existing = pd.read_csv(OUT_PATH)
    print(f"Existing corpus: {len(existing)} rows, {existing['release_date'].min()} .. "
          f"{existing['release_date'].max()}")

    rows = []
    for y, m in _month_range(START_YEAR, START_MONTH, END_YEAR, END_MONTH):
        first_of_month = date(y, m, 1)
        candidates = []
        d = first_of_month
        fridays = []
        while d.month == m:
            if d.weekday() == 4:
                fridays.append(d)
            d += timedelta(days=1)
        candidates.extend(fridays[:2])
        d = first_of_month
        while d.month == m and d.day <= 25:
            if d.weekday() < 5 and d not in candidates:
                candidates.append(d)
            d += timedelta(days=1)

        found = None
        for cand in candidates:
            url = f"https://www.bls.gov/news.release/archives/empsit_{cand.month:02d}{cand.day:02d}{cand.year}.pdf"
            if _exists(url):
                found = cand
                break
            time.sleep(0.15)
        status = "FOUND" if found else "NOT FOUND"
        print(f"{y}-{m:02d}: {status} {found if found else ''}")
        if found:
            rows.append({"release_date": found.isoformat(), "release_month": f"{y}-{m:02d}"})

    new_rows = pd.DataFrame(rows)
    combined = pd.concat([existing, new_rows], ignore_index=True).drop_duplicates(
        subset="release_date"
    ).sort_values("release_date").reset_index(drop=True)
    combined.to_csv(OUT_PATH, index=False)
    print(f"\n{len(new_rows)} of {(END_YEAR - START_YEAR) * 12 + (END_MONTH - START_MONTH) + 1} "
          f"new months found. Combined corpus: {len(combined)} rows, written to {OUT_PATH}")


if __name__ == "__main__":
    main()
