"""D2N live decision functions (frozen rule from RESEARCH_RULES.md v22.433 / v22.456; economics v22.476-477).

RULE (unmodified): on a completed RTH trading day D, if the day's own close is BELOW the prior day's value-area low (prior_val) AND the day's own
close-location value CLV = (close - low)/(high - low) is > 1/3 (a weak, not clean, breakdown), then on the NEXT RTH session go long 1 MNQ contract
at the close of the 10:00 ET minute bar (the 30th one-minute bar of the session, 09:30-09:59 bar index 29) and exit at the last RTH minute close
(15:59 bar). No stop (every fixed-point stop tested hurt, v22.468), no overnight exposure, round-turn cost assumption 1.5 points (validated v22.464).
Pure functions, no I/O: the research (`scripts/mbo_hs_d2n_2026_oos_test.py::d2n_rows_from_profile`) and any live runner share this definition.
STATUS: PROMISING/EXPLORATORY, not registered, no live/paper record yet; Stage 3 is the owner's call."""
from __future__ import annotations

import math

CLV_MIN = 1.0 / 3.0
ENTRY_BAR_INDEX = 29        # 0-based index of the 09:59-10:00 one-minute bar within the RTH session (entry at its close)
COST_POINTS = 1.5
POINT_VALUE_USD = 2.0       # MNQ


def clv(high: float, low: float, close: float) -> float:
    rng = high - low
    return float("nan") if rng <= 0 else (close - low) / rng


def d2n_signal(close: float, high: float, low: float, prior_val: float) -> bool:
    """True if the just-completed day qualifies for a D2N long on the NEXT RTH session."""
    if any(x is None or (isinstance(x, float) and math.isnan(x)) for x in (close, high, low, prior_val)):
        return False
    c = clv(high, low, close)
    if math.isnan(c):
        return False
    return (close < prior_val) and (c > CLV_MIN)


def gross_points(entry_price: float, exit_price: float) -> float:
    return exit_price - entry_price


def net_usd(entry_price: float, exit_price: float, contracts: int = 1) -> float:
    return (gross_points(entry_price, exit_price) - COST_POINTS) * POINT_VALUE_USD * contracts
