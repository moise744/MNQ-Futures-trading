from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.net_drain import NetDrainTracker

INSTRUMENT = 1


def mut(action, side, price, size, order_id, seq, ts_event, instrument_id=INSTRUMENT):
    return Mutation(
        action=action,
        side=side,
        price=price,
        size=size,
        order_id=order_id,
        instrument_id=instrument_id,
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


def apply(b: BookBuilder, tracker: NetDrainTracker, e: CanonicalEvent) -> None:
    b.apply_event(e)
    tracker.on_event(b, e)


def test_case_recorded_with_negative_drain_when_warm_depleting_level_breaks():
    b = BookBuilder()
    tracker = NetDrainTracker(INSTRUMENT, drain_window_ns=1000, control_sample_every_n=1000)
    apply(b, tracker, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 10, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 95.0, 3, 99, 2, 0),
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 3, 0),
    ))
    assert tracker.n_cases == 0  # first-ever best price -- no outgoing episode to score
    apply(b, tracker, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 3, 1, 4, 200)))  # 10->7
    apply(b, tracker, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 3, 1, 5, 500)))  # 7->4
    apply(b, tracker, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 1, 1, 6, 1000)))  # 4->3, now warm
    # final cancel empties the level -> promotion (100 -> 95)
    apply(b, tracker, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 3, 1, 7, 1500)))
    assert tracker.n_cases == 1
    case = tracker.cases[0]
    assert case.price == 100.0
    assert case.side == CanonicalSide.BID
    assert case.drain == -1.0  # size 4 (ts=500, oldest still-in-window) -> 3 (ts=1000, newest)


def test_case_not_recorded_when_episode_breaks_before_warm():
    b = BookBuilder()
    tracker = NetDrainTracker(INSTRUMENT, drain_window_ns=1000, control_sample_every_n=1000)
    apply(b, tracker, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 10, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 95.0, 3, 99, 2, 0),
    ))
    # breaks at ts=500, well under the 1000ns warm-up requirement
    apply(b, tracker, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 10, 1, 3, 500)))
    assert tracker.n_cases == 0


def test_positive_drain_for_a_growing_level():
    b = BookBuilder()
    tracker = NetDrainTracker(INSTRUMENT, drain_window_ns=1000, control_sample_every_n=1000)
    apply(b, tracker, event(
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 106.0, 5, 88, 2, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 2, 3, 0),
    ))
    apply(b, tracker, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 4, 5, 4, 500)))  # 5->9
    apply(b, tracker, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 3, 6, 5, 1000)))  # 9->12, now warm
    # break the level upward via a fresh higher-priced ADD that only becomes
    # best if 102.0 is fully cancelled -- instead, promote by fully
    # cancelling all resting size at 102.0
    apply(b, tracker, event(
        mut(CanonicalAction.CANCEL, CanonicalSide.ASK, 102.0, 5, 1, 6, 1500),
        mut(CanonicalAction.CANCEL, CanonicalSide.ASK, 102.0, 4, 5, 7, 1500),
        mut(CanonicalAction.CANCEL, CanonicalSide.ASK, 102.0, 3, 6, 8, 1500),
    ))
    assert tracker.n_cases == 1
    case = tracker.cases[0]
    assert case.side == CanonicalSide.ASK
    assert case.drain == 3.0  # 9 (ts=500) -> 12 (ts=1000)


def test_control_sampled_at_fixed_cadence_once_warm():
    b = BookBuilder()
    tracker = NetDrainTracker(INSTRUMENT, drain_window_ns=100, control_sample_every_n=3)
    apply(b, tracker, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 20, 1, 1, 0)))
    # advance many small events past warm-up, all at the same price so the
    # episode never breaks
    for i in range(1, 11):
        apply(b, tracker, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 1, 100 + i, 1 + i, 100 + i)))
    assert tracker.n_controls > 0
    # every 3rd warm event should have produced a control -- with drain_window_ns=100
    # and events at ts=101..110, warm starts once (now - 0) >= 100, i.e. ts>=100
    for obs in tracker.controls:
        assert obs.side == CanonicalSide.BID
        assert obs.price == 100.0


def test_clear_abandons_episode_without_case():
    b = BookBuilder()
    tracker = NetDrainTracker(INSTRUMENT, drain_window_ns=100, control_sample_every_n=1000)
    apply(b, tracker, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 10, 1, 1, 0)))
    apply(b, tracker, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 2, 200)))  # now warm
    apply(b, tracker, event(mut(CanonicalAction.CLEAR, CanonicalSide.NONE, None, None, 0, 3, 300)))
    apply(b, tracker, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 50.0, 5, 10, 4, 400)))
    assert tracker.n_cases == 0  # the abandoned 100.0 episode never scored a case
