"""Live, causally-implementable decision functions for this program's own
two currently-healthiest candidates -- `MNQ_CAA1` (+ overnight-range
entry filter) and `XAUUSD_ARLB1` (+ Asian-range entry filter).

Built after both candidates' own research-only whole-block-quantile
thresholds were found and fixed (RESEARCH_RULES.md v22.227-229): every threshold
here uses ONLY a trailing rolling window ending strictly before the
current bar -- exactly the causal form independently verified to
reproduce each candidate's own original research findings, in sign and
(with only one disclosed near-miss cell out of 36 tested across both
candidates) significance.

**One feature library, one decision function** (RESEARCH_RULES.md Part II Sec
II.10): these are the SAME functions a genuine live/paper trading loop
would call bar by bar once a real feed is connected, and the SAME
functions `tests/test_live_signals_parity.py` calls over the full
historical corpus to confirm they reproduce the exact signal population
(count, timestamps, directions) already found by the standalone
causal-verification scripts -- the strongest currently-available proxy
for "tested identically in backtest and live" available in an offline
research environment with no live feed connection yet.

**Window choices, disclosed as engineering judgment, not re-derived
evidence**: each candidate's own causal-verification work (v22.227-229)
tested 2-3 window choices per threshold and found the effect sign
-consistent and mostly significant across all of them. The specific
windows canonicalized here (chosen for having shown clean, consistent
significance across both dev and validation blocks in that work) are:
MNQ_CAA1 volume threshold = 40 trading days; MNQ_CAA1 overnight-range
filter = 90 trading days; XAUUSD_ARLB1 Asian-range filter = 90 trading
days. A live deployment could reasonably use any of the other verified
windows instead -- this is a specific, disclosed choice, not the only
one shown to work.

**Neither candidate has cleared this program's own SUPPORTED bar**
(both remain PROMISING/EXPLORATORY, RESEARCH_RULES.md Sec 23) and neither has
been re-registered under these causal thresholds specifically -- this
module exists to make eventual deployment READY, not to imply
deployment is DECIDED, which remains the owner's own Stage 3 call
(Part II Sec II.9).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import numpy as np
import pandas as pd

TRADING_DAY_MINUTES = 390

# ---------------------------------------------------------------------------
# MNQ_CAA1 (+ overnight-range filter)
# ---------------------------------------------------------------------------

MNQ_VOL_WINDOW_DAYS = 40
MNQ_ORANGE_WINDOW_DAYS = 90
MNQ_HIGH_VOLUME_TERCILE = 2 / 3
MNQ_TOLERANCE_FRACTION = 0.10
MNQ_ORANGE_AVG_WINDOW_DAYS = 20  # matches build_daily_overnight_range's own ADR_WINDOW


@dataclass(frozen=True)
class Signal:
    instrument: str
    timestamp: pd.Timestamp
    direction: int  # +1 long, -1 short
    entry_price: float
    mechanism: str


def find_absorption_tests_causal(rth: pd.DataFrame, vol_thresh_series: pd.Series) -> pd.DataFrame:
    """The canonical, causally-implementable form of MNQ_CAA1's own event
    detection (`mnq_absorption_near_objective_level_evidence_gathering.
    find_absorption_tests`), with the single change verified in
    v22.227: the high-volume threshold is a PER-BAR, already-causal
    series (a trailing rolling quantile, shifted) rather than a single
    whole-block scalar computed with knowledge of the entire block.

    `rth` must already carry `trade_date`, `prior_day_high`,
    `prior_day_low` (see `mnq_liquidity_sweep_failure_reclaim_
    evidence_gathering.build_prior_day_levels`) and `vol_ratio` (see
    `mnq_absorption_near_objective_level_evidence_gathering.
    compute_vol_ratio`) columns. Returns `rth` with an added
    `test_dir` column: +1 = resistance test (a long/continuation
    signal), -1 = support test (a short/continuation signal), 0 = no
    event on that bar.
    """
    rth = rth.copy()
    prior_range = rth["prior_day_high"] - rth["prior_day_low"]
    tol = prior_range * MNQ_TOLERANCE_FRACTION

    highs, lows = rth["high"].to_numpy(), rth["low"].to_numpy()
    phi, plo = rth["prior_day_high"].to_numpy(), rth["prior_day_low"].to_numpy()
    tol_arr = tol.to_numpy()
    vol_ratio = rth["vol_ratio"].to_numpy()
    vol_thresh = vol_thresh_series.to_numpy()
    dates = rth["trade_date"].to_numpy()

    tested_res_today, tested_sup_today = set(), set()
    test_dir = np.zeros(len(rth), dtype=int)

    for i in range(len(rth)):
        if np.isnan(phi[i]) or np.isnan(tol_arr[i]) or np.isnan(vol_ratio[i]) or np.isnan(vol_thresh[i]):
            continue
        if vol_ratio[i] < vol_thresh[i]:
            continue
        d = dates[i]
        if (phi[i] - tol_arr[i]) <= highs[i] < phi[i] and d not in tested_res_today:
            test_dir[i] = 1
            tested_res_today.add(d)
        if plo[i] < lows[i] <= (plo[i] + tol_arr[i]) and d not in tested_sup_today:
            test_dir[i] = -1
            tested_sup_today.add(d)

    rth["test_dir"] = test_dir
    return rth


def mnq_caa1_causal_vol_threshold(vol_ratio: pd.Series, window_days: int = MNQ_VOL_WINDOW_DAYS) -> pd.Series:
    """Causal trailing rolling quantile of `vol_ratio` (a 1-minute-bar
    series), shifted so only bars strictly before the current one
    contribute. Matches v22.227's own verified construction."""
    window_min = window_days * TRADING_DAY_MINUTES
    return vol_ratio.rolling(window_min, min_periods=window_min).quantile(MNQ_HIGH_VOLUME_TERCILE).shift(1)


def mnq_caa1_causal_orange_threshold(daily_orange_ratio: pd.Series, window_days: int = MNQ_ORANGE_WINDOW_DAYS) -> pd.Series:
    """Causal trailing rolling LOW-tercile cutoff of the daily
    overnight-range ratio series, shifted by one day. Matches v22.228's
    own verified construction."""
    return daily_orange_ratio.rolling(window_days, min_periods=window_days).quantile(1 / 3).shift(1)


def mnq_caa1_signal(rth_bars: pd.DataFrame, daily_orange_ratio: pd.Series) -> Optional[Signal]:
    """Evaluate the LAST bar of `rth_bars` for an MNQ_CAA1 (+ overnight
    -range filter) entry signal.

    `rth_bars`: ascending-DatetimeIndex 1-minute RTH OHLCV DataFrame
    (columns open/high/low/close/volume), covering at least the trailing
    `MNQ_VOL_WINDOW_DAYS` + 1 trading days through the current bar --
    supplying enough history is the caller's own responsibility.
    `daily_orange_ratio`: a Series indexed by trade date (see
    `mnq_overnight_range_rth_volatility_evidence_gathering.
    build_daily_overnight_range`, already-causal ratio) covering at
    least the trailing `MNQ_ORANGE_WINDOW_DAYS` + 1 trading days
    including today.

    Returns a `Signal` (direction = the continuation/test direction) if
    the last bar is a qualifying absorption-test event AND today's own
    overnight-range ratio is below the causal LOW-tercile cutoff; else
    `None`.
    """
    bars = rth_bars.copy()
    # trade_date and prior-day-level construction match `mnq_liquidity_sweep_failure_reclaim_
    # evidence_gathering.build_prior_day_levels` exactly (a plain date, dict-based prior-day
    # lookup) -- reproduced here rather than imported to keep engine/ free of a scripts/ dependency.
    bars["trade_date"] = bars.index.date
    daily_hi = bars.groupby("trade_date")["high"].max()
    daily_lo = bars.groupby("trade_date")["low"].min()
    dates_sorted = sorted(daily_hi.index)
    prior_hi = {d: np.nan for d in dates_sorted}
    prior_lo = {d: np.nan for d in dates_sorted}
    for i in range(1, len(dates_sorted)):
        prior_hi[dates_sorted[i]] = daily_hi[dates_sorted[i - 1]]
        prior_lo[dates_sorted[i]] = daily_lo[dates_sorted[i - 1]]
    bars["prior_day_high"] = bars["trade_date"].map(prior_hi)
    bars["prior_day_low"] = bars["trade_date"].map(prior_lo)

    # vol_ratio construction matches `mnq_absorption_near_objective_level_evidence_gathering.
    # compute_vol_ratio` exactly (causal trailing ~20-trading-day volume baseline).
    vol_avg = bars["volume"].rolling(20 * TRADING_DAY_MINUTES, min_periods=TRADING_DAY_MINUTES).mean().shift(1)
    bars["vol_ratio"] = bars["volume"] / vol_avg
    vol_thresh_series = mnq_caa1_causal_vol_threshold(bars["vol_ratio"])

    evaluated = find_absorption_tests_causal(bars, vol_thresh_series)
    last = evaluated.iloc[-1]
    if last["test_dir"] == 0:
        return None

    today = pd.Timestamp(last["trade_date"])  # daily_orange_ratio is Timestamp-indexed (build_daily_overnight_range)
    orange_thresh = mnq_caa1_causal_orange_threshold(daily_orange_ratio)
    if today not in daily_orange_ratio.index or today not in orange_thresh.index:
        return None
    today_ratio = daily_orange_ratio.loc[today]
    today_cutoff = orange_thresh.loc[today]
    if pd.isna(today_ratio) or pd.isna(today_cutoff) or today_ratio > today_cutoff:
        return None  # not a LOW-overnight-range day -- filter excludes this signal

    return Signal(instrument="MNQ", timestamp=evaluated.index[-1], direction=int(last["test_dir"]),
                  entry_price=float(last["close"]), mechanism="MNQ_CAA1+overnight_range_filter")


# ---------------------------------------------------------------------------
# XAUUSD_ARLB1 (+ Asian-range filter)
# ---------------------------------------------------------------------------

XAU_ASIAN_WINDOW_DAYS = 90


def xauusd_arlb1_causal_asian_threshold(daily_asian_ratio: pd.Series, window_days: int = XAU_ASIAN_WINDOW_DAYS) -> pd.Series:
    """Causal trailing rolling LOW-tercile cutoff of the daily Asian
    -range ratio series, shifted by one day. Matches v22.229's own
    verified construction."""
    return daily_asian_ratio.rolling(window_days, min_periods=window_days).quantile(1 / 3).shift(1)


def xauusd_arlb1_signal(london_bars: pd.DataFrame, asian_hi: float, asian_lo: float, already_broke_up: bool,
                         already_broke_down: bool, daily_asian_ratio: pd.Series, today: pd.Timestamp) -> Optional[Signal]:
    """Evaluate the LAST bar of `london_bars` (today's own London
    -session bars so far) for an XAUUSD_ARLB1 (+ Asian-range filter)
    entry signal.

    `asian_hi`/`asian_lo`: today's own already-complete Asian/Tokyo
    session high/low (a same-day, already-known quantity by the time
    London opens -- confirmed genuinely causal at v22.101, no rolling
    window needed for this part). `already_broke_up`/`already_broke_down`:
    whether today's own London session has already fired a breakout in
    that direction (the base construction fires at most once per
    direction per day -- caller tracks this state across the session).
    `daily_asian_ratio`: a Series indexed by UTC date (see
    `xauusd_arlb1_asian_range_conditioning_evidence_gathering.
    build_asian_range_ratio`, already-causal ratio) covering at least
    the trailing `XAU_ASIAN_WINDOW_DAYS` + 1 days including today.

    Returns a `Signal` (direction = the FADE direction, i.e. the
    negative of the breakout's own direction, matching `XAUUSD_ARLB1`'s
    own established convention) if the last bar is a qualifying,
    not-yet-fired breakout AND today's own Asian-range ratio is below
    the causal LOW-tercile cutoff; else `None`.
    """
    if np.isnan(asian_hi) or np.isnan(asian_lo):
        return None
    last = london_bars.iloc[-1]
    break_dir = 0
    if last["close"] > asian_hi and not already_broke_up:
        break_dir = 1
    elif last["close"] < asian_lo and not already_broke_down:
        break_dir = -1
    if break_dir == 0:
        return None

    asian_thresh = xauusd_arlb1_causal_asian_threshold(daily_asian_ratio)
    if today not in daily_asian_ratio.index or today not in asian_thresh.index:
        return None
    today_ratio = daily_asian_ratio.loc[today]
    today_cutoff = asian_thresh.loc[today]
    if pd.isna(today_ratio) or pd.isna(today_cutoff) or today_ratio > today_cutoff:
        return None  # not a NARROW-Asian-range day -- filter excludes this signal

    return Signal(instrument="XAUUSD", timestamp=london_bars.index[-1], direction=-break_dir,
                  entry_price=float(last["close"]), mechanism="XAUUSD_ARLB1+asian_range_filter")
