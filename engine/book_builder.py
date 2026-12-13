"""Order book reconstruction from canonical events (RESEARCH_RULES.md 0.15).

Consumes `engine.canonical.CanonicalEvent` objects only -- never a raw
vendor record. Queue-position tracking is part of reconstruction here,
not a bolt-on (0.15): each price level is an insertion-ordered mapping of
order_id -> remaining size, so an order's index in that mapping *is* its
FIFO queue position, updated as a natural consequence of applying every
mutation rather than as a separate pass.

Action semantics implemented here (verified empirically against the
owned corpus -- see `engine/adapters/databento_pre.py`'s docstring for
the evidence):

- ADD: new order, appended to the back of its level's queue.
- CANCEL: decrements the order's resting size by the mutation's size;
  removes the order once its size reaches zero or below. Handles both a
  full cancel (decrement equals the full resting size) and a genuine
  partial cancel (decrement less than the resting size, order remains
  queued at its *existing* position -- a size decrease never loses
  priority).
- MODIFY: a price change or a size *increase* loses queue priority (the
  order is removed and re-added at the back of the new price/side queue,
  exactly like a fresh ADD); a size-only *decrease* at the same price
  updates the resting size in place, preserving queue position (this
  falls out naturally from using an insertion-ordered mapping and
  updating the existing key's value without touching key order).
- FILL: decrements the order's resting size by the executed amount,
  floored at zero, and does *not* remove the order -- the corpus shows a
  FILL that exhausts an order is followed by an explicit CANCEL record
  for the same order_id in the same event, and that CANCEL is what
  performs the removal (see the adapter's docstring for the traced
  example). This keeps FILL and CANCEL each doing exactly what their
  own record says, rather than the book builder guessing removal from a
  FILL alone.
- TRADE: no book mutation. It is a tape/print record; the resting side
  of the match is represented by the paired FILL/CANCEL records in the
  same event, which is what actually changes book state.
- CLEAR: unconditional wipe of one instrument's book (both sides, all
  orders), regardless of current state.
- UNKNOWN action: logged and skipped, never crashes (RESEARCH_RULES.md 0.18's
  open-enumeration rule) -- but skipping an action that was actually a
  mutation would silently corrupt the book, so this also increments a
  visible counter callers can check.

Continuous invariants enforced (RESEARCH_RULES.md 0.15): non-negative resting
sizes; a crossed book (best bid >= best ask) is tracked as a statistic
rather than raised inline, since a momentary cross is a known, real
corpus phenomenon (this file's own opening snapshot, and the 2020-03-13
stress day flagged in project history) and is not automatically a
correctness bug; monotonic sequence numbers *per (channel_id,
instrument_id)*, not per channel_id alone -- verified empirically that
this corpus multiplexes multiple instruments onto one channel_id, each
with its own independent sequence counter, and that a CLEAR record marks
the point an instrument's counter (re)starts, sometimes deep into a file
after another instrument on the same channel has already reached
sequence numbers in the tens of millions. The monotonicity check
therefore resets its tracked baseline for an instrument whenever that
instrument's CLEAR is processed, rather than treating the restart as
corruption. Separately, sequence numbers *within* a snapshot batch
(`Mutation.is_snapshot`) are also not guaranteed monotonic -- a snapshot
is a state dump ordered by book structure, not by original arrival order
-- so snapshot mutations are exempt from the check entirely and don't
perturb the live-stream baseline; no cancel/modify/fill referencing an unknown order_id
(raised as `BookIntegrityError`, matching RESEARCH_RULES.md 0.17's "on any
integrity violation the engine flattens... and stands down" -- raising
here is the hook point for that future behavior, not a replacement for
it).

Also observed empirically and worth flagging for anyone extending this
module: the very first canonical event of a day's file is often large,
bundling one instrument's CLEAR together with a run of early snapshot/
activity records under a single F_LAST-terminated group -- this is the
vendor's own event-boundary convention (0.18 says adapters must derive
completion from it, and downstream code must not second-guess it), not
an adapter bug. Do not assume one CLEAR == one single-mutation event.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation


class BookIntegrityError(Exception):
    """Raised on a continuous-invariant violation (RESEARCH_RULES.md 0.15)."""


@dataclass
class PriceLevel:
    # order_id -> resting size, insertion-ordered => index == queue position
    orders: dict[int, int] = field(default_factory=dict)

    @property
    def total_size(self) -> int:
        return sum(self.orders.values())

    def queue_position(self, order_id: int) -> int:
        """FIFO position among orders with strictly positive resting size.

        A FILLed-to-zero order is left in `orders` (not removed) until its
        paired CANCEL record formally removes it (RESEARCH_RULES.md 0.15's FILL
        semantics, verified empirically -- see `fill()`'s docstring
        elsewhere in this module). That zero-size entry is no longer
        actually resting and must not count as "ahead" of the next order
        for queue-position purposes, or a multi-order sweep at one price
        level would show every order after the first as artificially
        pushed back by already-consumed ghosts. Verified against real
        corpus data: this was a genuine bug, not a hypothetical one --
        see `reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md`.
        """
        position = 0
        for oid, size in self.orders.items():
            if oid == order_id:
                return position
            if size > 0:
                position += 1
        raise KeyError(order_id)

    def size_ahead(self, order_id: int) -> int:
        ahead = 0
        for oid, size in self.orders.items():
            if oid == order_id:
                return ahead
            ahead += size
        raise KeyError(order_id)


@dataclass
class InstrumentBook:
    """Best-bid/best-ask are maintained incrementally (`_best_bid`,
    `_best_ask`), not recomputed from `max(bids)`/`min(asks)` on every
    call. Measured to matter in practice: `is_crossed()` (called from
    `BookBuilder.apply_mutation` on *every* mutation, not just top-of-book
    changes) was previously O(populated price levels) per call via
    `best_bid()`/`best_ask()`, and on a deep 2026-corpus book this showed
    up as a genuine, order-of-magnitude per-event slowdown relative to
    2020 data (see project memory / `reports/PHASE3_REGIME_ESTIMATORS.md`'s
    discussion of the 2026-01-02 timing anomaly). The cache is updated in
    O(1) on every `add()` (compare against the current best) and only
    falls back to an O(remaining levels) recompute in the one case that
    actually requires it: the current best level being fully exhausted,
    which is far rarer than "every mutation."
    """

    instrument_id: int
    bids: dict[float, PriceLevel] = field(default_factory=dict)
    asks: dict[float, PriceLevel] = field(default_factory=dict)
    # order_id -> (side, price), for O(1) cancel/modify/fill lookup
    order_index: dict[int, tuple[CanonicalSide, float]] = field(default_factory=dict)
    _best_bid: float | None = field(default=None, repr=False)
    _best_ask: float | None = field(default=None, repr=False)

    def _levels(self, side: CanonicalSide) -> dict[float, PriceLevel]:
        if side == CanonicalSide.BID:
            return self.bids
        if side == CanonicalSide.ASK:
            return self.asks
        raise BookIntegrityError(f"mutation with non-BID/ASK side on a resting-order action: {side}")

    def best_bid(self) -> float | None:
        return self._best_bid

    def best_ask(self) -> float | None:
        return self._best_ask

    def is_crossed(self) -> bool:
        bb, ba = self._best_bid, self._best_ask
        return bb is not None and ba is not None and bb >= ba

    def clear(self) -> None:
        self.bids.clear()
        self.asks.clear()
        self.order_index.clear()
        self._best_bid = None
        self._best_ask = None

    def add(self, order_id: int, side: CanonicalSide, price: float, size: int) -> None:
        levels = self._levels(side)
        level = levels.setdefault(price, PriceLevel())
        level.orders[order_id] = size
        self.order_index[order_id] = (side, price)
        if side == CanonicalSide.BID:
            if self._best_bid is None or price > self._best_bid:
                self._best_bid = price
        else:
            if self._best_ask is None or price < self._best_ask:
                self._best_ask = price

    def _require_known(self, order_id: int, action: str) -> tuple[CanonicalSide, float]:
        loc = self.order_index.get(order_id)
        if loc is None:
            raise BookIntegrityError(
                f"{action} references unknown order_id={order_id} on instrument={self.instrument_id}"
            )
        return loc

    def _remove_price_level(self, side: CanonicalSide, price: float, levels: dict[float, PriceLevel]) -> None:
        """Delete an exhausted price level and, if it was the cached best
        for its side, recompute the new best from the remaining levels
        (the only case where an O(n) scan is actually needed)."""
        del levels[price]
        if side == CanonicalSide.BID and price == self._best_bid:
            self._best_bid = max(self.bids) if self.bids else None
        elif side == CanonicalSide.ASK and price == self._best_ask:
            self._best_ask = min(self.asks) if self.asks else None

    def cancel(self, order_id: int, size: int) -> None:
        side, price = self._require_known(order_id, "CANCEL")
        levels = self._levels(side)
        level = levels[price]
        remaining = level.orders[order_id] - size
        if remaining <= 0:
            del level.orders[order_id]
            del self.order_index[order_id]
            if not level.orders:
                self._remove_price_level(side, price, levels)
        else:
            level.orders[order_id] = remaining

    def fill(self, order_id: int, size: int) -> None:
        side, price = self._require_known(order_id, "FILL")
        level = self._levels(side)[price]
        level.orders[order_id] = max(0, level.orders[order_id] - size)

    def modify(self, order_id: int, new_side: CanonicalSide, new_price: float, new_size: int) -> None:
        old_side, old_price = self._require_known(order_id, "MODIFY")
        old_level = self._levels(old_side)[old_price]
        old_size = old_level.orders[order_id]
        loses_priority = (new_side != old_side) or (new_price != old_price) or (new_size > old_size)
        if not loses_priority:
            old_level.orders[order_id] = new_size
            return
        # remove from old position, re-add at the back of the new one
        del old_level.orders[order_id]
        if not old_level.orders:
            self._remove_price_level(old_side, old_price, self._levels(old_side))
        del self.order_index[order_id]
        self.add(order_id, new_side, new_price, new_size)


@dataclass
class IntegrityViolation:
    """One recorded invariant violation, kept only when `BookBuilder` is
    run in non-strict mode (see below) -- the shape RESEARCH_RULES.md 0.15 asks
    the corpus-wide reconstruction validation pass to report ("invariant
    violations by class, and a documented explanation for each mismatch
    class")."""

    mutation: Mutation
    error: str


@dataclass
class BookBuilderStats:
    events_applied: int = 0
    mutations_applied: int = 0
    unknown_actions_skipped: int = 0
    trades_observed: int = 0
    crossed_book_events: int = 0
    integrity_violations: list[IntegrityViolation] = field(default_factory=list)
    # last sequence seen per (channel_id, instrument_id) -- see the
    # module docstring: sequence is NOT globally monotonic per channel_id
    # alone in this corpus, verified empirically.
    _last_sequence_by_key: dict[tuple[int, int], int] = field(default_factory=dict)


class BookBuilder:
    """Maintains one `InstrumentBook` per instrument_id, fed by complete
    canonical events only (RESEARCH_RULES.md 0.15's "complete events only" rule --
    `apply_event` refuses an incomplete event rather than guessing).

    Two distinct consumers need two distinct behaviors on an invariant
    violation, per RESEARCH_RULES.md itself: the *live* engine must flatten and
    stand down immediately (0.17) -- that is `strict=True` (the default),
    which raises `BookIntegrityError` and leaves reconstruction exactly
    where it broke. The *research* corpus-wide reconstruction validation
    pass (0.15) instead needs to keep going and report "invariant
    violations by class, and a documented explanation for each mismatch
    class" -- that is `strict=False`, which records the violation (with
    the full offending mutation, for later diagnosis) into
    `stats.integrity_violations`, skips only that one mutation, and
    continues. `strict=False` is a research tool, never a live-trading
    mode -- nothing in this project may construct a live engine on top of
    it.
    """

    def __init__(self, *, strict: bool = True) -> None:
        self.books: dict[int, InstrumentBook] = {}
        self.stats = BookBuilderStats()
        self.strict = strict

    def _book(self, instrument_id: int) -> InstrumentBook:
        return self.books.setdefault(instrument_id, InstrumentBook(instrument_id))

    def _check_sequence(self, mutation: Mutation) -> None:
        key = (mutation.channel_id, mutation.instrument_id)
        if mutation.is_snapshot:
            # Verified empirically: sequence numbers inside a snapshot are
            # NOT monotonic -- a snapshot is a state dump ordered by book
            # structure (e.g. price level), and each order in it carries
            # whatever sequence number it was originally assigned at
            # arrival, long before the snapshot was taken. Skip the check
            # entirely for snapshot mutations, and don't let them establish
            # a baseline either -- the live incremental stream picks up its
            # own monotonic baseline from the first non-snapshot record.
            return
        if mutation.action == CanonicalAction.CLEAR:
            # CLEAR is an explicit, unconditional reset (RESEARCH_RULES.md 0.15).
            # Verified empirically: each instrument's sequence counter
            # restarts at (or near) zero the first time its CLEAR appears,
            # even when it is interleaved mid-stream with another
            # instrument on the same channel_id that has already reached
            # sequence numbers in the tens of millions. Dropping the
            # tracked baseline here means the *next* record for this
            # instrument re-establishes it fresh, instead of being
            # misread as corruption.
            self.stats._last_sequence_by_key.pop(key, None)
            return
        last = self.stats._last_sequence_by_key.get(key)
        if last is not None and mutation.sequence < last:
            raise BookIntegrityError(
                f"non-monotonic sequence for channel_id={mutation.channel_id}, "
                f"instrument_id={mutation.instrument_id}: saw {mutation.sequence} after {last}"
            )
        self.stats._last_sequence_by_key[key] = mutation.sequence

    def apply_mutation(self, m: Mutation) -> None:
        try:
            self._apply_mutation_strict(m)
        except BookIntegrityError as exc:
            if self.strict:
                raise
            self.stats.integrity_violations.append(IntegrityViolation(mutation=m, error=str(exc)))

    def _apply_mutation_strict(self, m: Mutation) -> None:
        self._check_sequence(m)
        book = self._book(m.instrument_id)

        if m.action == CanonicalAction.CLEAR:
            book.clear()
        elif m.action == CanonicalAction.ADD:
            assert m.price is not None and m.size is not None
            book.add(m.order_id, m.side, m.price, m.size)
        elif m.action == CanonicalAction.CANCEL:
            assert m.size is not None
            book.cancel(m.order_id, m.size)
        elif m.action == CanonicalAction.FILL:
            assert m.size is not None
            book.fill(m.order_id, m.size)
        elif m.action == CanonicalAction.MODIFY:
            assert m.price is not None and m.size is not None
            book.modify(m.order_id, m.side, m.price, m.size)
        elif m.action == CanonicalAction.TRADE:
            self.stats.trades_observed += 1
        else:  # UNKNOWN -- open enumeration, RESEARCH_RULES.md 0.18: never crash
            self.stats.unknown_actions_skipped += 1
            return

        self.stats.mutations_applied += 1
        if book.is_crossed():
            self.stats.crossed_book_events += 1

    def apply_event(
        self,
        event: CanonicalEvent,
        *,
        on_before_mutation: "Callable[[BookBuilder, Mutation], None] | None" = None,
    ) -> None:
        """`on_before_mutation`, if given, is called with (self, mutation)
        immediately before each mutation is applied -- i.e. book state still
        reflects everything up to but not including that mutation. This is
        the hook point for validation passes that need to inspect state
        *just before* a specific action (e.g. "was this order at the front
        of its queue right before it was FILLed?", RESEARCH_RULES.md 0.7/0.15) --
        see `scripts/validate_book_reconstruction.py`. It is deliberately a
        plain callback rather than a new BookBuilder mode, so validation
        logic lives outside this module rather than accreting here.
        """
        if not event.is_complete:
            raise BookIntegrityError(
                f"refusing to apply an incomplete event (sequences "
                f"{event.first_sequence}-{event.last_sequence}); features/decisions "
                f"must never see mid-event book state (RESEARCH_RULES.md 0.18)"
            )
        for m in event.mutations:
            if on_before_mutation is not None:
                on_before_mutation(self, m)
            self.apply_mutation(m)
        self.stats.events_applied += 1

    # -- queue-position API (RESEARCH_RULES.md 0.7 / 0.15) --------------------------

    def queue_position(self, instrument_id: int, order_id: int) -> int:
        book = self.books[instrument_id]
        side, price = book.order_index[order_id]
        return book._levels(side)[price].queue_position(order_id)

    def size_ahead(self, instrument_id: int, order_id: int) -> int:
        book = self.books[instrument_id]
        side, price = book.order_index[order_id]
        return book._levels(side)[price].size_ahead(order_id)
