"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): the classic "inside bar" breakout pattern -- a
1-minute bar fully contained within the immediately preceding bar's own
high-low range (a momentary consolidation/indecision signature), followed by
the next bar closing beyond that inside bar's own range, predicting
continuation in the breakout's own direction. A well-known, named
price-action pattern (not sourced from the Kathy Lien corpus specifically --
a genuinely original, independently-specified two-bar geometric construction,
RESEARCH_RULES.md 0.25), never tested in this project's MNQ history.

Genuinely distinct from every already-closed MNQ construction:
- H_WWW/XXX/LLLL (Bollinger Band touch) use a 20-period statistical band,
  not a simple two-bar containment relationship.
- H_SSS (volatility-expansion thrust) tests a bar's own range relative to a
  20-bar trailing average, not containment within the single prior bar.
- H_VVV (3-bar streak reversal) tests DIRECTIONAL persistence across 3 bars,
  not a containment-then-breakout geometric pattern.
No prior MNQ hypothesis uses a two-bar high/low containment relationship.

Mechanism (RESEARCH_RULES.md 0.6): an inside bar reflects a genuine, brief pause in
order flow -- neither side able to extend the range -- concentrating both
buy-stop and sell-stop orders just beyond its own narrow range. The first
side to break resolves the standoff and triggers the other side's own
resting stops, fueling continuation. Named loser: a trader fading a
breakout from a narrow consolidation, assuming it is "overextended," when
the pattern's own resolution mechanically favors continuation via resting
stop-order consumption.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
HOLD_MINUTES = 10


def build_signals(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        n = len(day_bars)
        if n < HOLD_MINUTES + 5:
            continue
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        closes = day_bars["close"].to_numpy()
        opens = day_bars["open"].to_numpy()

        last_exit_i = -1
        for i in range(1, n - 1):
            if i <= last_exit_i:
                continue
            # bar i is an inside bar relative to bar i-1
            is_inside = (highs[i] <= highs[i - 1]) and (lows[i] >= lows[i - 1])
            if not is_inside:
                continue
            # bar i+1 (the very next bar) must close beyond bar i's own range to qualify.
            breakout_i = i + 1
            if closes[breakout_i] > highs[i]:
                direction = 1.0
            elif closes[breakout_i] < lows[i]:
                direction = -1.0
            else:
                continue  # no qualifying breakout on the immediately following bar

            entry_i = breakout_i + 1
            if entry_i >= n or entry_i + HOLD_MINUTES >= n:
                break
            entry_price = opens[entry_i]
            stop_level = lows[i] if direction > 0 else highs[i]  # inside bar's own opposite extreme

            exit_price, exit_reason = None, None
            for j in range(entry_i, min(entry_i + HOLD_MINUTES, n - 1) + 1):
                if direction > 0 and lows[j] <= stop_level:
                    exit_price, exit_reason = stop_level, "stop"
                    break
                if direction < 0 and highs[j] >= stop_level:
                    exit_price, exit_reason = stop_level, "stop"
                    break
            if exit_price is None:
                exit_j = min(entry_i + HOLD_MINUTES, n - 1)
                exit_price, exit_reason = closes[exit_j], "time"

            trade_return = direction * (exit_price - entry_price)
            rows.append({"date": d, "bar_index": i, "direction": direction,
                         "trade_return": trade_return, "exit_reason": exit_reason})
            last_exit_i = entry_i + HOLD_MINUTES

    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary case: bar 1 is an inside bar relative to bar 0,
    bar 2 breaks out above bar 1's own high, then price continues up over
    the following 10 minutes -- confirms the signal fires and the
    continuation is measured correctly."""
    rows = []
    d = date(2024, 1, 2)
    schedule = [
        (100.0, 102.0, 98.0, 100.0),   # bar 0: wide range
        (100.0, 100.5, 99.5, 100.2),   # bar 1: inside bar (contained within bar 0's 98-102)
        (100.2, 103.0, 100.0, 102.8),  # bar 2: breaks out above bar 1's high (100.5)
    ]
    for i, (o, h, l, c) in enumerate(schedule):
        rows.append({"trading_date": d, "ny_time": i, "open": o, "high": h, "low": l, "close": c})
    for i in range(3, 20):
        price = 102.8 + (i - 2) * 0.5  # continuation upward
        rows.append({"trading_date": d, "ny_time": i, "open": price, "high": price + 0.2,
                     "low": price - 0.2, "close": price})
    rth = pd.DataFrame(rows)
    signals = build_signals(rth)
    assert len(signals) == 1, f"expected exactly 1 signal, got {len(signals)}\n{signals}"
    row = signals.iloc[0]
    assert row["direction"] == 1.0, row["direction"]
    assert row["trade_return"] > 0, row["trade_return"]
    print("Self-test passed: inside-bar breakout signal fires correctly and measures continuation correctly.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    signals = build_signals(rth)
    print(f"  n = {len(signals)} qualifying sequential signals")
    print(f"  direction counts: {signals['direction'].value_counts().to_dict()}")
    print(f"  exit reasons: {signals['exit_reason'].value_counts().to_dict()}")

    print(f"\n{'='*90}\nUnconditioned: does an inside-bar breakout predict continuation?\n{'='*90}")
    t, p = stats.ttest_1samp(signals["trade_return"], 0)
    print(f"  mean trade_return={signals['trade_return'].mean():+.4f}pt  p={p:.4f}  n={len(signals)}")

    print(f"\n{'='*90}\nYear-by-year robustness\n{'='*90}")
    signals["year"] = pd.to_datetime(signals["date"]).dt.year
    for yr, grp in signals.groupby("year"):
        t, p = stats.ttest_1samp(grp["trade_return"], 0)
        print(f"  {yr}: n={len(grp)}  mean={grp['trade_return'].mean():+.4f}pt  p={p:.4f}")


if __name__ == "__main__":
    main()
