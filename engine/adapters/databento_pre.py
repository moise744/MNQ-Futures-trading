"""adapter_databento_pre (RESEARCH_RULES.md 0.18, 0.20).

The only module allowed to touch a raw Databento record from the
pre-2026-08-08-normalization historical corpus (`data/mbo/*.dbn.zst`).
Converts Databento MBOMsg records into `engine.canonical.CanonicalEvent`
objects.

Event-boundary derivation: this vendor marks the last record of an
atomic book-update group with the F_LAST flag bit. A run of consecutive
records is one canonical event, terminated by (and including) the first
record with F_LAST set. This was verified empirically against the owned
corpus, not assumed from documentation alone: roughly 92% of records
carry F_LAST alone (single-record events); the remainder are multi-record
groups such as an aggressor sweep, where a TRADE record (F_LAST unset)
is immediately followed by one or more FILL/CANCEL records ending in the
record that finally carries F_LAST.

Action semantics also verified empirically against this corpus (not
assumed):
- ADD: a new resting order, appended to the back of its price level's
  queue.
- CANCEL: reduces the order's size by the record's `size`; removes the
  order once its remaining size reaches zero. (The owned-corpus sample
  used for verification only exhibited full cancels, but partial cancels
  are within Databento's documented MBO semantics and are handled the
  same way here -- the book builder decrements rather than assumes
  removal.)
- MODIFY: changes price and/or size. Per exchange price-time priority,
  a price change or a size *increase* loses queue priority (re-queued at
  the back of the new price level); a size-only *decrease* at the same
  price keeps priority in place. This adapter passes both old and new
  state through as a single mutation; priority handling is a book-builder
  concern (RESEARCH_RULES.md 0.15), not an adapter concern.
- FILL: reduces the order's size by the record's `size` (the executed
  quantity against that specific resting order). A FILL that exhausts an
  order is typically followed by a separate CANCEL record for the same
  order_id in the same event group -- both are passed through unmodified;
  the book builder applies them in the order they arrive.
- TRADE: a tape/print record. Verified to *not* itself remove or resize
  book liquidity (that happens via the paired FILL/CANCEL records in the
  same event) -- it exists for aggressor-side/trade-tape reconstruction.
  The book builder treats it as informational, not a book mutation.
- CLEAR: unconditional reset of one instrument's book (RESEARCH_RULES.md 0.15).
  Verified to appear at the start of each file, once per instrument
  present that day, immediately before the opening snapshot.

Downstream code (book builder, queue tracker, features, decisions) must
never import `databento` or `databento_dbn` directly -- this module is
the sole permitted boundary for this vendor (0.18's central rule).
"""
from __future__ import annotations

from pathlib import Path
from typing import Iterator

import databento as db
import databento_dbn as dbn

from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation

SOURCE_VENDOR = "databento_pre"

_ACTION_MAP = {
    dbn.Action.ADD: CanonicalAction.ADD,
    dbn.Action.CANCEL: CanonicalAction.CANCEL,
    dbn.Action.MODIFY: CanonicalAction.MODIFY,
    dbn.Action.TRADE: CanonicalAction.TRADE,
    dbn.Action.FILL: CanonicalAction.FILL,
    dbn.Action.CLEAR: CanonicalAction.CLEAR,
}

_SIDE_MAP = {
    dbn.Side.BID: CanonicalSide.BID,
    dbn.Side.ASK: CanonicalSide.ASK,
    dbn.Side.NONE: CanonicalSide.NONE,
}

_UNDEF_PRICE = dbn.UNDEF_PRICE
_UNDEF_SIZE = dbn.UNDEF_ORDER_SIZE
_PRICE_SCALE = dbn.FIXED_PRICE_SCALE


def _to_mutation(rec: "dbn.MBOMsg") -> Mutation:
    action = _ACTION_MAP.get(rec.action, CanonicalAction.UNKNOWN)
    side = _SIDE_MAP.get(rec.side, CanonicalSide.UNKNOWN)
    price = None if rec.price == _UNDEF_PRICE else rec.price / _PRICE_SCALE
    size = None if rec.size == _UNDEF_SIZE else int(rec.size)
    raw_action_code = rec.action.value if hasattr(rec.action, "value") else str(rec.action)
    return Mutation(
        action=action,
        side=side,
        price=price,
        size=size,
        order_id=int(rec.order_id),
        instrument_id=int(rec.instrument_id),
        channel_id=int(rec.channel_id),
        ts_event=int(rec.ts_event),
        sequence=int(rec.sequence),
        source_vendor=SOURCE_VENDOR,
        raw_action=str(raw_action_code),
        raw_flags=int(rec.flags),
        is_snapshot=bool(rec.flags & dbn.F_SNAPSHOT),
    )


def instrument_id_to_raw_symbol(path: str | Path) -> dict[int, str]:
    """instrument_id -> raw vendor symbol (e.g. 8204 -> "MNQM0", or
    9161 -> "MNQH0-MNQM0" for a calendar spread), read from this file's
    symbol-mapping metadata.

    This is metadata access, not record iteration, but it is still raw
    vendor structure (`DBNStore.metadata.mappings` is a
    `{raw_symbol: [{"symbol": "<instrument_id>", ...}, ...]}` dict, a
    Databento-specific shape) -- so it lives here, behind the adapter
    boundary, rather than in `engine.instruments`, which only ever sees
    the resulting vendor-agnostic `{instrument_id: raw_symbol}` mapping.
    """
    store = db.DBNStore.from_file(str(path))
    result: dict[int, str] = {}
    for raw_symbol, intervals in store.metadata.mappings.items():
        for interval in intervals:
            result[int(interval["symbol"])] = raw_symbol
    return result


def compute_trade_volume_by_instrument(path: str | Path) -> dict[int, int]:
    """Total TRADE size per instrument_id for one day, iterating raw
    records directly rather than through `iter_canonical_events`.

    This is a deliberate, documented exception to "always go through the
    canonical event pipeline": constructing a full `Mutation` (and doing
    F_LAST event-grouping) for every one of a day's ~3-19 million records
    just to sum the ~2% that are TRADE records measured ~7-12x slower in
    practice (see `reports/PHASE2_FRONT_MONTH_RESOLVER.md`) than a direct
    scan. The result -- a plain `{instrument_id: int}` volume total -- is
    already vendor-agnostic and carries no vendor-specific structure, so
    nothing downstream needs to know this path was taken. Book-building
    and any per-event feature work must still go through
    `iter_canonical_events`; this function exists only for aggregate
    volume statistics (e.g. front-month resolution, RESEARCH_RULES.md's
    real-time-knowable roll rule) where event boundaries are irrelevant.
    """
    store = db.DBNStore.from_file(str(path))
    volumes: dict[int, int] = {}
    for rec in store:
        if not isinstance(rec, dbn.MBOMsg):
            continue
        if rec.action == dbn.Action.TRADE and rec.size != _UNDEF_SIZE:
            volumes[rec.instrument_id] = volumes.get(rec.instrument_id, 0) + int(rec.size)
    return volumes


def extract_trade_tape(path: str | Path, instrument_ids: set[int] | None = None) -> list[tuple[int, int, float, int]]:
    """One day's TRADE records as (ts_event, instrument_id, price, size)
    tuples, in file order, optionally filtered to a set of instrument_ids.

    Same documented exception as `compute_trade_volume_by_instrument` above:
    building volume/dollar bars from a trade tape needs neither book state
    nor F_LAST event-grouping, so a direct record scan is used rather than
    `iter_canonical_events` (RESEARCH_RULES.md 0.3's Tension #1 bounded test --
    `reports/PHASE2_TENSION1_BAR_CONSTRUCTION.md` -- is the first consumer).
    """
    store = db.DBNStore.from_file(str(path))
    trades: list[tuple[int, int, float, int]] = []
    for rec in store:
        if not isinstance(rec, dbn.MBOMsg):
            continue
        if rec.action != dbn.Action.TRADE or rec.size == _UNDEF_SIZE or rec.price == _UNDEF_PRICE:
            continue
        if instrument_ids is not None and rec.instrument_id not in instrument_ids:
            continue
        trades.append((int(rec.ts_event), int(rec.instrument_id), rec.price / _PRICE_SCALE, int(rec.size)))
    return trades


def extract_signed_trade_tape(path: str | Path, instrument_ids: set[int] | None = None) -> list[tuple[int, int, float, int, int]]:
    """(ts_event, instrument_id, price, size, signed_size) per TRADE record,
    via the same fast direct-scan exception as `extract_trade_tape` /
    `compute_trade_volume_by_instrument` above -- event-boundary derivation
    and full `Mutation` construction are irrelevant for trade-tape work, and
    doing them anyway is the documented ~7-12x slowdown this module already
    avoids for volume/tape extraction.

    Added 2026-09-24 for the MBO Information & Microstructure Edge
    Discovery track (owner directive): a `to_df()`-then-filter approach
    (used by the first hypothesis screen in that track,
    `scripts/mbo_absorption_pressure_response_evidence_gathering.py`) is
    correct but slow (45-200s/day observed), because it materializes every
    book-update record into a DataFrame just to keep the ~2% that are
    trades. This applies the same direct-scan shortcut to also capture the
    aggressor sign, rather than adding a second, slower pass.

    `signed_size` applies this project's own already-verified aggressor
    convention (documented in `engine/features/order_flow.py` and
    `reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md`) directly at scan time,
    computed from the enum comparison rather than round-tripped through a
    string/DataFrame representation downstream: a TRADE record's own `side`
    names the RESTING side that was hit, so the aggressor is the opposite
    side -- side==ASK (the ask was lifted) -> aggressive BUY (+size);
    side==BID (the bid was hit) -> aggressive SELL (-size); side==NONE -> 0
    (no aggressor information, e.g. an auction print).
    """
    store = db.DBNStore.from_file(str(path))
    trades: list[tuple[int, int, float, int, int]] = []
    for rec in store:
        if not isinstance(rec, dbn.MBOMsg):
            continue
        if rec.action != dbn.Action.TRADE or rec.size == _UNDEF_SIZE or rec.price == _UNDEF_PRICE:
            continue
        if instrument_ids is not None and rec.instrument_id not in instrument_ids:
            continue
        if rec.side == dbn.Side.ASK:
            signed = int(rec.size)
        elif rec.side == dbn.Side.BID:
            signed = -int(rec.size)
        else:
            signed = 0
        trades.append((int(rec.ts_event), int(rec.instrument_id), rec.price / _PRICE_SCALE, int(rec.size), signed))
    return trades


def iter_canonical_events(path: str | Path) -> Iterator[CanonicalEvent]:
    """Stream one day's MBO file as complete canonical events, in the
    order they arrive in the file (forward-only, RESEARCH_RULES.md 0.13)."""
    store = db.DBNStore.from_file(str(path))
    pending: list[Mutation] = []
    for rec in store:
        # Non-MBO records are non-mutating and are stripped here (0.18).
        # This file's schema is `mbo`, so in practice every record is an
        # MBOMsg; this guard exists so a future mixed-schema or live
        # stream can reuse this function safely.
        if not isinstance(rec, dbn.MBOMsg):
            continue
        mutation = _to_mutation(rec)
        pending.append(mutation)
        if rec.flags & dbn.F_LAST:
            yield CanonicalEvent(
                mutations=tuple(pending),
                ts_event=mutation.ts_event,
                is_complete=True,
                source_vendor=SOURCE_VENDOR,
                first_sequence=pending[0].sequence,
                last_sequence=mutation.sequence,
            )
            pending = []
    if pending:
        # The stream ended mid-event (no F_LAST-terminated close). On a
        # healthy historical file this should never happen; tests assert
        # it doesn't. Surfaced as an incomplete event rather than silently
        # dropped, so a caller can decide (RESEARCH_RULES.md 0.15: integrity
        # violations must be visible, never silent).
        yield CanonicalEvent(
            mutations=tuple(pending),
            ts_event=pending[-1].ts_event,
            is_complete=False,
            source_vendor=SOURCE_VENDOR,
            first_sequence=pending[0].sequence,
            last_sequence=pending[-1].sequence,
        )
