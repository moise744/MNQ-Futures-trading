"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): continuing the owner-directed KKKKKKK
execution-timeframe investigation, extended to XXX -- WWW's own sibling
construction with a wider, ATR-scaled stop instead of KKKKKKK's own tight
touch-bar-extreme stop. Already established this session
(`XXX_SPEED_OF_APPROACH_EVIDENCE_GATHERING.md`) that KKKKKKK's own frozen
speed filter, applied UNCHANGED to XXX at the ORIGINAL 10-minute hold,
does not cleanly transfer (fast subset p=0.09, no longer decisively
separable from the slow subset). This asks a genuinely different, still
narrowly-scoped question, per the owner's own "stay focused on this near-
miss family, go on until we found something powerful, any hold below 30
minutes" direction: does XXX's own WIDER stop simply need a DIFFERENT
hold period than WWW's own tight stop to let the fast-approach filter's
information content resolve -- rather than assuming the original
10-minute hold is the right one to test the transfer at.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_kkkkkkk_www_fast_approach_bollinger import SPEED_THRESHOLD
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.phase5_hypothesis_xxx_bollinger_atr_stop import ATR_MULT, ATR_WINDOW, BAND_MULT, BAND_WINDOW
from scripts.www_speed_of_approach_evidence_gathering import SPEED_LOOKBACK

HOLD_PERIODS_TO_TEST = list(range(1, 31))
MAX_HOLD = max(HOLD_PERIODS_TO_TEST)


def build_signals_multi_hold(rth: pd.DataFrame, hold_periods: list[int]) -> pd.DataFrame:
    """Mirrors the already-verified WWW/KKKKKKK multi-hold sweep
    (`kkkkkkk_holdperiod_sweep_evidence_gathering.py`) exactly, but uses
    XXX's own ATR-scaled stop instead of the touch-bar-extreme stop --
    every hold-period column computed from the SAME detected touch, for a
    directly comparable sweep."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < max(BAND_WINDOW, ATR_WINDOW) + MAX_HOLD + 2:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        ranges = day_bars["range"].to_numpy()

        roll_mean = pd.Series(closes).rolling(BAND_WINDOW).mean().to_numpy()
        roll_std = pd.Series(closes).rolling(BAND_WINDOW).std().to_numpy()
        upper = roll_mean + BAND_MULT * roll_std
        lower = roll_mean - BAND_MULT * roll_std
        atr = pd.Series(ranges).rolling(ATR_WINDOW).mean().to_numpy()

        last_exit_i = -1
        for i in range(max(BAND_WINDOW, ATR_WINDOW), n):
            if i <= last_exit_i:
                continue
            if i + 1 + MAX_HOLD >= n:
                break
            if np.isnan(upper[i]) or np.isnan(lower[i]) or np.isnan(atr[i]) or atr[i] <= 0:
                continue
            if i < SPEED_LOOKBACK:
                continue

            touch_upper = closes[i] >= upper[i]
            touch_lower = closes[i] <= lower[i]
            if not (touch_upper or touch_lower):
                continue
            direction = -1.0 if touch_upper else 1.0
            speed = abs(closes[i] - closes[i - SPEED_LOOKBACK])
            if speed < SPEED_THRESHOLD:
                continue

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_distance = ATR_MULT * atr[i]
            stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

            row = {"trading_date": d, "signal_bar": i}
            for hold in hold_periods:
                exit_price, exit_reason = None, None
                for k in range(entry_i, entry_i + hold):
                    if direction > 0 and lows[k] <= stop_level:
                        exit_price, exit_reason = stop_level, "stop"
                        break
                    if direction < 0 and highs[k] >= stop_level:
                        exit_price, exit_reason = stop_level, "stop"
                        break
                if exit_price is None:
                    time_exit_i = entry_i + hold - 1
                    exit_price, exit_reason = closes[time_exit_i], "time"
                row[f"ret_{hold}m"] = direction * (exit_price - entry_price)
            rows.append(row)
            last_exit_i = entry_i + MAX_HOLD - 1

    return pd.DataFrame(rows)


def _self_test() -> None:
    n = 60
    closes = np.concatenate([np.full(25, 100.0), np.linspace(100.0, 130.0, 5), np.full(30, 130.0)])
    opens = closes - 0.1
    highs = closes + 0.2
    lows = closes - 0.2
    ranges = highs - lows
    day = pd.DataFrame({
        "trading_date": [date(2024, 1, 2)] * n,
        "open": opens, "high": highs, "low": lows, "close": closes, "range": ranges,
    }, index=pd.date_range("2024-01-02 09:30", periods=n, freq="min"))
    sig = build_signals_multi_hold(day, HOLD_PERIODS_TO_TEST)
    assert len(sig) >= 1, "expected at least one qualifying fast-approach touch"
    row = sig.iloc[0]
    for hold in HOLD_PERIODS_TO_TEST:
        assert pd.notna(row[f"ret_{hold}m"]), f"missing return for {hold}m hold"
    print("Self-test passed.")


def main() -> None:
    _self_test()

    print("Loading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    signals = build_signals_multi_hold(rth, HOLD_PERIODS_TO_TEST)
    print(f"  n={len(signals)} qualifying fast-approach touches (XXX's own ATR-stop construction, dev block)")

    results = []
    for hold in HOLD_PERIODS_TO_TEST:
        ret = signals[f"ret_{hold}m"]
        t, p = stats.ttest_1samp(ret, 0)
        results.append((hold, ret.mean(), ret.std(), p, (ret > 0).mean()))

    print(f"\n{'Hold':>6}{'n':>8}{'mean(pt)':>12}{'std(pt)':>10}{'p':>10}{'win%':>8}")
    for hold, mean, std, p, win in results:
        print(f"{hold:>5}m{len(signals):>8}{mean:>12.4f}{std:>10.4f}{p:>10.4f}{win*100:>7.1f}%")

    print("\nSorted by p-value (best first), top 10:")
    for hold, mean, std, p, win in sorted(results, key=lambda r: r[3])[:10]:
        clears_floor = "CLEARS 0.5pt" if mean > 0.5 else "short of 0.5pt"
        print(f"  {hold}m: mean={mean:+.4f} p={p:.4f} win={win*100:.1f}% ({clears_floor})")


if __name__ == "__main__":
    main()
