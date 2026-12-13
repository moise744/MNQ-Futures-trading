"""Builds `data/external_macro/nfp_release_dates.csv` -- the actual historical
release dates of BLS's "Employment Situation" (non-farm payrolls, NFP)
report, 8:30am ET. Originally built for XAU/USD Hypothesis H30's mechanism
(does gold's volatility compress/expand around a scheduled macro-data-
surprise event, distinct from H12's FOMC scheduled-policy-decision event);
EXTENDED 2026-08-12 from its original 2004-2018 range through 2023 so the
same calendar also covers the MNQ track's own 2020-2023 development block
(MNQ Hypothesis W, a generalization check on Hypothesis V's FOMC finding) --
the original 2004-2018 dates are unchanged (a strict extension, not a
revision), so XAU/USD H30's own results are unaffected.

Two real, disclosed data-access findings from this acquisition, not
silently worked around:

1. BLS's own bulk "historical release dates" PDF
   (bls.gov/bls/histreleasedates.pdf) only covers 2000 and earlier -- not
   usable for this track's 2004-2018 development-block sample.
2. BLS's per-year "bls<year>sched.pdf" schedule files exist for 2004-2008
   only (confirmed by direct HTTP attempt, not assumed); 2009 onward
   returns 404 under that naming pattern, and every BLS *.htm index page
   tried (archived_sched.htm, schedule/news_release/empsit.htm,
   bls/news-release/empsit.htm) returned HTTP 403 (BLS's own WAF appears
   to block non-browser requests to HTML pages specifically, while static
   PDF downloads under some paths succeed) -- confirmed by direct attempt
   with full browser-equivalent headers, not assumed blocked.

Resolution, not a workaround: BLS also publishes each individual monthly
release as an archived PDF at a predictable URL,
`bls.gov/news.release/archives/empsit_<MMDDYYYY>.pdf` (confirmed working
directly). This script probes each candidate release date (first Friday
of the release month, extended to the surrounding weekdays to catch
non-standard delays -- e.g. the real, documented ~2.5-week Employment
Situation delay caused by the October 2013 US government shutdown) via a
lightweight HEAD request, and records whichever exact date returns HTTP
200 -- ground truth, not an assumed "always first Friday" rule.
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
START_YEAR, START_MONTH = 2004, 1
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
        # Candidate release dates: every weekday in days 1-25 of the month,
        # ordered starting from the first Friday (the overwhelming default)
        # then other Fridays, then any weekday (covers shutdown delays).
        candidates = []
        d = first_of_month
        fridays = []
        while d.month == m:
            if d.weekday() == 4:  # Friday
                fridays.append(d)
            d += timedelta(days=1)
        candidates.extend(fridays[:2])
        # Extend search through day 25 on any weekday for delayed releases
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
            time.sleep(0.15)  # politeness delay between probes to a government server
        status = "FOUND" if found else "NOT FOUND"
        print(f"{y}-{m:02d}: {status} {found if found else ''}")
        if found:
            rows.append({"release_date": found.isoformat(), "release_month": f"{y}-{m:02d}"})

    out = pd.DataFrame(rows).sort_values("release_date").reset_index(drop=True)
    out_path = OUT_DIR / "nfp_release_dates.csv"
    out.to_csv(out_path, index=False)
    print(f"\n{len(out)} of {(END_YEAR - START_YEAR) * 12 + (END_MONTH - START_MONTH) + 1} months found, "
          f"written to {out_path}")


if __name__ == "__main__":
    main()
