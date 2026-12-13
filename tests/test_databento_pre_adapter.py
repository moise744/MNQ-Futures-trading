import itertools

from engine.canonical import CanonicalAction, CanonicalSide
from engine.adapters.databento_pre import iter_canonical_events


def test_first_event_opens_with_a_clear_record(calm_day_file):
    # Verified empirically: the file opens with a CLEAR record per
    # instrument before that instrument's snapshot -- but the vendor's own
    # F_LAST convention (which this adapter must defer to, RESEARCH_RULES.md 0.18)
    # bundles the first CLEAR together with a run of subsequent records
    # into one large first event, rather than one event per CLEAR. Do not
    # assume 1 CLEAR == 1 single-mutation event.
    first_event = next(iter_canonical_events(calm_day_file))
    assert first_event.is_complete
    assert len(first_event.mutations) > 1
    first_mutation = first_event.mutations[0]
    assert first_mutation.action == CanonicalAction.CLEAR
    assert first_mutation.price is None
    assert first_mutation.size == 0 or first_mutation.size is None

    # Scanning further, every instrument's CLEAR should appear exactly
    # once, each with side=NONE and no meaningful price/size (verified
    # empirically against this corpus).
    seen_clear_instruments: set[int] = set()
    for event in itertools.islice(iter_canonical_events(calm_day_file), 2000):
        for m in event.mutations:
            if m.action == CanonicalAction.CLEAR:
                assert m.side == CanonicalSide.NONE
                seen_clear_instruments.add(m.instrument_id)
    assert len(seen_clear_instruments) >= 1


def test_price_scaling_is_in_instrument_points(calm_day_file):
    # IMPORTANT, found empirically while writing this test: the corpus
    # multiplexes MNQ *outright* contracts together with *calendar-spread*
    # instruments (e.g. raw symbol "MNQU0-MNQZ0") on stype_in=Parent. A
    # spread instrument's "price" is the differential between two contract
    # months, which is legitimately small (or even negative) -- it is not
    # a units bug. Any code that treats instrument_id price as an
    # absolute index level (front-month resolution, most features) must
    # first filter out spread instruments; this test only checks that
    # *some* records land in the plausible outright range, not that all
    # of them do.
    events = itertools.islice(iter_canonical_events(calm_day_file), 5000)
    in_range_count = 0
    off_tick_count = 0
    total_priced = 0
    for event in events:
        for m in event.mutations:
            if m.action == CanonicalAction.ADD and m.price is not None:
                total_priced += 1
                if 1_000.0 < m.price < 30_000.0:
                    in_range_count += 1
                    # tick size is 0.25 -- outright price should land on a tick
                    if abs((m.price / 0.25) - round(m.price / 0.25)) >= 1e-6:
                        off_tick_count += 1
    assert total_priced > 0
    assert in_range_count > 0, "expected at least some outright-range prices in the first 5000 events"
    assert off_tick_count == 0, "an outright-range price landed off the 0.25 tick grid -- possible scaling bug"


def test_all_events_in_a_bounded_prefix_are_complete(calm_day_file):
    # islice never exhausts the underlying store, so the "stream ended
    # mid-event" tail case in the adapter should never fire here -- every
    # event in a prefix must be F_LAST-terminated.
    events = list(itertools.islice(iter_canonical_events(calm_day_file), 50_000))
    assert len(events) == 50_000
    assert all(e.is_complete for e in events)


def test_full_file_scan_ends_on_a_complete_event(calm_day_file):
    # Validates real corpus health: a full day's file should never end
    # mid-event. This reads the whole file (a few seconds).
    last_event = None
    action_counts: dict[CanonicalAction, int] = {}
    for event in iter_canonical_events(calm_day_file):
        last_event = event
        for m in event.mutations:
            action_counts[m.action] = action_counts.get(m.action, 0) + 1
    assert last_event is not None
    assert last_event.is_complete
    # sanity: all five mutating action types should appear on a normal day
    for action in (
        CanonicalAction.ADD,
        CanonicalAction.CANCEL,
        CanonicalAction.MODIFY,
        CanonicalAction.TRADE,
        CanonicalAction.FILL,
        CanonicalAction.CLEAR,
    ):
        assert action_counts.get(action, 0) > 0, f"expected at least one {action} on a full trading day"
    assert action_counts.get(CanonicalAction.UNKNOWN, 0) == 0
