from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.flow_persistence import AccelerationConditionedResponse, BurstConditionedResponse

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


def _reprice(b: BookBuilder, est: BurstConditionedResponse, mid: float, seq: int, ts: int) -> None:
    e = event(
        mut(CanonicalAction.MODIFY, CanonicalSide.BID, mid - 1.0, 5, 900, seq, ts),
        mut(CanonicalAction.MODIFY, CanonicalSide.ASK, mid + 1.0, 5, 901, seq + 1, ts),
    )
    b.apply_event(e)
    est.on_event(b, e)


def test_no_bursts_flagged_below_participation_threshold():
    b = BookBuilder()
    est = BurstConditionedResponse(INSTRUMENT, flow_window_ns=1_000_000_000, participation_threshold=0.9, min_window_volume=1)
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    # alternating buy/sell aggressor trades -> participation rate near 0, well under 0.9
    for i in range(10):
        side = CanonicalSide.ASK if i % 2 == 0 else CanonicalSide.BID
        e = event(mut(CanonicalAction.TRADE, side, 100.0, 1, 800 + i, 10 + i, i * 1000))
        b.apply_event(e)
        est.on_event(b, e)
    assert est.n_bursts_flagged == 0


def test_bursts_flagged_when_flow_is_one_sided():
    b = BookBuilder()
    # small window relative to trade spacing (1000ns) so is_warm (elapsed
    # since the first trade >= window_ns) becomes true partway through,
    # not on the very first trade (which trivially has |participation|=1
    # but no real trailing history yet -- see RollingSignedFlow.is_warm).
    est = BurstConditionedResponse(
        INSTRUMENT, flow_window_ns=4000, participation_threshold=0.5, min_window_volume=3
    )
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    # resting ASK hit every time -> aggressor buys every time -> participation rate -> +1.0
    for i in range(5):
        e = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 2, 800 + i, 10 + i, i * 1000))
        b.apply_event(e)
        est.on_event(b, e)
    # only the later trades, once elapsed time within the window clears
    # flow_window_ns, are warm enough to flag
    assert est.n_bursts_flagged > 0
    assert est.n_bursts_flagged < 5


def test_burst_conditioned_curve_reflects_follow_when_price_continues_with_burst_direction():
    b = BookBuilder()
    est = BurstConditionedResponse(
        INSTRUMENT,
        flow_window_ns=500,
        participation_threshold=0.5,
        min_window_volume=1,
        horizons_ns={"1s": 1_000_000_000},
    )
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    # two trades of a one-sided burst (resting ASK repeatedly hit), spaced
    # far enough apart in ts_event for the second to be past warm-up
    e1 = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 5, 800, 10, 0))
    b.apply_event(e1)
    est.on_event(b, e1)
    e2 = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 5, 801, 11, 1000))
    b.apply_event(e2)
    est.on_event(b, e2)
    assert est.n_bursts_flagged >= 1
    # price continues UP after the burst (consistent with #18's follow prediction)
    _reprice(b, est, mid=110.0, seq=20, ts=1000 + 2_000_000_000)
    est.flush()
    curve = est.curve()
    assert curve["1s"] is not None
    assert curve["1s"] > 0  # burst was a buy-burst, price rose after -> favorable/continuation


def test_burst_conditioned_curve_reflects_fade_when_price_reverts_against_burst_direction():
    b = BookBuilder()
    est = BurstConditionedResponse(
        INSTRUMENT,
        flow_window_ns=500,
        participation_threshold=0.5,
        min_window_volume=1,
        horizons_ns={"1s": 1_000_000_000},
    )
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    e1 = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 5, 800, 10, 0))
    b.apply_event(e1)
    est.on_event(b, e1)
    e2 = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 5, 801, 11, 1000))
    b.apply_event(e2)
    est.on_event(b, e2)
    assert est.n_bursts_flagged >= 1
    # price REVERTS down after the burst (this would falsify #18 in this instance)
    _reprice(b, est, mid=90.0, seq=20, ts=1000 + 2_000_000_000)
    est.flush()
    curve = est.curve()
    assert curve["1s"] is not None
    assert curve["1s"] < 0  # burst was a buy-burst, price fell after -> adverse/reversion


def test_min_window_volume_gates_thin_windows():
    # small window_ns so is_warm is satisfied quickly, isolating the
    # volume gate specifically (not just an unmet warm-up).
    b = BookBuilder()
    est = BurstConditionedResponse(
        INSTRUMENT, flow_window_ns=500, participation_threshold=0.1, min_window_volume=1000
    )
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    e1 = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 1, 800, 10, 0))
    b.apply_event(e1)
    est.on_event(b, e1)
    e2 = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 1, 801, 11, 1000))
    b.apply_event(e2)
    est.on_event(b, e2)  # now warm, but cumulative volume is only 2 contracts
    assert est.n_bursts_flagged == 0  # far short of the 1000-volume floor


def _accel_est(**kwargs) -> AccelerationConditionedResponse:
    defaults = dict(
        instrument_id=INSTRUMENT, short_window_ns=2000, long_window_ns=8000,
        short_threshold=0.5, acceleration_margin=0.15, min_window_volume=1,
    )
    defaults.update(kwargs)
    return AccelerationConditionedResponse(**defaults)


def test_no_acceleration_flagged_when_flow_is_steadily_one_sided_not_accelerating():
    # constant one-sided flow for long enough that short and long windows
    # converge to nearly the same (high) participation rate -- persistent,
    # but not ACCELERATING relative to its own baseline
    b = BookBuilder()
    est = _accel_est()
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    for i in range(20):
        e = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 1, 800 + i, 10 + i, i * 500))
        b.apply_event(e)
        est.on_event(b, e)
    assert est.n_accelerating_flagged == 0


def test_acceleration_flagged_when_short_window_intensifies_beyond_long_baseline():
    b = BookBuilder()
    est = _accel_est()
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    # phase A: balanced alternating flow, builds up long-window history near 0
    seq = 10
    ts = 0
    for i in range(12):
        side = CanonicalSide.ASK if i % 2 == 0 else CanonicalSide.BID
        e = event(mut(CanonicalAction.TRADE, side, 100.0, 1, 800 + i, seq, ts))
        b.apply_event(e)
        est.on_event(b, e)
        seq += 1
        ts += 500  # ts now at 6000 after phase A
    # phase B: a burst of one-sided (buy) trades -- long enough to push
    # ts past first_trade_ts + long_window_ns (8000) so the long window
    # actually becomes warm, while the short window (2000ns) fills
    # entirely with phase B's buys once phase A drops out of it
    for i in range(14):
        e = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 1, 850 + i, seq, ts))
        b.apply_event(e)
        est.on_event(b, e)
        seq += 1
        ts += 300
    assert est.n_accelerating_flagged > 0


def test_no_acceleration_flagged_below_short_threshold():
    # a mild acceleration (short window becomes somewhat more one-sided
    # than long, but never crosses short_threshold=0.9) must not flag
    b = BookBuilder()
    est = _accel_est(short_threshold=0.9, acceleration_margin=0.05)
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    seq, ts = 10, 0
    for i in range(20):
        # roughly 60/40 buy/sell -- one-sided but never near 0.9
        side = CanonicalSide.ASK if i % 5 != 0 else CanonicalSide.BID
        e = event(mut(CanonicalAction.TRADE, side, 100.0, 1, 800 + i, seq, ts))
        b.apply_event(e)
        est.on_event(b, e)
        seq += 1
        ts += 500
    assert est.n_accelerating_flagged == 0


def test_acceleration_curve_reflects_follow_when_price_continues_with_acceleration_direction():
    b = BookBuilder()
    est = _accel_est(short_window_ns=500, long_window_ns=2000, min_window_volume=1, horizons_ns={"1s": 1_000_000_000})
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    b.apply_event(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))
    seq, ts = 10, 0
    for i in range(6):
        side = CanonicalSide.ASK if i % 2 == 0 else CanonicalSide.BID
        e = event(mut(CanonicalAction.TRADE, side, 100.0, 1, 800 + i, seq, ts))
        b.apply_event(e)
        est.on_event(b, e)
        seq += 1
        ts += 300
    for i in range(4):
        e = event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 1, 850 + i, seq, ts))
        b.apply_event(e)
        est.on_event(b, e)
        seq += 1
        ts += 200
    assert est.n_accelerating_flagged > 0
    # price continues UP after the accelerating (buy) episode
    _reprice(b, est, mid=110.0, seq=seq, ts=ts + 2_000_000_000)
    est.flush()
    curve = est.curve()
    assert curve["1s"] is not None
    assert curve["1s"] > 0
