import numpy as np
import pandas as pd

from engine.features.corwin_schultz import corwin_schultz_spread


def test_zero_range_bars_produce_zero_spread():
    # High == Low for every bar -- no range at all, so the estimator's
    # inputs (log(high/low)) are all exactly zero.
    high = pd.Series([100.0, 100.0, 100.0])
    low = pd.Series([100.0, 100.0, 100.0])
    result = corwin_schultz_spread(high, low)
    assert result.iloc[:2].tolist() == [0.0, 0.0]  # last value is NaN (shift(-1) has nothing to pair with)


def test_spread_is_never_negative_even_when_the_raw_estimator_would_be():
    # A large jump between adjacent bars can drive the raw Corwin-Schultz
    # alpha negative -- the module's own documented floor-at-zero convention
    # must hold regardless.
    high = pd.Series([100.0, 500.0, 100.0, 100.0])
    low = pd.Series([99.0, 499.0, 99.0, 99.0])
    result = corwin_schultz_spread(high, low)
    assert (result.dropna() >= 0.0).all()


def test_wider_high_low_range_produces_a_larger_spread_estimate():
    narrow_high, narrow_low = pd.Series([100.0, 100.1, 100.0]), pd.Series([99.9, 99.8, 99.9])
    wide_high, wide_low = pd.Series([105.0, 105.5, 105.0]), pd.Series([95.0, 94.5, 95.0])
    narrow = corwin_schultz_spread(narrow_high, narrow_low).iloc[0]
    wide = corwin_schultz_spread(wide_high, wide_low).iloc[0]
    assert wide > narrow
