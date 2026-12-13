import itertools

import pytest

from engine.book_builder import BookBuilder, BookIntegrityError, InstrumentBook
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.adapters.databento_pre import iter_canonical_events

INSTRUMENT = 1
CHANNEL = 1


def mut(action, side=CanonicalSide.BID, price=100.0, size=5, order_id=1, seq=1, **kw):
    return Mutation(
        action=action,
        side=side,
        price=price,
        size=size,
        order_id=order_id,
        instrument_id=kw.get("instrument_id", INSTRUMENT),
        channel_id=kw.get("channel_id", CHANNEL),
        ts_event=kw.get("ts_event", seq * 1000),
        sequence=seq,
        source_vendor="test",
        raw_action=action.value,
        raw_flags=0,
    )


def event(*mutations, complete=True):
    return CanonicalEvent(
        mutations=tuple(mutations),
        ts_event=mutations[-1].ts_event,
        is_complete=complete,
        source_vendor="test",
        first_sequence=mutations[0].sequence,
        last_sequence=mutations[-1].sequence,
    )


# -- ADD / queue position -----------------------------------------------


def test_add_orders_queue_in_fifo_order():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.0, size=3, seq=2)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=3, price=100.0, size=7, seq=3)))
    assert b.queue_position(INSTRUMENT, 1) == 0
    assert b.queue_position(INSTRUMENT, 2) == 1
    assert b.queue_position(INSTRUMENT, 3) == 2
    assert b.size_ahead(INSTRUMENT, 3) == 5 + 3


# -- CANCEL: full and partial ---------------------------------------------


def test_full_cancel_removes_order_and_closes_empty_level():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1)))
    b.apply_event(event(mut(CanonicalAction.CANCEL, order_id=1, price=100.0, size=5, seq=2)))
    book: InstrumentBook = b.books[INSTRUMENT]
    assert 1 not in book.order_index
    assert 100.0 not in book.bids


def test_partial_cancel_keeps_order_at_same_queue_position():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=10, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.0, size=4, seq=2)))
    b.apply_event(event(mut(CanonicalAction.CANCEL, order_id=1, price=100.0, size=3, seq=3)))
    assert b.queue_position(INSTRUMENT, 1) == 0  # still first -- partial cancel keeps priority
    book = b.books[INSTRUMENT]
    assert book.bids[100.0].orders[1] == 7


def test_cancel_of_unknown_order_raises_integrity_error():
    b = BookBuilder()
    with pytest.raises(BookIntegrityError):
        b.apply_event(event(mut(CanonicalAction.CANCEL, order_id=999, price=100.0, size=1, seq=1)))


# -- MODIFY: priority rules ------------------------------------------------


def test_modify_size_decrease_same_price_keeps_priority():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=10, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.0, size=4, seq=2)))
    b.apply_event(event(mut(CanonicalAction.MODIFY, order_id=1, price=100.0, size=6, seq=3)))
    assert b.queue_position(INSTRUMENT, 1) == 0
    assert b.books[INSTRUMENT].bids[100.0].orders[1] == 6


def test_modify_price_change_loses_priority_to_back_of_new_level():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=10, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.25, size=4, seq=2)))
    b.apply_event(event(mut(CanonicalAction.MODIFY, order_id=1, price=100.25, size=10, seq=3)))
    assert 100.0 not in b.books[INSTRUMENT].bids  # old level emptied and removed
    assert b.queue_position(INSTRUMENT, 1) == 1  # behind order 2, which was already there


def test_modify_size_increase_same_price_loses_priority():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.0, size=3, seq=2)))
    b.apply_event(event(mut(CanonicalAction.MODIFY, order_id=1, price=100.0, size=9, seq=3)))
    assert b.queue_position(INSTRUMENT, 1) == 1  # re-queued behind order 2
    assert b.books[INSTRUMENT].bids[100.0].orders[1] == 9


# -- FILL then CANCEL (the observed corpus pattern) ------------------------


def test_fill_then_cancel_fully_removes_order():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=10, seq=1)))
    b.apply_event(
        event(
            mut(CanonicalAction.TRADE, order_id=1, price=100.0, size=10, seq=2, ts_event=2000),
            mut(CanonicalAction.FILL, order_id=1, price=100.0, size=10, seq=3, ts_event=2000),
            mut(CanonicalAction.CANCEL, order_id=1, price=100.0, size=10, seq=4, ts_event=2000),
        )
    )
    assert 1 not in b.books[INSTRUMENT].order_index
    assert b.stats.trades_observed == 1


def test_partial_fill_reduces_size_without_removal():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=10, seq=1)))
    b.apply_event(event(mut(CanonicalAction.FILL, order_id=1, price=100.0, size=4, seq=2)))
    assert b.books[INSTRUMENT].bids[100.0].orders[1] == 6
    assert 1 in b.books[INSTRUMENT].order_index


def test_sweep_fills_two_orders_second_is_at_front_after_first_is_zeroed():
    # Regression test for a real bug found via scripts/validate_book_reconstruction.py
    # against the owned corpus (see reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md):
    # a single aggressor sweep can FILL order A (front) then order B (next)
    # in the same event, each followed by its own CANCEL later in that
    # event. At the instant B's FILL is processed, A has already been
    # reduced to zero by its own FILL but has NOT yet been removed (its
    # CANCEL hasn't arrived yet) -- B must still be reported as queue
    # position 0, not 1, or every order behind the first in a multi-order
    # sweep looks like a FIFO violation when it isn't one.
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=2, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.0, size=1, seq=2)))
    positions_at_fill_time = {}

    def hook(builder, m):
        if m.action == CanonicalAction.FILL:
            positions_at_fill_time[m.order_id] = builder.queue_position(INSTRUMENT, m.order_id)

    b.apply_event(
        event(
            mut(CanonicalAction.FILL, order_id=1, price=100.0, size=2, seq=3),
            mut(CanonicalAction.FILL, order_id=2, price=100.0, size=1, seq=4),
            mut(CanonicalAction.CANCEL, order_id=1, price=100.0, size=2, seq=5),
            mut(CanonicalAction.CANCEL, order_id=2, price=100.0, size=1, seq=6),
        ),
        on_before_mutation=hook,
    )
    assert positions_at_fill_time[1] == 0
    assert positions_at_fill_time[2] == 0  # NOT 1 -- order 1 is a zeroed-out ghost by this point


# -- CLEAR ------------------------------------------------------------------


def test_clear_wipes_book_unconditionally():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=10, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, side=CanonicalSide.ASK, price=101.0, size=5, seq=2)))
    b.apply_event(event(mut(CanonicalAction.CLEAR, side=CanonicalSide.NONE, price=None, size=None, order_id=0, seq=3)))
    book = b.books[INSTRUMENT]
    assert not book.bids and not book.asks and not book.order_index
    assert book.best_bid() is None and book.best_ask() is None


# -- best-bid/best-ask incremental cache (performance optimization) ---------


def test_best_price_updates_incrementally_on_better_add():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1)))
    assert b.books[INSTRUMENT].best_bid() == 100.0
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.25, size=5, seq=2)))
    assert b.books[INSTRUMENT].best_bid() == 100.25  # better (higher) bid replaces cached best
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=3, price=99.0, size=5, seq=3)))
    assert b.books[INSTRUMENT].best_bid() == 100.25  # worse bid does NOT change cached best

    b.apply_event(event(mut(CanonicalAction.ADD, order_id=4, side=CanonicalSide.ASK, price=101.0, size=5, seq=4)))
    assert b.books[INSTRUMENT].best_ask() == 101.0
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=5, side=CanonicalSide.ASK, price=100.75, size=5, seq=5)))
    assert b.books[INSTRUMENT].best_ask() == 100.75  # better (lower) ask replaces cached best


def test_best_price_recomputes_when_best_level_is_fully_cancelled():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=99.75, size=5, seq=2)))
    assert b.books[INSTRUMENT].best_bid() == 100.0
    # fully cancel the best level -> cache must recompute from remaining levels, not go stale
    b.apply_event(event(mut(CanonicalAction.CANCEL, order_id=1, price=100.0, size=5, seq=3)))
    assert b.books[INSTRUMENT].best_bid() == 99.75


def test_best_price_becomes_none_when_side_fully_empties():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1)))
    b.apply_event(event(mut(CanonicalAction.CANCEL, order_id=1, price=100.0, size=5, seq=2)))
    assert b.books[INSTRUMENT].best_bid() is None


def test_best_price_recomputes_when_best_level_loses_priority_via_modify():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=99.75, size=5, seq=2)))
    assert b.books[INSTRUMENT].best_bid() == 100.0
    # repricing the best order away must recompute the cache, not just move the order
    b.apply_event(event(mut(CanonicalAction.MODIFY, order_id=1, price=99.5, size=5, seq=3)))
    assert b.books[INSTRUMENT].best_bid() == 99.75


def test_is_crossed_uses_the_cache_consistently():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, side=CanonicalSide.ASK, price=101.0, size=5, seq=2)))
    assert not b.books[INSTRUMENT].is_crossed()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=3, price=101.5, size=5, seq=3)))
    assert b.books[INSTRUMENT].is_crossed()  # bid (101.5) now >= ask (101.0)


# -- integrity: sequence monotonicity and incomplete events -----------------


def test_non_monotonic_sequence_within_a_channel_raises():
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=10)))
    with pytest.raises(BookIntegrityError):
        b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.0, size=5, seq=5)))


def test_sequence_monotonicity_is_scoped_per_channel():
    # Verified empirically: this corpus multiplexes several instruments per
    # channel_id, and sequence counters are NOT globally monotonic across
    # channels -- only within one. A lower sequence on a different channel
    # must not raise.
    b = BookBuilder()
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=100, channel_id=1)))
    b.apply_event(event(mut(CanonicalAction.ADD, order_id=2, price=100.0, size=5, seq=1, channel_id=2)))  # OK, different channel


def test_incomplete_event_is_refused():
    b = BookBuilder()
    incomplete = event(mut(CanonicalAction.ADD, order_id=1, price=100.0, size=5, seq=1), complete=False)
    with pytest.raises(BookIntegrityError):
        b.apply_event(incomplete)


# -- integration: replay a real prefix of a real corpus day without raising -


def test_replays_real_prefix_without_integrity_errors(calm_day_file):
    b = BookBuilder()
    n = 0
    for evt in itertools.islice(iter_canonical_events(calm_day_file), 200_000):
        b.apply_event(evt)
        n += 1
    assert n == 200_000
    assert b.stats.events_applied == 200_000
    assert b.stats.unknown_actions_skipped == 0
    # every resting size across every book/level must be non-negative
    for book in b.books.values():
        for levels in (book.bids, book.asks):
            for level in levels.values():
                for size in level.orders.values():
                    assert size >= 0
    # a crossed book can legitimately occur momentarily (independent
    # updates across a multi-instrument stream, or the opening snapshot
    # phase before both sides are fully populated) but should not be the
    # steady state -- assert it's a small minority of applied events.
    assert b.stats.crossed_book_events < 0.05 * b.stats.events_applied


def test_strict_mode_raises_but_nonstrict_mode_records_and_continues():
    strict = BookBuilder(strict=True)
    with pytest.raises(BookIntegrityError):
        strict.apply_event(event(mut(CanonicalAction.FILL, order_id=999, price=100.0, size=1, seq=1)))

    lenient = BookBuilder(strict=False)
    lenient.apply_event(event(mut(CanonicalAction.FILL, order_id=999, price=100.0, size=1, seq=1)))
    assert len(lenient.stats.integrity_violations) == 1
    assert lenient.stats.integrity_violations[0].mutation.order_id == 999
    # the event still counts as applied even though its one mutation was
    # skipped -- the caller can inspect stats.integrity_violations to see why
    assert lenient.stats.events_applied == 1


def test_replays_stress_day_prefix_and_reports_integrity_violations(stress_day_file):
    # 2020-03-13 is flagged in project history as a COVID-crash day with a
    # mid-session crossed-book episode, still not root-caused. Replaying it
    # in strict mode DOES raise BookIntegrityError -- a FILL/CANCEL
    # referencing an order_id this book never saw ADDed. This is run in
    # non-strict mode here (RESEARCH_RULES.md 0.15's corpus-wide validation pass:
    # "report... invariant violations by class, and a documented
    # explanation for each mismatch class"), and the violation rate is
    # asserted to stay small rather than silently ignored.
    #
    # Leading hypothesis, not yet confirmed: RESEARCH_RULES.md 0.15 explicitly
    # calls out "implied orders and implied-matching status" as something
    # the book builder must handle. MNQ's calendar-spread instruments
    # (present throughout this corpus -- see PHASE1_RESCOPING_ADDENDUM /
    # the adapter tests) can generate *implied* liquidity on an outright's
    # book that was synthesized by the matching engine from spread orders,
    # never appearing as an explicit ADD on the outright's own MBO stream,
    # yet can still be hit and FILLed. A crash day, with far more spread
    # trading activity, is exactly where this would surface most. Root-
    # causing this is real Phase 2/3 work, not resolved by this test.
    b = BookBuilder(strict=False)
    n = 0
    for evt in itertools.islice(iter_canonical_events(stress_day_file), 200_000):
        b.apply_event(evt)
        n += 1
    assert n == 200_000
    violation_rate = len(b.stats.integrity_violations) / max(b.stats.mutations_applied, 1)
    assert violation_rate < 0.01, (
        f"integrity violation rate {violation_rate:.4%} is too high to be an "
        f"isolated implied-order edge case -- investigate before trusting this day's reconstruction"
    )
