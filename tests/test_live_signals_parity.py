"""Parity coverage for engine/live_signals.py -- the live, bar-by-bar
decision functions for MNQ_CAA1 (+ overnight-range filter) and
XAUUSD_ARLB1 (+ Asian-range filter), built after both candidates' own
research-only whole-block-quantile thresholds were found and fixed
(RESEARCH_RULES.md v22.227-229).

This is the concrete "one feature library, one decision function"
check (Part II Sec II.10) available in an offline research environment
with no live feed connected yet: confirm the causal helper functions
inside `engine/live_signals.py` reproduce a signal population of the
right order of magnitude relative to the already-reported causal
-verification work, AND confirm the actual bar-by-bar
`mnq_caa1_signal`/`xauusd_arlb1_signal` wrapper functions -- the ones a
genuine live loop would call once per new bar -- agree EXACTLY with
that same vectorized ground truth AT THE PRECISE BAR TIMESTAMP where an
event does or does not occur, on a representative sample of real
historical bars, not merely "look right" on inspection.

Marked slow (loads and processes the full multi-year 1-minute corpus
for each instrument); expected to take tens of seconds, in line with
several other tests in this suite that load full corpora.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from engine.corpus import load_continuous_front_month
from engine.live_signals import (
    find_absorption_tests_causal,
    mnq_caa1_causal_orange_threshold,
    mnq_caa1_causal_vol_threshold,
    mnq_caa1_signal,
    xauusd_arlb1_causal_asian_threshold,
    xauusd_arlb1_signal,
)
from engine.xauusd_corpus import load_range as load_xauusd_range
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range
from xauusd_arlb1_asian_range_conditioning_evidence_gathering import build_asian_range_ratio
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled

MIN_HISTORY_BARS = 100 * 390  # ~100 trading days of 1-minute bars, enough for both causal windows


@pytest.fixture(scope="module")
def mnq_ground_truth():
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    daily_hi = rth.groupby("trade_date")["high"].max()
    daily_lo = rth.groupby("trade_date")["low"].min()
    dates_sorted = sorted(daily_hi.index)
    prior_hi = {d: np.nan for d in dates_sorted}
    prior_lo = {d: np.nan for d in dates_sorted}
    for i in range(1, len(dates_sorted)):
        prior_hi[dates_sorted[i]] = daily_hi[dates_sorted[i - 1]]
        prior_lo[dates_sorted[i]] = daily_lo[dates_sorted[i - 1]]
    rth["prior_day_high"] = rth["trade_date"].map(prior_hi)
    rth["prior_day_low"] = rth["trade_date"].map(prior_lo)

    vol_avg = rth["volume"].rolling(20 * 390, min_periods=390).mean().shift(1)
    rth["vol_ratio"] = rth["volume"] / vol_avg
    vol_thresh = mnq_caa1_causal_vol_threshold(rth["vol_ratio"])
    evaluated = find_absorption_tests_causal(rth, vol_thresh)

    orange = build_daily_overnight_range(full, rth)
    orange["orange_avg20"] = orange["overnight_range"].shift(1).rolling(20).mean()
    daily_orange_ratio = orange["overnight_range"] / orange["orange_avg20"]
    orange_thresh = mnq_caa1_causal_orange_threshold(daily_orange_ratio)

    evaluated["trade_date_ts"] = pd.to_datetime(evaluated["trade_date"])
    evaluated["orange_ratio"] = evaluated["trade_date_ts"].map(daily_orange_ratio)
    evaluated["orange_cutoff"] = evaluated["trade_date_ts"].map(orange_thresh)
    evaluated["qualifies"] = (
        (evaluated["test_dir"] != 0)
        & evaluated["orange_ratio"].notna()
        & evaluated["orange_cutoff"].notna()
        & (evaluated["orange_ratio"] <= evaluated["orange_cutoff"])
    )
    return rth, daily_orange_ratio, evaluated


def test_mnq_ground_truth_signal_count_matches_reported_order_of_magnitude(mnq_ground_truth):
    _, _, evaluated = mnq_ground_truth
    n = int(evaluated["qualifies"].sum())
    # v22.228's own 90-day-window report: 217 dev + 242 validation = 459 events (2020-2025,
    # computed per-block); this fixture computes one continuous rolling series across all 6
    # years, so an exact match isn't expected, but the count must be in the same ballpark.
    assert 350 <= n <= 600


def test_mnq_caa1_signal_matches_vectorized_ground_truth_at_exact_bar_timestamps(mnq_ground_truth):
    rth, daily_orange_ratio, evaluated = mnq_ground_truth
    eligible = evaluated.iloc[MIN_HISTORY_BARS:]

    qualifying_idx = eligible.index[eligible["qualifies"]]
    non_qualifying_idx = eligible.index[~eligible["qualifies"]]

    rng = np.random.default_rng(42)
    sample_pos = rng.choice(len(qualifying_idx), size=min(10, len(qualifying_idx)), replace=False)
    sample_qualifying = qualifying_idx[sample_pos]
    sample_non_qualifying = rng.choice(non_qualifying_idx, size=10, replace=False)

    checked = 0
    for ts in list(sample_qualifying) + list(sample_non_qualifying):
        pos = rth.index.get_loc(ts)
        window = rth.iloc[max(0, pos - MIN_HISTORY_BARS + 1): pos + 1][["open", "high", "low", "close", "volume"]]
        sig = mnq_caa1_signal(window, daily_orange_ratio)

        expected_row = evaluated.loc[ts]
        if not expected_row["qualifies"]:
            assert sig is None, f"expected no signal at {ts}, got {sig}"
        else:
            assert sig is not None, f"expected a signal at {ts}, got None"
            assert sig.direction == int(expected_row["test_dir"])
            assert sig.timestamp == ts
        checked += 1
    assert checked == 20


@pytest.fixture(scope="module")
def xauusd_ground_truth():
    full = load_xauusd_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)
    asian_ratio = build_asian_range_ratio(labeled)
    asian_thresh = xauusd_arlb1_causal_asian_threshold(asian_ratio)

    tokyo = labeled[labeled["session"] == "tokyo"]
    asian_hi = tokyo.groupby("utc_date")["high"].max()
    asian_lo = tokyo.groupby("utc_date")["low"].min()

    london = labeled[labeled["session"] == "london"].copy()
    london["asian_hi"] = london["utc_date"].map(asian_hi)
    london["asian_lo"] = london["utc_date"].map(asian_lo)
    closes = london["close"].to_numpy()
    ahi, alo = london["asian_hi"].to_numpy(), london["asian_lo"].to_numpy()
    dates = london["utc_date"].to_numpy()
    broke_up_today, broke_down_today = set(), set()
    direction = np.zeros(len(london), dtype=int)
    for i in range(len(london)):
        if np.isnan(ahi[i]):
            continue
        d = dates[i]
        if closes[i] > ahi[i] and d not in broke_up_today:
            direction[i] = 1
            broke_up_today.add(d)
        elif closes[i] < alo[i] and d not in broke_down_today:
            direction[i] = -1
            broke_down_today.add(d)
    london["break_dir"] = direction

    london["utc_date_ts"] = pd.to_datetime(london["utc_date"])
    london["asian_ratio"] = london["utc_date_ts"].map(asian_ratio)
    london["asian_cutoff"] = london["utc_date_ts"].map(asian_thresh)
    london["qualifies"] = (
        (london["break_dir"] != 0)
        & london["asian_ratio"].notna()
        & london["asian_cutoff"].notna()
        & (london["asian_ratio"] <= london["asian_cutoff"])
    )
    return london, asian_ratio, asian_hi, asian_lo


def test_xauusd_ground_truth_signal_count_matches_reported_order_of_magnitude(xauusd_ground_truth):
    london, _, _, _ = xauusd_ground_truth
    n = int(london["qualifies"].sum())
    # v22.229's own 90-day-window report: 366 dev + 408 validation = 774 events (2020-2025)
    assert 600 <= n <= 950


def test_xauusd_arlb1_signal_matches_vectorized_ground_truth_at_exact_bar_timestamps(xauusd_ground_truth):
    london, asian_ratio, asian_hi, asian_lo = xauusd_ground_truth
    eligible = london.iloc[100:]  # skip the first ~100 London bars for causal-window warm-up

    qualifying_idx = eligible.index[eligible["qualifies"]]
    non_qualifying_idx = eligible.index[~eligible["qualifies"]]

    rng = np.random.default_rng(7)
    sample_pos = rng.choice(len(qualifying_idx), size=min(10, len(qualifying_idx)), replace=False)
    sample_qualifying = qualifying_idx[sample_pos]
    sample_non_qualifying = rng.choice(non_qualifying_idx, size=10, replace=False)

    checked = 0
    for ts in list(sample_qualifying) + list(sample_non_qualifying):
        d = london.loc[ts, "utc_date"]
        if d not in asian_hi.index or d not in asian_lo.index or pd.isna(asian_hi.loc[d]) or pd.isna(asian_lo.loc[d]):
            continue
        day_so_far = london[(london["utc_date"] == d) & (london.index <= ts)]
        already_up = bool(day_so_far["break_dir"].iloc[:-1].eq(1).any())
        already_down = bool(day_so_far["break_dir"].iloc[:-1].eq(-1).any())
        window = day_so_far[["open", "high", "low", "close", "volume"]]

        sig = xauusd_arlb1_signal(window, float(asian_hi.loc[d]), float(asian_lo.loc[d]), already_up, already_down,
                                   asian_ratio, pd.Timestamp(d))

        expected_row = london.loc[ts]
        if not expected_row["qualifies"]:
            assert sig is None, f"expected no signal at {ts}, got {sig}"
        else:
            assert sig is not None, f"expected a signal at {ts}, got None"
            assert sig.direction == -int(expected_row["break_dir"])
            assert sig.timestamp == ts
        checked += 1
    assert checked == 20
