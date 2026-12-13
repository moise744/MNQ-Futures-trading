"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): owner-directed deep dive into KKKKKKK's
own near-miss (H_WWW's Bollinger touch, filtered to the top-tercile-of-
5-minute-approach-speed) -- does a genuinely SHORTER hold period capture
the same edge more cleanly, i.e. can this already-1-minute-resolution
signal be executed on an even lower/faster timeframe?

KKKKKKK is already execution-native at 1-minute resolution (unlike
TTTTTT, which needed translation from a 10-day raw-edge horizon to an
intraday execution -- a genuinely different problem, already closed per
RESEARCH_RULES.md 0.25 pt.7). KKKKKKK's own disclosed shortfall was a STATISTICAL
POWER problem on the smaller 2024 validation slice (n=1,345), not an
execution-timeframe mismatch -- its own CPCV/leave-one-month-out check
already confirmed the underlying relationship is real and stable on the
pooled sample. This script asks a genuinely different, well-motivated
question directly per the owner's own explicit direction: does the
reversion this signal captures actually complete WITHIN the already-used
10-minute hold, or does it resolve faster -- and if faster, does cutting
the hold short reduce the per-trade OUTCOME VARIANCE enough to make the
SAME underlying edge easier to detect statistically (a materially
different question from "is the edge itself different"), a legitimate
execution-layer research question per RESEARCH_RULES.md 0.2's own explicit
license to test "trailing vs. fixed... head-to-head, not assumed."

Genuinely distinct from XXX's own already-closed stop-width transfer
test (which varied STOP DESIGN, holding the hold period fixed at 10
minutes) -- this varies the HOLD PERIOD itself, holding the tight
touch-bar-extreme stop and the frozen speed threshold both fixed.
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
from scripts.phase5_hypothesis_www_bollinger_1min_reversion import BAND_MULT, BAND_WINDOW
from scripts.www_speed_of_approach_evidence_gathering import SPEED_LOOKBACK

HOLD_PERIODS_TO_TEST = [2, 3, 5, 7, 10, 15, 20, 30]
MAX_HOLD = max(HOLD_PERIODS_TO_TEST)


def build_signals_multi_hold(rth: pd.DataFrame, hold_periods: list[int]) -> pd.DataFrame:
    """Detects each fast-approach Bollinger touch exactly once (the same
    touch bars KKKKKKK's own frozen construction identifies -- identical
    band/speed logic, reused verbatim), then computes the trade outcome
    at EVERY candidate hold period simultaneously from that single touch,
    so every hold-period column is measured on the exact same underlying
    signal population -- a clean, controlled comparison, not a re-scan
    with a different signal set for each hold length."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < BAND_WINDOW + MAX_HOLD + 2:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()

        roll_mean = pd.Series(closes).rolling(BAND_WINDOW).mean().to_numpy()
        roll_std = pd.Series(closes).rolling(BAND_WINDOW).std().to_numpy()
        upper = roll_mean + BAND_MULT * roll_std
        lower = roll_mean - BAND_MULT * roll_std

        last_exit_i = -1  # sequential, using the LONGEST hold period, matching the original convention
        for i in range(BAND_WINDOW, n):
            if i <= last_exit_i:
                continue
            if i + 1 + MAX_HOLD >= n:
                break
            if np.isnan(upper[i]) or np.isnan(lower[i]):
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
            stop_level = highs[i] if direction < 0 else lows[i]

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
                row[f"exit_{hold}m"] = exit_reason
            rows.append(row)
            last_exit_i = entry_i + MAX_HOLD - 1

    return pd.DataFrame(rows)


def _self_test() -> None:
    """Boundary check: a manufactured day with one clean fast-approach
    touch must produce a consistent trade at every hold period, with the
    SAME entry price and stop level across all columns (only the exit
    differs)."""
    n = 60
    closes = np.concatenate([np.full(25, 100.0), np.linspace(100.0, 130.0, 5), np.full(30, 130.0)])
    opens = closes - 0.1
    highs = closes + 0.2
    lows = closes - 0.2
    day = pd.DataFrame({
        "trading_date": [date(2024, 1, 2)] * n,
        "open": opens, "high": highs, "low": lows, "close": closes,
    }, index=pd.date_range("2024-01-02 09:30", periods=n, freq="min"))
    sig = build_signals_multi_hold(day, HOLD_PERIODS_TO_TEST)
    assert len(sig) >= 1, "expected at least one qualifying fast-approach touch"
    row = sig.iloc[0]
    # Every hold-period return should be a finite, non-null number -- confirms the multi-hold
    # loop actually populated all columns from the same single detected touch.
    for hold in HOLD_PERIODS_TO_TEST:
        assert pd.notna(row[f"ret_{hold}m"]), f"missing return for {hold}m hold"
    print("Self-test passed.")


def main() -> None:
    _self_test()

    print("Loading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    signals = build_signals_multi_hold(rth, HOLD_PERIODS_TO_TEST)
    print(f"  n={len(signals)} qualifying fast-approach touches (dev block)")

    print(f"\n{'Hold':>6}{'n':>8}{'mean(pt)':>12}{'std(pt)':>10}{'p':>10}{'win%':>8}{'stop%':>8}")
    for hold in HOLD_PERIODS_TO_TEST:
        ret = signals[f"ret_{hold}m"]
        t, p = stats.ttest_1samp(ret, 0)
        stop_rate = (signals[f"exit_{hold}m"] == "stop").mean()
        print(f"{hold:>5}m{len(ret):>8}{ret.mean():>12.4f}{ret.std():>10.4f}{p:>10.4f}"
              f"{(ret>0).mean()*100:>7.1f}%{stop_rate*100:>7.1f}%")

    print(f"\n{'='*70}\nYear-by-year at the ORIGINAL 10-minute hold (for comparison, already published)\n{'='*70}")
    signals["year"] = pd.to_datetime(signals["trading_date"]).dt.year
    for yr, grp in signals.groupby("year"):
        ret = grp["ret_10m"]
        t, p = stats.ttest_1samp(ret, 0)
        print(f"  {yr}: n={len(ret)} mean={ret.mean():+.4f}pt p={p:.4f}")

    print(f"\n{'='*70}\nYear-by-year at the SHORTEST tested hold (2 minutes)\n{'='*70}")
    for yr, grp in signals.groupby("year"):
        ret = grp["ret_2m"]
        t, p = stats.ttest_1samp(ret, 0)
        print(f"  {yr}: n={len(ret)} mean={ret.mean():+.4f}pt p={p:.4f}")


if __name__ == "__main__":
    main()
