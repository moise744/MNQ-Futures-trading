from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.iceberg_absorption import IcebergAbsorptionDetector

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


def apply(b: BookBuilder, det: IcebergAbsorptionDetector, e: CanonicalEvent) -> None:
    b.apply_event(e, on_before_mutation=det.on_before_mutation)
    det.on_event(b, e)


def test_iceberg_classification_high_ratio_from_repeated_refresh():
    # a level that displays only 5 at a time but keeps getting refreshed
    # after each fill, absorbing 20 total before finally giving way --
    # ratio = 20/5 = 4.0 >= threshold (3.0) -> "iceberg"
    b = BookBuilder()
    det = IcebergAbsorptionDetector(INSTRUMENT, ratio_threshold=3.0, min_cumulative_fill=10)
    apply(b, det, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 95.0, 3, 99, 2, 0),
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 3, 0),
    ))
    # three refresh rounds: fill+cancel the resting order, immediately
    # replaced by a fresh one at the SAME price, all within one event --
    # from the outside (post-event state), 100.0 never stops being best
    apply(b, det, event(
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 5, 1, 4, 100),
        mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 5, 100),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 3, 6, 100),
    ))
    apply(b, det, event(
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 5, 3, 7, 200),
        mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 3, 8, 200),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 4, 9, 200),
    ))
    apply(b, det, event(
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 5, 4, 10, 300),
        mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 4, 11, 300),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 5, 12, 300),
    ))
    assert det.completed_episodes == []  # still ongoing -- no promotion yet
    # final depletion, no refill this time -> promotion to 95.0
    apply(b, det, event(
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 5, 5, 13, 400),
        mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 5, 14, 400),
    ))
    det.flush()
    assert len(det.completed_episodes) == 1
    ep = det.completed_episodes[0]
    assert ep.cumulative_fill_volume == 20
    assert ep.max_displayed_size == 5
    assert ep.ratio == 4.0
    assert ep.classification == "iceberg"
    assert ep.successor_price == 95.0
    assert ep.successor_direction == CanonicalSide.ASK  # price fell (100 -> 95)
    assert det.n_iceberg == 1
    assert det.n_non_iceberg == 0


def test_non_iceberg_classification_low_ratio():
    # a level that displays its full size (20) and is depleted in one
    # shot, no refreshing -- ratio = 20/20 = 1.0 < threshold -> "non_iceberg"
    b = BookBuilder()
    det = IcebergAbsorptionDetector(INSTRUMENT, ratio_threshold=3.0, min_cumulative_fill=10)
    apply(b, det, event(
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 20, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 105.0, 5, 2, 2, 0),
    ))
    apply(b, det, event(
        mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 20, 1, 3, 100),
        mut(CanonicalAction.CANCEL, CanonicalSide.ASK, 102.0, 20, 1, 4, 100),
    ))
    det.flush()
    assert len(det.completed_episodes) == 1
    ep = det.completed_episodes[0]
    assert ep.cumulative_fill_volume == 20
    assert ep.max_displayed_size == 20
    assert ep.ratio == 1.0
    assert ep.classification == "non_iceberg"
    assert ep.successor_price == 105.0
    assert ep.successor_direction == CanonicalSide.BID  # price rose (102 -> 105)
    assert det.n_iceberg == 0
    assert det.n_non_iceberg == 1


def test_low_volume_episode_excluded_from_both_groups():
    # cumulative fill (3) below min_cumulative_fill (10) -- excluded from
    # both groups regardless of ratio, to avoid a tiny-denominator false
    # "iceberg" reading
    b = BookBuilder()
    det = IcebergAbsorptionDetector(INSTRUMENT, ratio_threshold=3.0, min_cumulative_fill=10)
    apply(b, det, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 50.0, 3, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 45.0, 2, 2, 2, 0),
    ))
    apply(b, det, event(
        mut(CanonicalAction.FILL, CanonicalSide.BID, 50.0, 3, 1, 3, 100),
        mut(CanonicalAction.CANCEL, CanonicalSide.BID, 50.0, 3, 1, 4, 100),
    ))
    det.flush()
    assert len(det.completed_episodes) == 1
    ep = det.completed_episodes[0]
    assert ep.classification == "excluded_low_volume"
    assert det.n_iceberg == 0
    assert det.n_non_iceberg == 0
    assert det.n_excluded_low_volume == 1
    assert len(det.iceberg.completed) + len(det.iceberg._pending) == 0
    assert len(det.non_iceberg.completed) + len(det.non_iceberg._pending) == 0


def test_clear_abandons_in_flight_episode_without_emitting():
    b = BookBuilder()
    det = IcebergAbsorptionDetector(INSTRUMENT, ratio_threshold=3.0, min_cumulative_fill=1)
    apply(b, det, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, det, event(
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 5, 1, 2, 100),
        mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 3, 100),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 2, 4, 100),
    ))
    # book resets before this episode ever sees a real successor promotion
    apply(b, det, event(mut(CanonicalAction.CLEAR, CanonicalSide.NONE, None, None, 0, 5, 200)))
    apply(b, det, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 50.0, 5, 10, 6, 300)))
    det.flush()
    # no completed episode was ever emitted for the abandoned 100.0 level --
    # a CLEAR is not a real successor promotion
    assert det.completed_episodes == []
    assert det.n_iceberg == 0 and det.n_non_iceberg == 0 and det.n_excluded_low_volume == 0
