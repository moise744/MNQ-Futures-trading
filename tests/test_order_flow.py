import dataclasses

from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.order_flow import (
    RollingSignedFlow,
    aggressor_side,
    signed_trade_size,
)


def trade(side, size, order_id=1, ts_event=0, instrument_id=1, seq=1):
    return Mutation(
        action=CanonicalAction.TRADE,
        side=side,
        price=100.0,
        size=size,
        order_id=order_id,
        instrument_id=instrument_id,
        channel_id=1,
        ts_event=ts_event,
        sequence=seq,
        source_vendor="test",
        raw_action="T",
        raw_flags=0,
    )


def event(ts_event: int, mutations: list[Mutation] | None = None) -> CanonicalEvent:
    # a real CanonicalEvent always has >=1 mutation; for a "nothing relevant
    # happened, just advance time" tick, use a harmless UNKNOWN-action
    # placeholder on an instrument nothing is tracking.
    muts = tuple(mutations) if mutations else (
        dataclasses.replace(
            trade(CanonicalSide.NONE, 0, instrument_id=-1, ts_event=ts_event),
            action=CanonicalAction.UNKNOWN,
        ),
    )
    return CanonicalEvent(
        mutations=muts,
        ts_event=ts_event,
        is_complete=True,
        source_vendor="test",
        first_sequence=muts[0].sequence,
        last_sequence=muts[-1].sequence,
    )


def test_aggressor_side_is_opposite_of_resting_side():
    # empirically: TRADE.side == the resting side that was hit
    assert aggressor_side(CanonicalSide.BID) == CanonicalSide.ASK
    assert aggressor_side(CanonicalSide.ASK) == CanonicalSide.BID
    assert aggressor_side(CanonicalSide.NONE) == CanonicalSide.UNKNOWN


def test_signed_trade_size():
    # resting side BID hit -> aggressor sold -> negative signed size
    assert signed_trade_size(trade(CanonicalSide.BID, 5)) == -5
    # resting side ASK hit -> aggressor bought -> positive signed size
    assert signed_trade_size(trade(CanonicalSide.ASK, 3)) == 3


def test_signed_trade_size_none_for_non_trade():
    non_trade = dataclasses.replace(trade(CanonicalSide.BID, 5), action=CanonicalAction.ADD)
    assert signed_trade_size(non_trade) is None


def test_rolling_signed_flow_imbalance_and_eviction():
    flow = RollingSignedFlow(instrument_id=1, window_ns=10)
    # aggressor buys (resting ASK hit) totaling +8, aggressor sells (resting BID hit) totaling -2
    flow.on_event(event(0, [trade(CanonicalSide.ASK, 5, ts_event=0), trade(CanonicalSide.BID, 2, ts_event=0)]))
    snap = flow.on_event(event(1, [trade(CanonicalSide.ASK, 3, ts_event=1)]))
    assert snap.signed_volume == 5 - 2 + 3
    assert snap.total_volume == 5 + 2 + 3
    assert snap.participation_rate == (5 - 2 + 3) / (5 + 2 + 3)

    # advance far enough that the window (10ns) evicts the earliest trades
    snap = flow.on_event(event(50))
    assert snap.total_volume == 0
    assert snap.participation_rate is None


def test_rolling_signed_flow_ignores_other_instruments():
    flow = RollingSignedFlow(instrument_id=1, window_ns=1000)
    snap = flow.on_event(event(0, [trade(CanonicalSide.ASK, 5, instrument_id=2, ts_event=0)]))
    assert snap.total_volume == 0


def test_is_warm_reflects_elapsed_window():
    flow = RollingSignedFlow(instrument_id=1, window_ns=100)
    flow.on_event(event(0, [trade(CanonicalSide.ASK, 1, ts_event=0)]))
    assert not flow.is_warm
    flow.on_event(event(150))
    assert flow.is_warm
