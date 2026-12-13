import dataclasses

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.regime import (
    ContinuationRatioEstimator,
    KyleLambdaEstimator,
    PriceResponseEstimator,
    VarianceRatioEstimator,
)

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


# -- ContinuationRatioEstimator ---------------------------------------------


def _trade(side, ts_event, seq):
    # side here is the RESTING side (matching real corpus convention);
    # aggressor is the opposite (engine.features.order_flow.aggressor_side)
    return mut(CanonicalAction.TRADE, side, 100.0, 1, order_id=seq, seq=seq, ts_event=ts_event)


def test_continuation_ratio_all_same_sign_gives_eta_one():
    est = ContinuationRatioEstimator(INSTRUMENT, window_trades=5)
    # resting side BID hit every time -> aggressor sells every time -> constant sign
    for i in range(5):
        est.on_event(event(_trade(CanonicalSide.BID, ts_event=i, seq=i)))
    assert est.is_warm
    assert est.eta == 1.0


def test_continuation_ratio_alternating_sign_gives_eta_zero():
    est = ContinuationRatioEstimator(INSTRUMENT, window_trades=5)
    sides = [CanonicalSide.BID, CanonicalSide.ASK, CanonicalSide.BID, CanonicalSide.ASK, CanonicalSide.BID]
    for i, side in enumerate(sides):
        est.on_event(event(_trade(side, ts_event=i, seq=i)))
    assert est.eta == 0.0


def test_continuation_ratio_not_warm_before_window_filled():
    est = ContinuationRatioEstimator(INSTRUMENT, window_trades=10)
    est.on_event(event(_trade(CanonicalSide.BID, ts_event=0, seq=0)))
    assert not est.is_warm
    assert est.eta == 0.0 or est.eta is None or est.eta == 1.0  # only one pair possible or none yet


# -- VarianceRatioEstimator --------------------------------------------------


def test_variance_ratio_oscillating_prices_are_strongly_mean_reverting():
    # prices oscillate 0,1,0,1,... -> every 2-period return is exactly 0
    # (returns to the same price) while 1-period returns have real
    # variance -> VR must be exactly 0, the strongest possible fade signal.
    est = VarianceRatioEstimator(INSTRUMENT, window_returns=20, k=2)
    prices = [i % 2 for i in range(30)]
    for i, p in enumerate(prices):
        est.on_event(event(mut(CanonicalAction.TRADE, CanonicalSide.BID, float(p), 1, i, i, i)))
    result = est.compute()
    assert result.vr == 0.0


def test_variance_ratio_blocked_persistent_increments_are_trend_favoring():
    # increments come in same-sign blocks of 4 (+1,+1,+1,+1,-1,-1,-1,-1,...)
    # -- positive autocorrelation at short lags -- must give VR > 1.
    est = VarianceRatioEstimator(INSTRUMENT, window_returns=40, k=2)
    price = 0.0
    ts = 0
    block_signs = [1, 1, 1, 1, -1, -1, -1, -1] * 6
    for i, s in enumerate(block_signs):
        price += s
        ts += 1
        est.on_event(event(mut(CanonicalAction.TRADE, CanonicalSide.BID, price, 1, i, i, ts)))
    result = est.compute()
    assert result.vr is not None
    assert result.vr > 1.0


def test_variance_ratio_requires_k_at_least_2():
    import pytest

    with pytest.raises(ValueError):
        VarianceRatioEstimator(INSTRUMENT, window_returns=10, k=1)


def test_variance_ratio_none_before_enough_data():
    est = VarianceRatioEstimator(INSTRUMENT, window_returns=20, k=2)
    est.on_event(event(mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.0, 1, 1, 1, 0)))
    result = est.compute()
    assert result.vr is None
    assert not est.is_warm


# -- PriceResponseEstimator (R(h)) -------------------------------------------


def test_price_response_curve_positive_for_persistent_aggressor_buying():
    b = BookBuilder()
    est = PriceResponseEstimator(INSTRUMENT, horizons_ns={"1s": 1_000_000_000})

    def apply(e):
        b.apply_event(e)
        est.on_event(b, e)

    # seed a two-sided book at mid=100
    apply(event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 900, 1, 0)))
    apply(event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 101.0, 5, 901, 2, 0)))

    # a trade where the resting ASK was hit (side=ASK on the record) ->
    # aggressor bought -> we expect a *positive* R(h) if price then rises
    apply(event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 101.0, 1, 902, 3, 0)))

    # price rises afterward (both sides reprice up together, one event)
    apply(
        event(
            mut(CanonicalAction.MODIFY, CanonicalSide.BID, 104.0, 5, 900, 4, 2_000_000_000),
            mut(CanonicalAction.MODIFY, CanonicalSide.ASK, 106.0, 5, 901, 5, 2_000_000_000),
        )
    )
    est.flush()
    curve = est.curve()
    assert curve["1s"] is not None
    assert curve["1s"] > 0  # aggressor bought, price rose after -> positive response
    assert est.n_observations == 1


# -- KyleLambdaEstimator ------------------------------------------------------


def test_kyle_lambda_recovers_exact_slope_from_noise_free_linear_impact():
    # construct trades where price_change = 3 * signed_size EXACTLY;
    # aggressor side ASK->resting hit means aggressor BOUGHT (signed +),
    # BID->resting hit means aggressor SOLD (signed -). See
    # engine.features.order_flow.aggressor_side for the convention.
    est = KyleLambdaEstimator(INSTRUMENT, window_trades=10)
    lam_true = 3.0
    signed_sizes = [1, -1, 2, -2, 1]
    price = 100.0
    ts = 0
    # seed the first trade (establishes prev_price, contributes no pair)
    est.on_event(event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, price, 1, 900, 0, ts)))
    for i, s in enumerate(signed_sizes):
        price += lam_true * s
        ts += 1
        resting_side = CanonicalSide.ASK if s > 0 else CanonicalSide.BID
        est.on_event(event(mut(CanonicalAction.TRADE, resting_side, price, abs(s), 901 + i, i + 1, ts)))
    result = est.compute()
    assert result.n_observations == len(signed_sizes)
    assert result.lam is not None
    assert abs(result.lam - lam_true) < 1e-9


def test_kyle_lambda_none_before_enough_data():
    est = KyleLambdaEstimator(INSTRUMENT, window_trades=10)
    est.on_event(event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, 100.0, 1, 900, 0, 0)))
    result = est.compute()
    assert result.lam is None
    assert not est.is_warm


def test_kyle_lambda_none_when_flow_has_no_variance():
    # every trade has the same signed size -> Var(x) == 0 -> undefined slope
    est = KyleLambdaEstimator(INSTRUMENT, window_trades=5)
    price = 100.0
    est.on_event(event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, price, 1, 900, 0, 0)))
    for i in range(5):
        price += 1.0
        est.on_event(event(mut(CanonicalAction.TRADE, CanonicalSide.ASK, price, 1, 901 + i, i + 1, i + 1)))
    result = est.compute()
    assert result.lam is None
