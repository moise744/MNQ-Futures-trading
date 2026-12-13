"""Phase 2 corpus audit — enumerate data/mbo, characterize every file.

Run once per corpus change. Writes a machine-readable inventory
(reports/corpus_inventory.json) and a human-readable summary
(reports/PHASE2_CORPUS_AUDIT.md).

Design note: databento-dbn's Python record iteration (~1.1-1.2M
records/sec observed) is faster than DBNStore.to_df() for a pure
count/action-distribution pass, so this script iterates raw records
rather than materializing a DataFrame per file. Full-corpus iteration
over ~355 files is I/O- and CPU-bound at roughly 3-4s/file; this is a
one-time cost per corpus revision, not a per-run cost.
"""
from __future__ import annotations

import json
import sys
import time
from collections import Counter
from dataclasses import dataclass, field, asdict
from datetime import date, timedelta
from pathlib import Path

import databento as db

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"


@dataclass
class FileStats:
    path: str
    date: str
    file_size_bytes: int
    record_count: int
    instrument_count: int
    action_counts: dict = field(default_factory=dict)
    raw_symbols: list = field(default_factory=list)
    error: str | None = None


def parse_date_from_name(p: Path) -> date:
    # glbx-mdp3-mnq-mbo-YYYY-MM-DD.dbn.zst
    stem = p.name.replace(".dbn.zst", "")
    y, m, d = stem.split("-")[-3:]
    return date(int(y), int(m), int(d))


def audit_file(p: Path, full_scan: bool) -> FileStats:
    dt = parse_date_from_name(p)
    size = p.stat().st_size
    try:
        store = db.DBNStore.from_file(str(p))
        raw_symbols = sorted(store.metadata.mappings.keys()) if store.metadata.mappings else []
        if not full_scan:
            return FileStats(
                path=str(p.relative_to(DATA_DIR.parent.parent)),
                date=dt.isoformat(),
                file_size_bytes=size,
                record_count=-1,
                instrument_count=-1,
                raw_symbols=raw_symbols,
            )
        n = 0
        instruments = set()
        actions: Counter = Counter()
        for rec in store:
            n += 1
            instruments.add(rec.instrument_id)
            a = getattr(rec, "action", None)
            if a is not None:
                actions[str(a.value if hasattr(a, "value") else a)] += 1
        return FileStats(
            path=str(p.relative_to(DATA_DIR.parent.parent)),
            date=dt.isoformat(),
            file_size_bytes=size,
            record_count=n,
            instrument_count=len(instruments),
            action_counts=dict(actions),
            raw_symbols=raw_symbols,
        )
    except Exception as exc:  # noqa: BLE001 - corpus audit must not crash on one bad file
        return FileStats(
            path=str(p.relative_to(DATA_DIR.parent.parent)),
            date=dt.isoformat(),
            file_size_bytes=size,
            record_count=-1,
            instrument_count=-1,
            error=repr(exc),
        )


def us_equity_index_holidays(year: int) -> set[date]:
    """CME/US-market full-closure holidays relevant to equity index futures.

    Approximate, US-observed fixed + floating holidays. Does NOT attempt
    to model early-close days (Thanksgiving Fri, Christmas Eve, etc.) —
    those are session-calendar work (0.6), not a gap-detection concern
    here, since the exchange is still open (with an early close) on
    those days and a file should still exist.
    """
    def nth_weekday(month: int, weekday: int, n: int) -> date:
        d = date(year, month, 1)
        count = 0
        while True:
            if d.weekday() == weekday:
                count += 1
                if count == n:
                    return d
            d += timedelta(days=1)

    def last_weekday(month: int, weekday: int) -> date:
        if month == 12:
            next_month_first = date(year + 1, 1, 1)
        else:
            next_month_first = date(year, month + 1, 1)
        d = next_month_first - timedelta(days=1)
        while d.weekday() != weekday:
            d -= timedelta(days=1)
        return d

    holidays = {
        date(year, 1, 1),  # New Year's Day
        nth_weekday(1, 0, 3),  # MLK Day - 3rd Monday Jan
        nth_weekday(2, 0, 3),  # Presidents Day - 3rd Monday Feb
        nth_weekday(5, 0, 1) if False else last_weekday(5, 0),  # Memorial Day - last Monday May
        date(year, 6, 19),  # Juneteenth
        date(year, 7, 4),  # Independence Day
        nth_weekday(9, 0, 1),  # Labor Day - 1st Monday Sep
        nth_weekday(11, 3, 4),  # Thanksgiving - 4th Thursday Nov
        date(year, 12, 25),  # Christmas
    }
    # Good Friday requires Easter computation; CME equity index futures
    # (cash session) are closed. Approximate via Gauss's algorithm.
    def easter(y: int) -> date:
        a = y % 19
        b = y // 100
        c = y % 100
        d_ = b // 4
        e = b % 4
        f = (b + 8) // 25
        g = (b - f + 1) // 3
        h = (19 * a + b - d_ - g + 15) % 30
        i = c // 4
        k = c % 4
        l = (32 + 2 * e + 2 * i - h - k) % 7
        m = (a + 11 * h + 22 * l) // 451
        month = (h + l - 7 * m + 114) // 31
        day = ((h + l - 7 * m + 114) % 31) + 1
        return date(y, month, day)

    good_friday = easter(year) - timedelta(days=2)
    holidays.add(good_friday)
    # weekend-observed shifts (if fixed holiday falls on Sat/Sun)
    observed = set()
    for h in holidays:
        if h.weekday() == 5:
            observed.add(h - timedelta(days=1))
        elif h.weekday() == 6:
            observed.add(h + timedelta(days=1))
        else:
            observed.add(h)
    return observed


def expected_trading_days(start: date, end: date) -> set[date]:
    holidays = us_equity_index_holidays(start.year) | us_equity_index_holidays(end.year)
    days = set()
    d = start
    while d <= end:
        if d.weekday() < 5 and d not in holidays:
            days.add(d)
        d += timedelta(days=1)
    return days


def main():
    full_scan = "--full" in sys.argv
    files = sorted(DATA_DIR.glob("*.dbn.zst"))
    print(f"Found {len(files)} files in {DATA_DIR}. full_scan={full_scan}")

    results: list[FileStats] = []
    t0 = time.time()
    for i, p in enumerate(files):
        fs = audit_file(p, full_scan=full_scan)
        results.append(fs)
        if full_scan and (i + 1) % 20 == 0:
            elapsed = time.time() - t0
            print(f"  [{i+1}/{len(files)}] {fs.date} records={fs.record_count} "
                  f"elapsed={elapsed:.0f}s eta={elapsed/(i+1)*(len(files)-i-1):.0f}s",
                  flush=True)

    REPORTS_DIR.mkdir(exist_ok=True)
    with open(REPORTS_DIR / "corpus_inventory.json", "w", encoding="utf-8") as f:
        json.dump([asdict(r) for r in results], f, indent=2)

    by_year: dict[int, list[FileStats]] = {}
    for r in results:
        y = int(r.date[:4])
        by_year.setdefault(y, []).append(r)

    lines = ["# Phase 2 — Corpus Inventory\n",
             f"Generated by `scripts/corpus_audit.py` ({'full scan' if full_scan else 'metadata-only pass'}).\n"]

    for year in sorted(by_year):
        yrs = by_year[year]
        dates = sorted(date.fromisoformat(r.date) for r in yrs)
        lo, hi = dates[0], dates[-1]
        expected = expected_trading_days(lo, hi)
        present = set(dates)
        missing = sorted(expected - present)
        extra_all = sorted(present - expected)
        # MNQ's own calendar opens Sunday 17:00 CT, unlike the cash-equity
        # Mon-Fri calendar this approximation uses -- so Sunday files are
        # expected and NOT anomalies. Only flag non-Sunday extras as real
        # mismatches needing a manual check against the actual CME calendar
        # (this crude holiday model uses MLK/Presidents Day, which CME does
        # NOT fully close for -- so Tuesdays after those "holidays" showing
        # up as extra would actually be correct too; this is a coarse proxy,
        # not the authoritative 0.6 session-calendar audit).
        sunday_extras = sorted(d for d in extra_all if d.weekday() == 6)
        other_extras = sorted(d for d in extra_all if d.weekday() != 6)
        total_bytes = sum(r.file_size_bytes for r in yrs)
        lines.append(f"## {year}\n")
        lines.append(f"- Files present: {len(yrs)}")
        lines.append(f"- Date range: {lo} to {hi}")
        lines.append(f"- Expected Mon-Fri US-market trading days in range (approx. calendar, NOT the CME futures calendar): {len(expected)}")
        lines.append(f"- Missing vs. approx. Mon-Fri calendar: {len(missing)} -> {[d.isoformat() for d in missing]}")
        lines.append(f"- Sunday session-open files present (expected under the actual Sun 17:00 CT-Fri 16:00 CT futures calendar, "
                      f"NOT anomalies): {len(sunday_extras)}")
        lines.append(f"- Other non-Mon-Fri-calendar extras (approximate holiday model mismatch -- e.g. MLK/Presidents Day, which "
                      f"CME does not fully close for -- needs manual check against the real CME holiday calendar, not a confirmed gap): "
                      f"{len(other_extras)} -> {[d.isoformat() for d in other_extras]}")
        lines.append(f"- Total size: {total_bytes/1e9:.2f} GB")
        if full_scan:
            total_records = sum(r.record_count for r in yrs if r.record_count >= 0)
            errored = [r.date for r in yrs if r.error]
            lines.append(f"- Total MBO records: {total_records:,}")
            lines.append(f"- Files with read errors: {len(errored)} -> {errored}")
            agg_actions: Counter = Counter()
            for r in yrs:
                agg_actions.update(r.action_counts)
            lines.append(f"- Aggregate action distribution: {dict(agg_actions)}")
        # instrument/raw_symbol coverage (contract months + spreads present)
        all_symbols = set()
        for r in yrs:
            all_symbols.update(r.raw_symbols)
        lines.append(f"- Distinct raw symbols seen across the year (outrights + calendar spreads): "
                      f"{len(all_symbols)}")
        lines.append(f"  `{sorted(all_symbols)}`")
        lines.append("")

    # 2026 contiguity check specifically (drives the Phase 2 split design, RESEARCH_RULES.md 0.20)
    if 2026 in by_year:
        months_2026 = sorted({date.fromisoformat(r.date).month for r in by_year[2026]})
        contiguous = months_2026 == list(range(months_2026[0], months_2026[0] + len(months_2026)))
        lines.append("## 2026 contiguity determination (drives split design per RESEARCH_RULES.md 0.20)\n")
        lines.append(f"- Months present: {months_2026}")
        lines.append(f"- Contiguous: {contiguous}")
        lines.append("")

    report = "\n".join(lines)
    with open(REPORTS_DIR / "PHASE2_CORPUS_AUDIT.md", "w", encoding="utf-8") as f:
        f.write(report)
    print(report)
    print(f"\nDone in {time.time()-t0:.0f}s. Wrote reports/PHASE2_CORPUS_AUDIT.md and reports/corpus_inventory.json")


if __name__ == "__main__":
    main()
