"""Instrument classification and front-month resolution.

Two related but distinct problems, both flagged as open gaps in project
history:

1. **Outright vs. calendar-spread classification.** The owned corpus
   requests the parent symbol "MNQ.FUT" (stype_in=Parent), which pulls in
   every MNQ instrument Databento knows about for that day -- outright
   contracts (raw symbols like "MNQH0") *and* calendar-spread instruments
   (raw symbols like "MNQH0-MNQU0"). A spread instrument's price is a
   differential between two contract months, not an index level -- see
   `reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md` and the adapter tests for
   the concrete evidence this actually matters (spread prices as low as
   14.7 index points showing up alongside outright prices near 8800).
   Anything that treats price as an absolute level must filter to
   outrights first. The rule is purely syntactic and doesn't need a data
   scan: an outright raw symbol has no hyphen, a spread has exactly one.

2. **Front-month resolution.** Which single outright contract is "the"
   tradable front month at a given point in time. This must be knowable
   in *real time* -- RESEARCH_RULES.md flags "front-month resolver still same-day
   hindsight" as a standing gap that must be fixed before Phase 9/10. The
   rule implemented here decides each trading day's front month using
   only the *prior* day's aggregate traded volume per outright instrument
   -- information available before that day's session starts, so it
   introduces no lookahead. This is the standard "volume rollover"
   convention used across the futures data industry, not a bespoke
   invention.

Neither function here reads a raw vendor record directly -- they operate
on `engine.canonical` mutations/events (front-month resolution) or on the
symbol-mapping metadata already surfaced through
`databento.DBNStore.metadata` (classification), which is exposed via a
thin wrapper in `engine/adapters/databento_pre.py` rather than importing
`databento` here.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path

from engine.adapters.databento_pre import (
    compute_trade_volume_by_instrument,
    instrument_id_to_raw_symbol,
)


def is_outright_symbol(raw_symbol: str) -> bool:
    """An outright contract symbol has no hyphen (e.g. "MNQH0"); a
    calendar-spread instrument has exactly one (e.g. "MNQH0-MNQU0")."""
    return "-" not in raw_symbol


def classify_instruments(path: str | Path) -> dict[int, str]:
    """instrument_id -> "outright" | "spread" for every instrument present
    in one day's file, derived from its symbol mapping metadata."""
    mapping = instrument_id_to_raw_symbol(path)
    return {
        iid: ("outright" if is_outright_symbol(sym) else "spread")
        for iid, sym in mapping.items()
    }


@dataclass(frozen=True)
class DailyOutrightVolume:
    date: str
    volumes: dict[int, int]          # outright instrument_id -> total TRADE size that day
    raw_symbols: dict[int, str]      # instrument_id -> raw symbol, for readability


def compute_daily_outright_volume(path: str | Path) -> DailyOutrightVolume:
    """Total traded size per *outright* instrument for one day. This is
    the input to front-month resolution -- it is deliberately NOT used to
    decide that same day's front month (that would be same-day
    hindsight); it becomes the *next* trading day's input instead. See
    `resolve_front_month_schedule`.
    """
    raw_symbols = instrument_id_to_raw_symbol(path)
    outright_ids = {iid for iid, sym in raw_symbols.items() if is_outright_symbol(sym)}
    all_volumes = compute_trade_volume_by_instrument(path)
    volumes = {iid: all_volumes.get(iid, 0) for iid in outright_ids}
    date = Path(path).name.replace(".dbn.zst", "").split("-")[-3:]
    date_str = "-".join(date)
    return DailyOutrightVolume(date=date_str, volumes=volumes, raw_symbols=raw_symbols)


@dataclass(frozen=True)
class DailyOutrightVolumeOHLCV:
    date: str
    volumes: dict[str, int]  # outright RAW SYMBOL (not instrument_id) -> total bar volume that day


def compute_daily_outright_volume_ohlcv(df) -> list[DailyOutrightVolumeOHLCV]:
    """Daily aggregate volume per outright symbol from an OHLCV-1m DataFrame
    (as returned by ``databento.DBNStore.to_df()`` for a ``stype_in=parent``
    pull -- confirmed the actual request shape of every file in
    ``data/ohlcv-1m`` by ``scripts/ohlcv_corpus_audit.py``; see
    ``reports/PHASE2_OHLCV_CORPUS_AUDIT.md`` Section 2).

    Unlike the MBO front-month machinery above, this needs no adapter layer:
    OHLCV bars already carry a ``volume`` field per instrument per minute, so
    aggregating to a daily total per outright symbol is a plain groupby, not
    an MBO-trade-action scan. Keyed by raw symbol (e.g. "MNQH0"), not
    instrument_id, since a single raw symbol can map to different
    instrument_ids across different monthly files/pulls -- the schedule this
    feeds should resolve to a symbol identity, not a pull-specific integer id.
    """
    outright = df[df["symbol"].map(is_outright_symbol)]
    daily = outright.groupby([outright.index.date, "symbol"])["volume"].sum()
    result = []
    for d in sorted(daily.index.get_level_values(0).unique()):
        result.append(DailyOutrightVolumeOHLCV(date=d.isoformat(), volumes=daily.loc[d].to_dict()))
    return result


def resolve_front_month_schedule_ohlcv(
    daily_volumes: list[DailyOutrightVolumeOHLCV],
    max_gap_days: int = 5,
) -> dict[str, str | None]:
    """OHLCV-native counterpart to ``resolve_front_month_schedule`` below --
    identical non-lookahead convention (each day's front month is decided
    from the *prior* day's aggregate volume only, never same-day), same
    block-bootstrap guard for a gap in supplied days. Returns a raw symbol
    (e.g. "MNQH0"), not an instrument_id, per
    ``compute_daily_outright_volume_ohlcv``'s docstring. The owned OHLCV
    corpus is verified fully contiguous month-to-month (``PHASE2_OHLCV_
    CORPUS_AUDIT.md``), so ``max_gap_days`` should only ever trigger on the
    very first supplied day in practice; the guard is kept for robustness
    and to stay consistent with the MBO implementation's documented
    behavior rather than assuming contiguity silently.
    """
    schedule: dict[str, str | None] = {}
    prior: DailyOutrightVolumeOHLCV | None = None
    for day in daily_volumes:
        is_new_block = prior is None or (
            date.fromisoformat(day.date) - date.fromisoformat(prior.date)
        ).days > max_gap_days
        source = day if is_new_block else prior
        front = max(source.volumes, key=lambda sym: source.volumes[sym]) if source.volumes else None
        schedule[day.date] = front
        prior = day
    return schedule


def resolve_front_month_schedule(
    daily_volumes: list[DailyOutrightVolume],
    max_gap_days: int = 5,
) -> dict[str, int | None]:
    """Given daily outright volumes in chronological order, assign each
    day's front-month instrument_id using only the *prior* day's volumes
    (real-time-knowable -- no same-day hindsight, RESEARCH_RULES.md's standing
    requirement).

    Bootstrap exception, and why it's not just a first-day special case:
    the owned corpus is not one contiguous stretch of days -- it is
    full-year 2020 plus five 2026 months, with a ~5-year gap between them
    (RESEARCH_RULES.md 0.20). A day whose gap since the *previous supplied day*
    exceeds `max_gap_days` (default 5, generously covering a long
    weekend/holiday run) is treated as the start of a new block and
    bootstraps from *its own* same-day volume, exactly like the very
    first day in the whole list. This was found as a real bug by running
    this function over the full corpus: without it, 2026-01-02 silently
    inherited whatever 2020-12-31 happened to resolve to (a
    ~1800-day-stale, meaningless "prior day"), corrupting one schedule
    entry. Every other day still uses strictly the immediately preceding
    supplied day, so no same-day hindsight is introduced anywhere except
    at a genuine block start.
    """
    schedule: dict[str, int | None] = {}
    prior: DailyOutrightVolume | None = None
    for day in daily_volumes:
        is_new_block = prior is None or (
            date.fromisoformat(day.date) - date.fromisoformat(prior.date)
        ).days > max_gap_days
        source = day if is_new_block else prior
        if source.volumes:
            front = max(source.volumes, key=lambda iid: source.volumes[iid])
        else:
            front = None
        schedule[day.date] = front
        prior = day
    return schedule
