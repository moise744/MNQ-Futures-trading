from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation


def _mutation(**overrides) -> Mutation:
    defaults = dict(
        action=CanonicalAction.ADD,
        side=CanonicalSide.BID,
        price=100.0,
        size=5,
        order_id=1,
        instrument_id=42,
        channel_id=1,
        ts_event=1_000,
        sequence=1,
        source_vendor="test",
        raw_action="A",
        raw_flags=0,
    )
    defaults.update(overrides)
    return Mutation(**defaults)


def test_mutation_is_immutable():
    m = _mutation()
    try:
        m.price = 200.0  # type: ignore[misc]
    except Exception:
        pass
    else:
        raise AssertionError("Mutation should be frozen")


def test_event_instrument_and_channel_id_sets():
    m1 = _mutation(instrument_id=1, channel_id=10)
    m2 = _mutation(instrument_id=2, channel_id=10, order_id=2)
    event = CanonicalEvent(
        mutations=(m1, m2),
        ts_event=m2.ts_event,
        is_complete=True,
        source_vendor="test",
        first_sequence=1,
        last_sequence=2,
    )
    assert event.instrument_ids == frozenset({1, 2})
    assert event.channel_ids == frozenset({10})


def test_unknown_action_and_side_are_open_enumeration_members():
    # RESEARCH_RULES.md 0.18: unknown vendor values must decode to UNKNOWN, never crash.
    assert CanonicalAction.UNKNOWN.value == "UNKNOWN"
    assert CanonicalSide.UNKNOWN.value == "UNKNOWN"
