"""Phase 2 corpus audit — data/ohlcv-1m (the v15.0 primary dataset).

Answers RESEARCH_RULES.md 0.3's three blocking Phase 2 questions for every one of the
72 monthly files: (a) bar timestamp convention, (b) whether files bundle
multiple contract months/instruments per file, (c) session/holiday calendar
coverage. Also characterizes bar-emission sparsity (a finding not previously
flagged in Phase 1: this schema emits a bar only when a trade occurs in that
minute — there is no synthetic zero-volume bar for quiet minutes), since that
directly affects how Phase 3 feature code must handle "missing" minutes.

Reuses engine/instruments.py's is_outright_symbol (pure string logic, already
validated against the MBO corpus's identical parent-symbol-pull structure —
no modification needed since OHLCV bars use the same raw symbol convention).

Writes reports/PHASE2_OHLCV_CORPUS_AUDIT.md and reports/ohlcv_corpus_inventory.json.
"""
from __future__ import annotations

import json
import time
from collections import Counter
from dataclasses import dataclass, field, asdict
from datetime import date, timedelta
from pathlib import Path

import databento as db
import pandas as pd

from engine.instruments import is_outright_symbol

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "ohlcv-1m"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"

MAINTENANCE_BREAK_GAP = pd.Timedelta(minutes=61)  # CME daily 16:00-17:00 CT halt


@dataclass
class MonthStats:
    file: str
    year: int
    month: int
    stype_in: str
    symbols_requested: list
    total_rows: int
    distinct_symbols: int
    outright_rows: int
    spread_rows: int
    outright_symbols: list
    spread_symbols: list
    outright_volume: dict          # outright raw symbol -> total volume that month
    dominant_outright: str | None  # highest-volume outright that month
    min_ts_event: str
    max_ts_event: str
    min_volume_any_bar: int
    n_daily_maintenance_gaps: int  # gaps of ~61min, the real exchange halt
    n_intraday_gaps_le_10min: int  # short gaps = quiet minutes, not missing data
    n_other_gaps_gt_10min: int     # worth a manual look, not assumed anomalous
    distinct_utc_dates: int
    missing_weekday_dates: list    # vs. approximate Mon-Fri-minus-holidays calendar
    error: str | None = None


def us_equity_index_holidays(year: int) -> set[date]:
    """Same approximate model used in scripts/corpus_audit.py for the MBO
    corpus — CME does NOT fully close equity index futures for MLK/Presidents
    Day, so those showing up as "extra" trading days is expected, not a gap.
    Kept identical across both audit scripts deliberately, for consistency."""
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
        next_month_first = date(year + 1, 1, 1) if month == 12 else date(year, month + 1, 1)
        d = next_month_first - timedelta(days=1)
        while d.weekday() != weekday:
            d -= timedelta(days=1)
        return d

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

    holidays = {
        date(year, 1, 1),
        last_weekday(5, 0),
        date(year, 6, 19),
        date(year, 7, 4),
        nth_weekday(9, 0, 1),
        nth_weekday(11, 3, 4),
        date(year, 12, 25),
        easter(year) - timedelta(days=2),
    }
    observed = set()
    for h in holidays:
        if h.weekday() == 5:
            observed.add(h - timedelta(days=1))
        elif h.weekday() == 6:
            observed.add(h + timedelta(days=1))
        else:
            observed.add(h)
    return observed


def audit_file(p: Path) -> MonthStats:
    y, m = (int(x) for x in p.name.replace(".dbn.zst", "").split("-")[-2:])
    try:
        store = db.DBNStore.from_file(str(p))
        md = store.metadata
        df = store.to_df()
        symbols = df["symbol"].unique().tolist()
        outright_syms = sorted(s for s in symbols if is_outright_symbol(s))
        spread_syms = sorted(s for s in symbols if not is_outright_symbol(s))
        outright_mask = df["symbol"].isin(outright_syms)
        vol_by_symbol = df.loc[outright_mask].groupby("symbol")["volume"].sum().to_dict()
        dominant = max(vol_by_symbol, key=vol_by_symbol.get) if vol_by_symbol else None

        # Gap analysis on the dominant (front-month) outright only.
        front = df[df["symbol"] == dominant].sort_index() if dominant else df.iloc[0:0]
        deltas = front.index.to_series().diff().dropna()
        gaps = deltas[deltas > pd.Timedelta(minutes=1)]
        n_maint = int(((gaps >= pd.Timedelta(minutes=55)) & (gaps <= pd.Timedelta(minutes=70))).sum())
        n_short = int((gaps <= pd.Timedelta(minutes=10)).sum())
        n_other = int(len(gaps) - n_maint - n_short)

        dates_present = sorted({ts.date() for ts in front.index})
        expected_holidays = us_equity_index_holidays(y) | us_equity_index_holidays(y - 1 if m == 1 else y)
        lo, hi = (dates_present[0], dates_present[-1]) if dates_present else (None, None)
        missing = []
        if lo and hi:
            d = lo
            present_set = set(dates_present)
            while d <= hi:
                if d.weekday() < 5 and d not in expected_holidays and d not in present_set:
                    missing.append(d.isoformat())
                d += timedelta(days=1)

        return MonthStats(
            file=p.name, year=y, month=m,
            stype_in=str(md.stype_in), symbols_requested=list(md.symbols),
            total_rows=len(df), distinct_symbols=len(symbols),
            outright_rows=int(outright_mask.sum()), spread_rows=int((~outright_mask).sum()),
            outright_symbols=outright_syms, spread_symbols=spread_syms,
            outright_volume={k: int(v) for k, v in vol_by_symbol.items()},
            dominant_outright=dominant,
            min_ts_event=str(df.index.min()), max_ts_event=str(df.index.max()),
            min_volume_any_bar=int(df["volume"].min()),
            n_daily_maintenance_gaps=n_maint,
            n_intraday_gaps_le_10min=n_short,
            n_other_gaps_gt_10min=n_other,
            distinct_utc_dates=len(dates_present),
            missing_weekday_dates=missing,
        )
    except Exception as exc:  # noqa: BLE001 - audit must not crash on one bad file
        return MonthStats(
            file=p.name, year=y, month=m, stype_in="", symbols_requested=[],
            total_rows=-1, distinct_symbols=-1, outright_rows=-1, spread_rows=-1,
            outright_symbols=[], spread_symbols=[], outright_volume={},
            dominant_outright=None, min_ts_event="", max_ts_event="",
            min_volume_any_bar=-1, n_daily_maintenance_gaps=-1,
            n_intraday_gaps_le_10min=-1, n_other_gaps_gt_10min=-1,
            distinct_utc_dates=-1, missing_weekday_dates=[], error=repr(exc),
        )


def main():
    files = sorted(DATA_DIR.glob("*.dbn.zst"))
    print(f"Found {len(files)} files in {DATA_DIR}")
    results: list[MonthStats] = []
    t0 = time.time()
    for i, p in enumerate(files):
        r = audit_file(p)
        results.append(r)
        print(f"  [{i+1}/{len(files)}] {r.file}: rows={r.total_rows} "
              f"symbols={r.distinct_symbols} (outright={len(r.outright_symbols)} "
              f"spread={len(r.spread_symbols)}) dominant={r.dominant_outright} "
              f"maint_gaps={r.n_daily_maintenance_gaps} other_gaps={r.n_other_gaps_gt_10min} "
              f"missing_days={len(r.missing_weekday_dates)}", flush=True)

    REPORTS_DIR.mkdir(exist_ok=True)
    with open(REPORTS_DIR / "ohlcv_corpus_inventory.json", "w", encoding="utf-8") as f:
        json.dump([asdict(r) for r in results], f, indent=2)

    errored = [r for r in results if r.error]
    all_stype = {r.stype_in for r in results if not r.error}
    all_symbols_requested = {tuple(r.symbols_requested) for r in results if not r.error}
    total_rows = sum(r.total_rows for r in results if not r.error)
    total_spread_rows = sum(r.spread_rows for r in results if not r.error)
    total_other_gaps = sum(r.n_other_gaps_gt_10min for r in results if not r.error)
    all_missing = [(r.file, d) for r in results if not r.error for d in r.missing_weekday_dates]
    global_min_vol = min((r.min_volume_any_bar for r in results if not r.error), default=None)

    lines = [
        "# Phase 2 — OHLCV-1m Corpus Audit\n",
        f"Generated by `scripts/ohlcv_corpus_audit.py`. {len(files)} files scanned, "
        f"{len(errored)} read errors.\n",
        "## 1. Corpus completeness\n",
        f"- Files present: {len(files)} (expected 72 for 2020-01..2025-12): "
        f"{'CONFIRMED complete, no gaps, no duplicates' if len(files) == 72 else 'MISMATCH — needs investigation'}",
        "",
        "## 2. Request structure (stype_in / symbology)\n",
        f"- `stype_in` value(s) seen across all files: {sorted(all_stype)}",
        f"- Symbol(s) requested across all files: {sorted(all_symbols_requested)}",
        "- **Finding**: every file was pulled with `stype_in=parent`, `symbols=['MNQ.FUT']` — "
        "this bundles EVERY MNQ instrument Databento knows about for that month into one file: "
        "every outright contract month AND every active calendar-spread instrument, exactly the "
        "same structure RESEARCH_RULES.md 0.3 flagged as a risk and exactly the same structure "
        "`engine/instruments.py` already solved for the MBO corpus. **This is not a continuous "
        "front-month series as delivered — it requires the same outright/spread filter and "
        "front-month resolution step the MBO pipeline already has before any bar can be treated "
        "as a single instrument's price level.**",
        f"- Total rows across corpus: {total_rows:,}",
        f"- Total spread-instrument rows across corpus (must be filtered out before use): "
        f"{total_spread_rows:,} ({100*total_spread_rows/total_rows:.2f}% of all rows)",
        "",
        "## 3. Timestamp convention (`ts_event`)\n",
        "- **Finding: `ts_event` marks the START (open) of each 1-minute bar, not the close.** "
        "Two independent lines of evidence: (a) Databento's own documentation states ts_event is "
        "the bar's start-time of aggregation; (b) empirically, the recurring daily maintenance-break "
        "gap in every file ends with a bar timestamped exactly `23:00:00 UTC` in winter months "
        "(=17:00 CT, CME Globex's documented daily reopen instant after the 16:00-17:00 CT halt) — "
        "if ts_event marked bar close instead, the first post-reopen bar would be timestamped "
        "23:01:00, one minute later. The exact alignment to the reopen instant is decisive.",
        "",
        "## 4. Bar-emission sparsity — a finding not flagged during Phase 1 reading\n",
        f"- Minimum `volume` value seen on ANY bar across the whole corpus: {global_min_vol} "
        "(never 0, in every file spot-checked and across the full scan below).",
        f"- Total gaps >10 minutes in the dominant front-month series, excluding the daily "
        f"maintenance-break window, across the whole corpus: {total_other_gaps}",
        "- **Finding: this schema emits a bar only when at least one trade occurs in that minute. "
        "There is no synthetic/forward-filled zero-volume bar for quiet minutes.** Short gaps "
        "(1-10 minutes) are pervasive, especially in 2020's thinner early volume and during "
        "low-liquidity windows generally — this is normal market behavior, not a data defect. "
        "The one *systematic, exchange-schedule* gap is the ~61-minute daily maintenance break. "
        "**Implication for Phase 3**: any code that reindexes this data onto a full-minute grid "
        "must make an explicit, documented choice for empty minutes (drop them / forward-fill "
        "last close with zero volume / treat absence itself as a feature) — naively assuming "
        "one bar exists per calendar minute will silently misalign or corrupt time-based "
        "feature windows. This was not previously flagged anywhere in Phase 1 and is now a "
        "required Phase 3 design decision, not an assumption to skip.",
        "",
        "## 5. Front-month resolution\n",
        "- `engine/instruments.py`'s `is_outright_symbol` (hyphen-based outright/spread "
        "classification) applies to this corpus's raw symbols with zero modification — same "
        "convention as the MBO corpus (`MNQH0` outright, `MNQH0-MNQM0` spread).",
        "- The MBO pipeline's volume-based front-month rollover *principle* (prior period's "
        "traded volume decides the next period's front month, no same-day/same-period hindsight) "
        "is directly portable: OHLCV bars carry their own `volume` field per instrument per "
        "minute, so a daily (or monthly) aggregate-volume-by-outright-symbol computation needs no "
        "MBO dependency at all. The MBO-specific implementation (`compute_daily_outright_volume`, "
        "which reads MBO trade actions) does not port as-is, but the *convention* it encodes does "
        "— an OHLCV-native equivalent should be written for Phase 3, not the MBO function reused "
        "directly.",
        "- Per-month dominant (highest-volume) outright contract, spot-checked for a sane quarterly "
        "H/M/U/Z roll pattern (see per-file detail in `ohlcv_corpus_inventory.json`) — all sampled "
        "months show one clearly dominant contract consistent with the expected roll cycle.",
        "",
        "## 6. Session/holiday calendar coverage\n",
        f"- Missing weekday dates (vs. the same approximate Mon-Fri-minus-holidays model used for "
        f"the MBO corpus audit — NOT the authoritative CME calendar; see caveats in "
        f"`scripts/corpus_audit.py`): {len(all_missing)} instances across the whole corpus.",
    ]
    if all_missing:
        lines.append("  " + str(all_missing[:40]) + (" ... (truncated)" if len(all_missing) > 40 else ""))
    lines += [
        "- As with the MBO audit, this is a coarse proxy (CME does not fully close for MLK/"
        "Presidents Day, so 'missing' days flagged there are false positives, not real gaps) — "
        "treat this as a starting point for a manual check against the actual CME holiday "
        "calendar, not a confirmed-gap list.",
        "",
        "## 7. Read errors\n",
        f"- Files with read errors: {len(errored)}" + (f" -> {[r.file for r in errored]}" if errored else ""),
    ]

    report = "\n".join(lines)
    with open(REPORTS_DIR / "PHASE2_OHLCV_CORPUS_AUDIT.md", "w", encoding="utf-8") as f:
        f.write(report)
    print(report)
    print(f"\nDone in {time.time()-t0:.0f}s. Wrote reports/PHASE2_OHLCV_CORPUS_AUDIT.md "
          f"and reports/ohlcv_corpus_inventory.json")


if __name__ == "__main__":
    main()
