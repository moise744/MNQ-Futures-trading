from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.markout import MarkoutTracker, count_by_horizon

INSTRUMENT = 1


def mut(action, side, price, size, order_id, seq, ts_event):
    return Mutation(
        action=action,
        side=side,
        price=price,
        size=size,
        order_id=order_id,
        instrument_id=INSTRUMENT,
        channel_id=1,
        ts_event=ts_event,
        sequence=seq,
        source_vendor="test",
        raw_action=action.value,
        raw_flags=0,
    )


def event(*mutations: Mutation) -> CanonicalEvent:
    return CanonicalEvent(
        mutations=tuple(mutations),
        ts_event=mutations[-1].ts_event,
        is_complete=True,
        source_vendor="test",
        first_sequence=mutations[0].sequence,
        last_sequence=mutations[-1].sequence,
    )


def _seed_book(b: BookBuilder, mid: float, seq_start: int, ts: int) -> None:
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, mid - 1.0, 5, 100, seq_start, ts)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, mid + 1.0, 5, 101, seq_start + 1, ts)))


def _move_mid(b: BookBuilder, tracker: MarkoutTracker, new_mid: float, seq: int, ts: int) -> None:
    # reprice both sides to a new midpoint in ONE atomic event (RESEARCH_RULES.md
    # 0.18: features/decisions must only ever see complete-event state,
    # never a mid-event snapshot where only one side has moved) and let
    # the tracker observe the fully-settled mid exactly once.
    e = event(
        mut(CanonicalAction.MODIFY, CanonicalSide.BID, new_mid - 1.0, 5, 100, seq, ts),
        mut(CanonicalAction.MODIFY, CanonicalSide.ASK, new_mid + 1.0, 5, 101, seq + 1, ts),
    )
    b.apply_event(e)
    tracker.on_event(b, e)


def test_favorable_markout_for_a_buy_fill_when_price_rises():
    b = BookBuilder()
    tracker = MarkoutTracker(horizons_ns={"1s": 1_000_000_000})
    _seed_book(b, mid=100.0, seq_start=1, ts=0)
    # we passively bought at 99.75 (a hair below mid, plausible fill price)
    tracker.record_fill(ts_event=0, price=99.75, side=CanonicalSide.BID, instrument_id=INSTRUMENT)
    # advance time and push mid up to 105 by t=2s
    _move_mid(b, tracker, new_mid=105.0, seq=10, ts=2_000_000_000)
    assert tracker.completed, "markout should have resolved by t=2s for a 1s horizon"
    pm = tracker.completed[0]
    assert pm.results["1s"] == 105.0 - 99.75  # positive: price rose after our buy, good for us


def test_unfavorable_markout_for_a_sell_fill_when_price_rises():
    b = BookBuilder()
    tracker = MarkoutTracker(horizons_ns={"1s": 1_000_000_000})
    _seed_book(b, mid=100.0, seq_start=1, ts=0)
    # we passively sold at 100.25
    tracker.record_fill(ts_event=0, price=100.25, side=CanonicalSide.ASK, instrument_id=INSTRUMENT)
    _move_mid(b, tracker, new_mid=105.0, seq=10, ts=2_000_000_000)
    assert tracker.completed
    pm = tracker.completed[0]
    # price rose after we sold -- adverse for the seller -- must be negative
    assert pm.results["1s"] == -(105.0 - 100.25)
    assert pm.results["1s"] < 0


def test_multiple_horizons_resolve_independently_over_time():
    b = BookBuilder()
    tracker = MarkoutTracker(horizons_ns={"1s": 1_000_000_000, "5s": 5_000_000_000})
    _seed_book(b, mid=100.0, seq_start=1, ts=0)
    tracker.record_fill(ts_event=0, price=100.0, side=CanonicalSide.BID, instrument_id=INSTRUMENT)

    _move_mid(b, tracker, new_mid=102.0, seq=10, ts=1_500_000_000)  # past 1s, not past 5s
    assert not tracker.completed  # still waiting on the 5s horizon
    assert tracker._pending[0].results["1s"] == 2.0
    assert tracker._pending[0].results.get("5s") is None

    _move_mid(b, tracker, new_mid=103.0, seq=20, ts=6_000_000_000)  # past both now
    assert len(tracker.completed) == 1
    pm = tracker.completed[0]
    assert pm.results["1s"] == 2.0  # locked in at the value observed when 1s elapsed, not overwritten later
    assert pm.results["5s"] == 3.0


def test_flush_moves_unresolved_pending_to_completed():
    b = BookBuilder()
    tracker = MarkoutTracker(horizons_ns={"30s": 30_000_000_000})
    _seed_book(b, mid=100.0, seq_start=1, ts=0)
    tracker.record_fill(ts_event=0, price=100.0, side=CanonicalSide.BID, instrument_id=INSTRUMENT)
    assert not tracker.completed
    tracker.flush()
    assert len(tracker.completed) == 1
    assert tracker.completed[0].results.get("30s") is None  # never resolved, but not lost


def test_count_by_horizon_reflects_right_censoring():
    # a short horizon resolves for both fills; a long one only resolves
    # for the fill that had enough subsequent replay time before flush.
    b = BookBuilder()
    tracker = MarkoutTracker(horizons_ns={"1s": 1_000_000_000, "30s": 30_000_000_000})
    _seed_book(b, mid=100.0, seq_start=1, ts=0)
    tracker.record_fill(ts_event=0, price=100.0, side=CanonicalSide.BID, instrument_id=INSTRUMENT)
    tracker.record_fill(ts_event=500_000_000, price=100.0, side=CanonicalSide.BID, instrument_id=INSTRUMENT)
    e = event(mut(CanonicalAction.MODIFY, CanonicalSide.BID, 99.0, 5, 100, 10, 2_000_000_000))
    b.apply_event(e)
    tracker.on_event(b, e)
    tracker.flush()  # whatever's still pending (the 30s horizon, for both) moves over unresolved
    counts = count_by_horizon(tracker.completed, tracker.horizons_ns)
    assert counts["1s"] == 2   # both fills had time to reach 1s before the 2s cutoff
    assert counts["30s"] == 0  # neither reached 30s within this short replay
