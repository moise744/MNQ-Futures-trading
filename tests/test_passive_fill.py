from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.passive_fill import PassiveFillSimulator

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


def apply(b: BookBuilder, sim: PassiveFillSimulator, e: CanonicalEvent) -> None:
    b.apply_event(e, on_before_mutation=sim.on_before_mutation)
    sim.on_event(b, e)


def test_direct_fill_resolves_both_bounds_once_ahead_order_is_fully_filled():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000)
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 2, 1, 1, 0)))  # join: ahead={1:2}
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 2, 1, 2, 100)))  # order1 fully filled -> reached front (both bounds)
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 4, 2, 3, 200)))  # order2 arrives after us
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 2, 4, 300)))  # order2 partially filled -> this is OUR fill
    assert len(sim.completed) == 1
    rec = sim.completed[0]
    assert rec.outcome_optimistic == "filled"
    assert rec.outcome_pessimistic == "filled"
    assert rec.fill_ts_optimistic == 300
    assert rec.fill_ts_pessimistic == 300


def test_cancel_advances_optimistic_but_not_pessimistic():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000)
    apply(b, sim, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 95.0, 3, 99, 1, 0),   # fallback level, never touched
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 2, 1, 2, 0),  # join: ahead={1:2}
    ))
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 2, 3, 50)))  # order2 arrives after us
    apply(b, sim, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 2, 1, 4, 100)))  # order1 cancelled -> optimistic reaches front, pessimistic does not
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 2, 5, 200)))  # order2 partially filled -> resolves OPTIMISTIC only
    rec = sim._active["BID"]
    assert rec.outcome_optimistic == "filled"
    assert rec.fill_ts_optimistic == 200
    assert rec.outcome_pessimistic is None  # still tracking -- cancels don't count pessimistically
    assert rec.reached_front_pessimistic is False
    # now the level truly empties -> pessimistic resolves as missed (depleted)
    apply(b, sim, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 4, 2, 6, 300)))  # order2 fully cancelled, level empties -> best_bid -> 95.0
    assert len(sim.completed) == 1
    rec = sim.completed[0]
    assert rec.outcome_optimistic == "filled"
    assert rec.outcome_pessimistic == "missed_depleted"


def test_missed_timeout_when_neither_bound_resolves_in_time():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=500)
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))  # join: ahead={1:5}, never touched
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 200.0, 1, 900, 2, 600)))  # unrelated event, advances time past timeout
    assert len(sim.completed) == 1
    rec = sim.completed[0]
    assert rec.outcome_optimistic == "missed_timeout"
    assert rec.outcome_pessimistic == "missed_timeout"


def test_join_imbalance_computed_from_both_sides_at_join_time():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000)
    apply(b, sim, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 3, 1, 1, 0),  # our side: size 3
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 1, 2, 2, 0),  # opposite side: size 1
    ))
    rec = sim._active["BID"]
    assert rec.join_imbalance == 3 / (3 + 1)  # 0.75 -- heavily weighted toward our (BID) side


def test_imbalance_tagging_opt_in_default_none():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000)
    assert sim.filled_favorable_optimistic is None
    assert sim.filled_unfavorable_optimistic is None
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 2, 1, 1, 0)))
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 2, 1, 2, 100)))
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 4, 2, 3, 200)))
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 2, 4, 300)))
    assert len(sim.completed) == 1  # unaffected by the opt-in flag being off


def test_imbalance_tagging_routes_favorable_fill_correctly():
    b = BookBuilder()
    sim = PassiveFillSimulator(
        INSTRUMENT, max_tracking_ns=100_000,
        imbalance_favorable_threshold=0.65, imbalance_unfavorable_threshold=0.35,
    )
    # our (BID) side heavily weighted: 9 vs 1 -> join_imbalance = 0.9 (favorable)
    apply(b, sim, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 9, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 1, 2, 2, 0),
    ))
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 9, 1, 3, 100)))  # reaches front
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 4, 3, 4, 200)))
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 3, 5, 300)))  # our fill
    assert len(sim.completed) == 1
    assert sim.completed[0].join_imbalance == 0.9
    assert len(sim.filled_favorable_optimistic.completed) + len(sim.filled_favorable_optimistic._pending) == 1
    assert len(sim.filled_unfavorable_optimistic.completed) + len(sim.filled_unfavorable_optimistic._pending) == 0


def test_price_filter_skips_non_qualifying_promotions_entirely():
    b = BookBuilder()
    sim = PassiveFillSimulator(
        INSTRUMENT, max_tracking_ns=100_000, price_filter=lambda p: p == 100.0,
    )
    # this promotion (100.0) qualifies -- tracked normally
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 2, 1, 1, 0)))
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 2, 1, 2, 100)))
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 4, 2, 3, 200)))
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 2, 4, 300)))
    assert len(sim.completed) == 1
    assert sim.completed[0].outcome_optimistic == "filled"
    # now a promotion to a non-qualifying price (99.0) -- must not be tracked at all.
    # order1's ghost entry (size 0, never cancelled) must also be cleared for the
    # 100.0 level to truly empty and best_bid to actually move.
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 3, 5, 400)))
    apply(b, sim, event(
        mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 0, 1, 6, 500),
        mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 3, 2, 7, 500),
    ))  # promotes 100->99 (99 doesn't qualify)
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 99.0, 5, 3, 8, 600)))  # would have "filled" if tracked
    assert len(sim.completed) == 1  # still just the one qualifying (100.0) observation
    assert sim._active["BID"] is None


def test_price_filter_none_leaves_behavior_unchanged():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000)
    assert sim.price_filter is None
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 1, 1, 0)))
    apply(b, sim, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 99.0, 5, 1, 2, 100)))
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 95.0, 3, 10, 3, 200)))
    assert sim._active["BID"] is not None  # every promotion tracked, no filtering


def test_auto_join_false_disables_automatic_join_on_promotion():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000, auto_join=False)
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 1, 1, 0)))
    assert sim._active["BID"] is None  # no automatic join even though a promotion occurred


def test_request_join_creates_active_order_at_current_best():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000, auto_join=False)
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 8, 1, 1, 0)))  # ahead={1:8}
    ok = sim.request_join(b, CanonicalSide.ASK, ts_event=500)
    assert ok is True
    assert sim._active["ASK"].price == 102.0
    assert sim._active["ASK"].joined_at_ts == 500
    assert sim._active["ASK"].remaining_optimistic == {1: 8}


def test_request_join_no_op_if_already_active_for_side():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000, auto_join=False)
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 8, 1, 1, 0)))
    assert sim.request_join(b, CanonicalSide.ASK, ts_event=500) is True
    assert sim.request_join(b, CanonicalSide.ASK, ts_event=600) is False  # already tracking one
    assert sim._active["ASK"].joined_at_ts == 500  # unchanged


def test_request_join_then_fill_resolves_via_identical_accounting():
    # mirrors test_direct_fill_resolves_both_bounds_once_ahead_order_is_fully_filled,
    # substituting request_join() for the automatic promotion-triggered join.
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000, auto_join=False)
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 2, 1, 1, 0)))  # ahead order
    sim.request_join(b, CanonicalSide.ASK, ts_event=50)  # ahead={1:2}
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 2, 1, 2, 100)))  # order1 fully filled -> front
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 4, 2, 3, 200)))  # order2 arrives after us
    apply(b, sim, event(mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 1, 2, 4, 300)))  # order2 partially filled -> OUR fill
    assert sim.n_filled_optimistic == 1
    assert sim.n_filled_pessimistic == 1
    assert sim.completed[0].fill_ts_optimistic == 300


def test_auto_join_true_default_leaves_price_filter_tests_unaffected():
    # backward-compatibility sanity check: auto_join defaults True
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000)
    assert sim.auto_join is True
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 1, 1, 0)))
    assert sim._active["BID"] is not None  # automatic join still fires


def test_clear_abandons_active_orders_without_resolving():
    b = BookBuilder()
    sim = PassiveFillSimulator(INSTRUMENT, max_tracking_ns=100_000)
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, sim, event(mut(CanonicalAction.CLEAR, CanonicalSide.NONE, None, None, 0, 2, 100)))
    apply(b, sim, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 50.0, 5, 10, 3, 200)))
    assert sim.completed == []  # abandoned, not scored as a miss
