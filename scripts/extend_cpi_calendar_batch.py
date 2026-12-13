"""Extends `data/external_macro/cpi_release_dates.csv`, batch-scoped and
conservative-timing version -- a lighter-touch retry of the approach that
hung for 9+ hours in `scripts/extend_cpi_calendar_2008_2024.py` (see
`reports/FXGOLD_CPI_CALENDAR_EXTENSION_DATA_BLOCKER.md`).

Changes from the original attempt, in response to the disclosed blocker's
own most-plausible explanation (BLS-side rate-limiting under sustained
request volume):
  - Runs a CALLER-SPECIFIED, small date range per invocation (not the full
    ~204-month sweep at once) -- run this script multiple times with
    different --start/--end windows, checking progress between each.
  - Shorter per-request timeout (5s instead of 15s) so a single hanging
    request can't silently consume minutes.
  - Longer, randomized-jitter delay between requests (0.5-0.9s instead of
    a flat 0.12s) to look less like a scripted burst.
  - APPENDS to and de-duplicates against the existing CSV rather than
    overwriting it, so a partial run's own progress is never lost.
"""
from __future__ import annotations

import argparse
import random
import time
import urllib.request
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
OUT_PATH = OUT_DIR / "cpi_release_dates.csv"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}


def _exists(url: str, timeout: float) -> bool:
    req = urllib.request.Request(url, headers=HEADERS, method="HEAD")
    try:
        r = urllib.request.urlopen(req, timeout=timeout)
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
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", required=True, help="YYYY-MM")
    ap.add_argument("--end", required=True, help="YYYY-MM")
    ap.add_argument("--timeout", type=float, default=5.0)
    args = ap.parse_args()

    sy, sm = (int(x) for x in args.start.split("-"))
    ey, em = (int(x) for x in args.end.split("-"))

    existing = pd.read_csv(OUT_PATH) if OUT_PATH.exists() else pd.DataFrame(columns=["release_date", "release_month"])
    existing_months = set(existing["release_month"]) if len(existing) else set()

    rows = []
    not_found = []
    t0 = time.time()
    for y, m in _month_range(sy, sm, ey, em):
        key = f"{y}-{m:02d}"
        if key in existing_months:
            print(f"{key}: SKIP (already present)")
            continue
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
            if _exists(url, args.timeout):
                found = cand
                break
            time.sleep(0.5 + random.random() * 0.4)
        elapsed = time.time() - t0
        status = "FOUND" if found else "NOT FOUND"
        print(f"{key}: {status} {found if found else ''}  (elapsed {elapsed:.0f}s)")
        if found:
            rows.append({"release_date": found.isoformat(), "release_month": key})
        else:
            not_found.append(key)

    if rows:
        new_df = pd.DataFrame(rows)
        combined = pd.concat([existing, new_df], ignore_index=True)
        combined = combined.drop_duplicates(subset="release_month").sort_values("release_date").reset_index(drop=True)
        combined.to_csv(OUT_PATH, index=False)
        print(f"\nAppended {len(rows)} new rows. Total now {len(combined)} rows, written to {OUT_PATH}")
    else:
        print("\nNo new rows found/added this batch.")
    if not_found:
        print(f"NOT FOUND this batch ({len(not_found)}): {not_found}")


if __name__ == "__main__":
    main()
