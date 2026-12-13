"""Extend the FOMC meeting-date corpus (`data/external_macro/fomc_meeting_dates.csv`)
to 2021-2025, closing the gap left by `download_fomc_calendar.py`'s own
2008-2020 scope (that script's own per-year "historical calendar" archive
pages return HTTP 404 for 2021 onward, a genuine, disclosed RESEARCH_RULES.md 0.18
data-availability limit -- confirmed by direct request, not assumed).

**Source**: the Federal Reserve's own LIVE calendar page
(federalreserve.gov/monetarypolicy/fomccalendars.htm), which -- unlike the
per-year historical archive -- already lists 2021 through the present
(and near-future scheduled) meetings. This is a genuinely different page
structure from the historical-archive pages `download_fomc_calendar.py`
parses, requiring its own extraction logic, not a copy-paste of that
script's own `<h5>`-header parser.

**Verified extraction pattern, deliberately NOT a broad date-format regex**:
every genuine FOMC policy-decision meeting on this page links to a PDF at
`/monetarypolicy/files/monetary<YYYYMMDD>a1.pdf` (the meeting's own
"Implementation Note" PDF), paired with an adjacent "Implementation Note"
HTML link -- confirmed by direct inspection to be present ONLY for actual
policy-decision meetings, not for other monetary-policy-related pages
sharing the same `monetary<date>...` URL prefix. A real false positive was
caught and excluded this way during verification: 2025-08-22's "Statement
on Longer-Run Goals and Monetary Policy Strategy" (a periodic framework-
review document, not a meeting decision) shares the `monetary20250822a.htm`
URL prefix but has NO matching `.../files/monetary20250822a1.pdf` link and
no "Implementation Note" -- correctly excluded by this pattern, and would
have been WRONGLY INCLUDED by a looser regex matching any `monetary<date>`
URL. This is exactly the kind of subtle data-contamination risk this
project's own verification discipline (RESEARCH_RULES.md 0.7) exists to catch
before it silently corrupts a downstream statistical test.
"""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
import requests

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fomc_raw_html"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fomc_meeting_dates.csv"
URL = "https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm"

# Only meetings up to (and including) this date are usable -- later ones are
# scheduled-but-not-yet-occurred, with no price reaction to measure yet.
CUTOFF_DATE = "2026-08-17"

PATTERN = re.compile(r"monetarypolicy/files/monetary(\d{8})a1\.pdf")


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Fetching {URL} ...")
    resp = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    resp.raise_for_status()
    html = resp.text
    (RAW_DIR / "fomccalendars_live.htm").write_text(html, encoding="utf-8")

    raw_dates = sorted(set(PATTERN.findall(html)))
    parsed = [pd.Timestamp(d) for d in raw_dates]
    print(f"Found {len(parsed)} verified policy-decision meeting dates on the live page "
          f"(2021 onward): {[d.strftime('%Y-%m-%d') for d in parsed]}")

    usable = [d for d in parsed if d <= pd.Timestamp(CUTOFF_DATE)]
    print(f"\n{len(usable)} of those are on or before the cutoff ({CUTOFF_DATE}) and usable "
          f"(the rest are scheduled-but-not-yet-occurred): "
          f"{[d.strftime('%Y-%m-%d') for d in usable]}")

    # per-year sanity check -- every full year (2021-2025) should show exactly 8
    by_year = pd.Series([d.year for d in usable]).value_counts().sort_index()
    print(f"\nPer-year counts:\n{by_year}")

    existing = pd.read_csv(OUT_PATH)
    existing["fomc_statement_date"] = pd.to_datetime(existing["fomc_statement_date"])
    print(f"\nExisting corpus (2008-2020): {len(existing)} meetings, "
          f"{existing['fomc_statement_date'].min().date()} .. {existing['fomc_statement_date'].max().date()}")

    combined = pd.concat([existing["fomc_statement_date"], pd.Series(usable)]).drop_duplicates().sort_values()
    out_df = pd.DataFrame({"fomc_statement_date": combined.dt.strftime("%Y-%m-%d")})
    out_df.to_csv(OUT_PATH, index=False)
    print(f"\nExtended corpus saved: {len(out_df)} total meetings, "
          f"{combined.min().date()} .. {combined.max().date()} -> {OUT_PATH}")


if __name__ == "__main__":
    main()
