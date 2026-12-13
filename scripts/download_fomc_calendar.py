"""Download and parse FOMC meeting dates from the Federal Reserve's own
public historical calendar pages (federalreserve.gov), no API key or
registration -- justified by XAU/USD Phase 1 candidate #3 (FOMC/scheduled-
event drift), Phase 4 queue position #11.

Each year has its own historical page
(federalreserve.gov/monetarypolicy/fomchistorical<YEAR>.htm), and the raw
HTML format differs slightly across years (some `<h5>` headers carry no
class attribute, others do) -- confirmed by direct inspection before
writing this parser, not assumed uniform. Regular scheduled meetings are
distinguished from unscheduled emergency "Conference Call" entries, which
are excluded (RESEARCH_RULES.md 0.7's own bar: only test what the mechanism
actually claims -- unscheduled emergency calls are not "scheduled events"
in the sense H11 is testing).

Two-day meetings (the normal case) and meetings spanning a month boundary
(e.g. "Jul/Aug 31-1 Meeting") are both handled: the STATEMENT release date
used is always the meeting's LAST day, since that is when the FOMC
statement is actually published intraday.

Raw HTML pages are saved for reproducibility (same raw/derived separation
discipline as the Dukascopy and FRED sources); the parsed result is saved
to `data/external_macro/fomc_meeting_dates.csv`.
"""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
import requests

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fomc_raw_html"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fomc_meeting_dates.csv"
YEARS = range(2008, 2021)  # extended 2026-08-17 for the FX & XAU/USD track's own meeting-tier hypothesis
# (Kathy Lien seed #59) -- 2021-2025 pages return HTTP 404 at this same URL pattern (checked directly,
# a genuine, disclosed RESEARCH_RULES.md 0.18 data-availability limit: the Fed's own "historical" calendar archive
# does not yet cover 2021 onward under this URL scheme), so 2019-2020 is as far as this specific source
# currently extends; 2008-2018 portion unchanged from the original XAU/USD-track fetch.

MONTHS = {
    "January": 1, "February": 2, "March": 3, "April": 4, "May": 5, "June": 6,
    "July": 7, "August": 8, "September": 9, "October": 10, "November": 11, "December": 12,
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "Jun": 6, "Jul": 7, "Aug": 8,
    "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}

HEADER_RE = re.compile(r"<h5[^>]*>([^<]*Meeting[^<]*-\s*(\d{4}))</h5>")

# Four distinct date-portion formats, confirmed by direct inspection across all 11 years' pages
# (2008-2018), not assumed uniform in advance:
#   1. Slash cross-month:      "Jul/Aug 31-1"        -> month1/month2, day1-day2
#   2. Full-name cross-month:  "July 31-August 1"    -> month1 day1-month2 day2
#   3. Same-month range:       "January 24-25"       -> month1 day1-day2
#   4. Single day:             "March 13"            -> month1 day1
# Tried in this order (most-specific first) so a same-month range is never mistaken for a
# cross-month one and vice versa.
PATTERNS = [
    re.compile(r"^([A-Za-z]+)/([A-Za-z]+)\s+(\d{1,2})-(\d{1,2})$"),          # 1
    re.compile(r"^([A-Za-z]+)\s+(\d{1,2})-([A-Za-z]+)\s+(\d{1,2})$"),        # 2
    re.compile(r"^([A-Za-z]+)\s+(\d{1,2})-(\d{1,2})$"),                     # 3
    re.compile(r"^([A-Za-z]+)\s+(\d{1,2})$"),                               # 4
]


def parse_meeting_header(text: str, year: int) -> pd.Timestamp:
    """Parse a meeting-header date portion into the meeting's LAST day (the
    FOMC statement release date). Returns a UTC-midnight Timestamp."""
    header = re.sub(r"\s+", " ", text.split(" Meeting")[0]).strip()

    m = PATTERNS[0].match(header)  # slash cross-month: month1/month2 day1-day2
    if m:
        _, month2, _, day2 = m.groups()
        last_month, last_day = month2, int(day2)
    else:
        m = PATTERNS[1].match(header)  # full-name cross-month: month1 day1-month2 day2
        if m:
            _, _, month2, day2 = m.groups()
            last_month, last_day = month2, int(day2)
        else:
            m = PATTERNS[2].match(header)  # same-month range: month1 day1-day2
            if m:
                month1, _, day2 = m.groups()
                last_month, last_day = month1, int(day2)
            else:
                m = PATTERNS[3].match(header)  # single day: month1 day1
                if not m:
                    raise ValueError(f"Unrecognized meeting-header date format: {header!r}")
                month1, day1 = m.groups()
                last_month, last_day = month1, int(day1)

    month = MONTHS[last_month]
    first_month_str = header.split("/")[0].split(" ")[0].split("-")[0]
    # A cross-month meeting ending in January belongs to the following calendar year --
    # checked explicitly, not observed in this project's 2008-2018 data, but guarded regardless.
    actual_year = year + 1 if (month == 1 and MONTHS.get(first_month_str) == 12) else year
    return pd.Timestamp(year=actual_year, month=month, day=last_day, tz="UTC")


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    all_dates = []
    for year in YEARS:
        url = f"https://www.federalreserve.gov/monetarypolicy/fomchistorical{year}.htm"
        print(f"Fetching {year} from {url} ...")
        resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        resp.raise_for_status()
        html = resp.text
        (RAW_DIR / f"fomchistorical{year}.htm").write_text(html, encoding="utf-8")

        headers = HEADER_RE.findall(html)
        year_dates = []
        for full_text, hdr_year in headers:
            if "Conference Call" in full_text:
                continue  # unscheduled emergency call, excluded (Section 2 of H11 pre-registration)
            if "(unscheduled)" in full_text or "(cancelled)" in full_text:
                # found 2026-08-17 extending to 2020: the COVID-era emergency-cut meetings (2020-03-02,
                # 2020-03-15) and a 2020-03-17/18 regularly-scheduled meeting the Fed itself cancelled in
                # favor of those emergency actions -- same exclusion logic as "Conference Call" above,
                # confirmed by direct inspection of data/external_macro/fomc_raw_html/fomchistorical2020.htm
                continue
            date = parse_meeting_header(full_text, int(hdr_year))
            year_dates.append(date)
        year_dates = sorted(set(year_dates))
        print(f"  {len(year_dates)} scheduled meetings found: {[d.strftime('%Y-%m-%d') for d in year_dates]}")
        all_dates.extend(year_dates)

    all_dates = sorted(set(all_dates))
    out_df = pd.DataFrame({"fomc_statement_date": [d.strftime("%Y-%m-%d") for d in all_dates]})
    out_df.to_csv(OUT_PATH, index=False)
    print(f"\nTotal scheduled FOMC meetings 2008-2018: {len(all_dates)}")
    print(f"Saved to {OUT_PATH}")


if __name__ == "__main__":
    main()
