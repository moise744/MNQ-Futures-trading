import pytest

from engine.features.fill_bracket import limit_order_fill_bracket, stop_order_fill_bracket


def test_buy_stop_not_triggered_when_bar_never_reaches_it():
    b = stop_order_fill_bracket(open_=100.0, high=104.0, low=99.0, close=103.0, trigger_price=105.0, side=1)
    assert b.triggered is False
    assert b.best_case is None and b.worst_case is None


def test_buy_stop_triggered_mid_bar_without_a_gap_brackets_trigger_to_high():
    b = stop_order_fill_bracket(open_=100.0, high=106.0, low=99.0, close=105.0, trigger_price=105.0, side=1)
    assert b.triggered is True
    assert b.gapped is False
    assert b.best_case == 105.0   # ideal: filled exactly at the trigger
    assert b.worst_case == 106.0  # worst realistic: ran to the bar's high before actually filling


def test_buy_stop_gapped_open_anchors_best_case_to_the_open_not_the_trigger():
    # Price opened ABOVE the trigger -- a fill exactly at the trigger price never happened at all.
    b = stop_order_fill_bracket(open_=107.0, high=110.0, low=106.5, close=109.0, trigger_price=105.0, side=1)
    assert b.triggered is True
    assert b.gapped is True
    assert b.best_case == 107.0   # the open itself, not the (never-traded) trigger price
    assert b.worst_case == 110.0


def test_sell_stop_is_the_mirror_image_of_buy_stop():
    b = stop_order_fill_bracket(open_=100.0, high=101.0, low=94.0, close=95.0, trigger_price=95.0, side=-1)
    assert b.triggered is True
    assert b.gapped is False
    assert b.best_case == 95.0
    assert b.worst_case == 94.0  # worst for a sell = lower, i.e. the bar's low

    gapped = stop_order_fill_bracket(open_=93.0, high=93.5, low=90.0, close=91.0, trigger_price=95.0, side=-1)
    assert gapped.gapped is True
    assert gapped.best_case == 93.0
    assert gapped.worst_case == 90.0


def test_exact_touch_collapses_the_bracket_to_a_single_point():
    # High == trigger exactly (barely touched, no room to run further within the bar).
    b = stop_order_fill_bracket(open_=100.0, high=105.0, low=99.0, close=104.0, trigger_price=105.0, side=1)
    assert b.triggered is True
    assert b.best_case == b.worst_case == 105.0


def test_stop_order_rejects_invalid_side():
    with pytest.raises(ValueError):
        stop_order_fill_bracket(open_=100.0, high=101.0, low=99.0, close=100.0, trigger_price=100.0, side=0)


def test_limit_order_fills_at_exactly_the_limit_price_no_slippage_bracket():
    filled = limit_order_fill_bracket(high=101.0, low=98.5, limit_price=99.0, side=1)
    assert filled.triggered is True
    assert filled.best_case == filled.worst_case == 99.0  # a limit order never fills worse than its limit

    not_filled = limit_order_fill_bracket(high=101.0, low=99.5, limit_price=99.0, side=1)
    assert not_filled.triggered is False
    assert not_filled.best_case is None and not_filled.worst_case is None


def test_limit_order_sell_side_mirrors_buy_side():
    filled = limit_order_fill_bracket(high=110.0, low=105.0, limit_price=108.0, side=-1)
    assert filled.triggered is True
    assert filled.best_case == filled.worst_case == 108.0


def test_limit_order_rejects_invalid_side():
    with pytest.raises(ValueError):
        limit_order_fill_bracket(high=101.0, low=99.0, limit_price=100.0, side=2)
