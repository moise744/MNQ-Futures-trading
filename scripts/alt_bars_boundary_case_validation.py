"""Boundary-case validation of engine/features/alt_bars.py, per the
standing feedback memory (feedback_verify_via_boundary_case.md): verify
new analytical code via a known synthetic case before trusting it on
real data.

Checks:
1. Volume-bar OHLC aggregation correctness (open=first, high=max,
   low=min, close=last, volume=sum) on a hand-constructed series with a
   known threshold-crossing point.
2. No bar spans across a day boundary (a partial accumulation at day-end
   is discarded, never carried into the next day).
3. Causality: a day's own threshold is a function of TRAILING days only
   -- changing a day's own activity must not change ITS OWN threshold.
4. Dollar-bar and BVC-imbalance-bar construction run without error and
   produce internally consistent OHLC (high >= max(open,close),
   low <= min(open,close)) on a slice of real data.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.alt_bars import build_volume_bars, build_dollar_bars, build_bvc_imbalance_bars, _causal_daily_threshold, _accumulate_bars

FAILS = []


def check(name, cond):
    status = "PASS" if cond else "FAIL"
    print(f"  [{status}] {name}")
    if not cond:
        FAILS.append(name)


def test_synthetic_accumulation():
    print("\n== Test 1: synthetic volume-bar accumulation ==")
    # 2 days, 5 bars/day, known volumes, threshold=10 -> bar closes exactly
    # when cumulative volume hits 10 (bars 1-2: 6+4=10 -> close; day boundary
    # should reset; a leftover partial accumulation at day end is discarded)
    idx = pd.to_datetime([
        "2024-01-01 09:30", "2024-01-01 09:31", "2024-01-01 09:32", "2024-01-01 09:33", "2024-01-01 09:34",
        "2024-01-02 09:30", "2024-01-02 09:31", "2024-01-02 09:32", "2024-01-02 09:33", "2024-01-02 09:34",
    ])
    df = pd.DataFrame({
        "open":   [100, 101, 103, 102, 105, 200, 201, 203, 199, 198],
        "high":   [102, 104, 103, 106, 107, 202, 205, 204, 199, 199],
        "low":    [99, 100, 101, 101, 104, 199, 200, 202, 197, 197],
        "close":  [101, 103, 102, 105, 106, 201, 203, 199, 198, 197],
        "volume": [6, 4, 3, 7, 2, 5, 5, 6, 4, 1],
    }, index=idx)
    threshold = pd.Series(10.0, index=idx)  # fixed threshold for this synthetic test
    bars = _accumulate_bars(df, df["volume"], threshold, signed=False)
    print(bars[["start", "end", "open", "high", "low", "close", "volume", "n_source_bars"]])

    # Day 1: bars 0,1 (vol 6+4=10) -> bar1 closes; bar 2,3 (3+7=10) -> bar2 closes;
    # bar 4 (vol 2) leftover, discarded at day end.
    # Day 2: bars 0,1 (5+5=10) -> bar1 closes; bar 2,3 (6+4=10) -> bar2 closes; bar4(1) discarded.
    check("4 bars produced total (2/day)", len(bars) == 4)
    if len(bars) == 4:
        b1 = bars.iloc[0]
        check("bar1 open = first source bar's open (100)", b1["open"] == 100)
        check("bar1 high = max(102,104) = 104", b1["high"] == 104)
        check("bar1 low = min(99,100) = 99", b1["low"] == 99)
        check("bar1 close = second source bar's close (103)", b1["close"] == 103)
        check("bar1 volume = 6+4 = 10", b1["volume"] == 10)
        check("bar1 n_source_bars = 2", b1["n_source_bars"] == 2)

        b3 = bars.iloc[2]  # first bar of day 2
        check("bar3 (day2 bar1) open = 200 (day boundary reset, not carried from day1's leftover 105)", b3["open"] == 200)
        check("bar3 volume = 5+5 = 10 (day1's leftover 2 was NOT carried in)", b3["volume"] == 10)

    check("no bar's own start/end straddles the day boundary", all(
        pd.Timestamp(s).date() == pd.Timestamp(e).date() for s, e in zip(bars["start"], bars["end"])
    ))


def test_causal_threshold():
    print("\n== Test 2: threshold causality ==")
    # 25 trading days, daily volume = day_number * 100 (so trailing-20-day
    # average as of day 25 should be mean(days 5..24) = ... ), window=20.
    dates = pd.date_range("2024-01-01", periods=25, freq="B")
    daily_vol = pd.Series([float((i + 1) * 100) for i in range(25)], index=dates)
    # Build a minimal rth-like index: one bar per day at a fixed time, so
    # trade_dates map cleanly.
    rth_idx = pd.DatetimeIndex([d + pd.Timedelta(hours=9, minutes=30) for d in dates])
    rth = pd.DataFrame({"open": 1, "high": 1, "low": 1, "close": 1, "volume": daily_vol.to_numpy()}, index=rth_idx)

    thr = _causal_daily_threshold(rth, daily_vol, window_days=20, target_bars_per_day=1.0)
    thr.index = rth_idx  # align back for indexing by position

    # Day 25 (index 24)'s own threshold should be trailing mean of days 5..24
    # (i.e. the 20 days immediately before day 25, shift(1) applied) = mean of
    # daily_vol values at positions 4..23 (0-indexed) = mean(500..2400 step100)
    expected_day25 = np.mean([(i + 1) * 100 for i in range(4, 24)])
    actual_day25 = thr.iloc[24]
    check(f"day-25 threshold = trailing 20-day mean of days 5-24 (expected {expected_day25:.1f}, got {actual_day25:.1f})",
          abs(actual_day25 - expected_day25) < 1e-6)

    # Causality: change day 25's own volume; day 25's own threshold must NOT change
    daily_vol_mod = daily_vol.copy()
    daily_vol_mod.iloc[24] = 999999.0
    rth_mod = rth.copy()
    rth_mod["volume"] = daily_vol_mod.to_numpy()
    thr_mod = _causal_daily_threshold(rth_mod, daily_vol_mod, window_days=20, target_bars_per_day=1.0)
    thr_mod.index = rth_idx
    check("changing day 25's OWN volume does not change day 25's OWN threshold (no lookahead)",
          abs(thr_mod.iloc[24] - actual_day25) < 1e-6)

    # First 20 days should have NaN threshold (not enough trailing history)
    check("days 1-20 have NaN threshold (insufficient trailing window)", thr.iloc[:20].isna().all())


def test_real_data_smoke():
    print("\n== Test 3: real-data smoke test (dollar bars + BVC-imbalance bars) ==")
    from engine.corpus import load_continuous_front_month
    from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    # small slice for speed
    slice_rth = rth[(rth.index.date >= pd.Timestamp("2024-01-01").date()) & (rth.index.date <= pd.Timestamp("2024-03-31").date())]

    vbars = build_volume_bars(slice_rth, window_days=20, target_bars_per_day=60)
    dbars = build_dollar_bars(slice_rth, window_days=20, target_bars_per_day=60)
    ibars = build_bvc_imbalance_bars(slice_rth, window_days=20, target_bars_per_day=60)

    for name, bars in [("volume", vbars), ("dollar", dbars), ("BVC-imbalance", ibars)]:
        print(f"  {name} bars: n={len(bars)}")
        check(f"{name} bars: n > 0", len(bars) > 0)
        if len(bars):
            check(f"{name} bars: high >= max(open,close) always", (bars["high"] >= bars[["open", "close"]].max(axis=1)).all())
            check(f"{name} bars: low <= min(open,close) always", (bars["low"] <= bars[["open", "close"]].min(axis=1)).all())
            check(f"{name} bars: volume > 0 always", (bars["volume"] > 0).all())
            check(f"{name} bars: end index is monotonically increasing", bars.index.is_monotonic_increasing)


def main():
    test_synthetic_accumulation()
    test_causal_threshold()
    test_real_data_smoke()
    print(f"\n{'=' * 60}\n{'ALL CHECKS PASSED' if not FAILS else f'{len(FAILS)} CHECK(S) FAILED: ' + str(FAILS)}\n{'=' * 60}")
    if FAILS:
        sys.exit(1)


if __name__ == "__main__":
    main()
