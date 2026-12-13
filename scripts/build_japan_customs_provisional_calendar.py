"""FX Macro Nowcasting Program -- builds a genuine, structured historical
calendar of Japan Customs' own "First 10 and 20 Days Provisional" trade-
statistics release dates, from the Ministry of Finance's own official
press-release archive page (a real primary source, RESEARCH_RULES.md Part I §4).

Source: https://www.customs.go.jp/toukei/shinbun/happyou_e.htm (fetched
and cached locally first, per this project's own standing verify-before-
trusting discipline -- confirmed real, parseable HTML via direct
inspection before writing this parser).

Output: data/jpy_trade_stats/japan_customs_provisional_release_calendar.csv
-- reference_period, period_type (10d/20d), reference_month, release_date,
lag_days (release_date - reference-period end date). This is a genuine,
reusable data asset, not a one-off calculation -- resolves the
publication-lag question for Session 3's own JPY finding with the FULL
available history, not just the 4 examples spot-checked by hand.
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

import pandas as pd

HTML_PATH = Path(__file__).resolve().parent.parent / "data" / "jpy_trade_stats" / "japan_customs_press_releases_raw.html"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "jpy_trade_stats" / "japan_customs_provisional_release_calendar.csv"

MONTH_MAP = {
    "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6,
    "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12,
}

# Matches e.g. "Jul.2026(First 20 days)" </td> ... "Aug.07.2026(Prov.)"
ROW_RE = re.compile(
    r"<td[^>]*>([A-Za-z]{3})\.(\d{4})\(First (10|20) days\)</td>\s*"
    r"<td[^>]*>([A-Za-z]{3})\.(\d{2})\.(\d{4})\(Prov\.\)</td>",
    re.IGNORECASE,
)


def period_end_date(ref_month: int, ref_year: int, period_days: int) -> date:
    return date(ref_year, ref_month, period_days)


def main():
    if not HTML_PATH.exists():
        raise SystemExit(f"Raw HTML not found at {HTML_PATH} -- fetch and save it first.")

    html = HTML_PATH.read_text(encoding="utf-8", errors="ignore")
    matches = ROW_RE.findall(html)
    print(f"Parsed {len(matches)} provisional-release rows from the raw HTML.")

    rows = []
    for ref_mon_str, ref_year_str, period_days_str, rel_mon_str, rel_day_str, rel_year_str in matches:
        ref_month = MONTH_MAP[ref_mon_str[:3].title()]
        ref_year = int(ref_year_str)
        period_days = int(period_days_str)
        rel_month = MONTH_MAP[rel_mon_str[:3].title()]
        rel_day = int(rel_day_str)
        rel_year = int(rel_year_str)

        p_end = period_end_date(ref_month, ref_year, period_days)
        rel_date = date(rel_year, rel_month, rel_day)
        lag = (rel_date - p_end).days

        rows.append({
            "reference_period": f"{ref_mon_str}.{ref_year}(First {period_days} days)",
            "period_type": f"{period_days}d",
            "reference_month": f"{ref_year}-{ref_month:02d}",
            "period_end_date": p_end.isoformat(),
            "release_date": rel_date.isoformat(),
            "lag_days": lag,
        })

    df = pd.DataFrame(rows).sort_values("period_end_date").reset_index(drop=True)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved {len(df)} rows -> {OUT_PATH}")

    print("\nLag distribution (days from reference-period end to release):")
    print(df.groupby("period_type")["lag_days"].describe())

    # Sanity check against the 4 hand-verified examples from the Session 3 report.
    checks = [
        ("2020-11", "10d", 17), ("2020-11", "20d", 17),
        ("2020-12", "10d", 15), ("2020-12", "20d", 19),
    ]
    print("\nCross-check against Session 3's own hand-verified examples:")
    for ref_month, ptype, expected_lag in checks:
        row = df[(df["reference_month"] == ref_month) & (df["period_type"] == ptype)]
        if row.empty:
            print(f"  {ref_month} {ptype}: NOT FOUND in parsed data")
        else:
            actual = row.iloc[0]["lag_days"]
            match = "OK" if actual == expected_lag else "MISMATCH"
            print(f"  {ref_month} {ptype}: expected {expected_lag}d, parsed {actual}d [{match}]")


if __name__ == "__main__":
    main()
