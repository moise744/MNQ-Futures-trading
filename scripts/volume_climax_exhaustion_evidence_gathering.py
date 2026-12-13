"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): does a NEW SESSION extreme (a 1-minute bar's own
high/low exceeding every prior bar's own high/low so far TODAY) accompanied
by a genuine VOLUME CLIMAX (that bar's own volume >= 3x its trailing 20-minute
average) predict short-horizon REVERSAL -- the classic "climax volume"/
"blow-off top"/"capitulation bottom" technical concept, applied here as an
original, independently-specified 1-minute intraday construction (RESEARCH_RULES.md
0.25 -- inspiration from general technical-analysis lore, not a
reimplementation of any named source system).

Genuinely distinct from every already-closed MNQ construction using volume:
- H_CCCC (1-minute volume-CONFIRMED directional-bar momentum, threshold
  >=1.5x trailing average) predicted CONTINUATION and found the opposite
  (decisively wrong-signed, reversal) -- but conditioned on a directional
  bar's OWN close-open range, not on making a new SESSION extreme.
- H_DDDD (new-20-minute-extreme on WEAK volume, <=0.8x trailing average,
  "failed breakout" divergence) tested the OPPOSITE volume condition (weak,
  not extreme) against a 20-MINUTE rolling extreme, not the day's own
  running session extreme, and found a clean, weak null.
- Hypothesis M ("Retail-Long Capitulation Reversion") is a completely
  different mechanism (CFTC positioning composition, daily resolution).
No prior MNQ hypothesis conditions on BOTH a genuine session-running
extreme AND a genuine volume climax (a much higher, more literally
"climactic" threshold than CCCC's 1.5x or DDDD's 0.8x) together.

Mechanism (RESEARCH_RULES.md 0.6): a new session extreme reached on dramatically
elevated volume reflects a late, panic-driven rush of participants entering
in the direction of the existing move (FOMO longs at a new high, capitulating
shorts covering, or the reverse) -- exactly the population most likely to be
"the last buyer/seller," exhausting the move rather than confirming it.
Named loser: a trader who sees a fresh, high-volume breakout to a new session
extreme and assumes it confirms genuine momentum, when the sheer size of the
volume spike itself is evidence the move is being driven by exhausted,
late-arriving participants rather than fresh informed demand.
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
TRAILING_WINDOW = 20
VOLUME_CLIMAX_MULT = 3.0
HOLD_MINUTES = 10


def build_signals(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        n = len(day_bars)
        if n < TRAILING_WINDOW + HOLD_MINUTES + 2:
            continue
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()
        vols = day_bars["volume"].to_numpy() if "volume" in day_bars.columns else None
        if vols is None:
            continue
        closes = day_bars["close"].to_numpy()
        opens = day_bars["open"].to_numpy()

        trailing_vol_avg = pd.Series(vols).rolling(TRAILING_WINDOW).mean().shift(1).to_numpy()

        running_high = -np.inf
        running_low = np.inf
        last_exit_i = -1
        for i in range(TRAILING_WINDOW, n):
            # Track running session extremes using bars STRICTLY BEFORE i (causal).
            if i > TRAILING_WINDOW:
                running_high = max(running_high, highs[i - 1])
                running_low = min(running_low, lows[i - 1])
            elif i == TRAILING_WINDOW:
                running_high = highs[:i].max()
                running_low = lows[:i].min()

            if i <= last_exit_i:
                continue
            if i + 1 + HOLD_MINUTES >= n:
                break

            if np.isnan(trailing_vol_avg[i]) or trailing_vol_avg[i] <= 0:
                continue
            vol_ratio = vols[i] / trailing_vol_avg[i]
            if vol_ratio < VOLUME_CLIMAX_MULT:
                continue

            new_high = highs[i] > running_high
            new_low = lows[i] < running_low
            if new_high and not new_low:
                direction = -1.0  # fade the new-high climax -> expect reversal down
            elif new_low and not new_high:
                direction = 1.0  # fade the new-low climax -> expect reversal up
            else:
                continue  # neither, or both (ambiguous) -- skip

            entry_i = i + 1
            entry_price = opens[entry_i]
            target_i = entry_i + HOLD_MINUTES
            exit_price = closes[target_i]
            forward_move = exit_price - entry_price
            aligned_move = direction * forward_move

            rows.append({
                "date": d, "bar_index": i, "direction": direction,
                "vol_ratio": vol_ratio, "aligned_move": aligned_move,
            })
            last_exit_i = target_i

    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary case: a session with an ordinary opening range,
    then a dramatic, high-volume spike to a new session high at bar 25,
    followed by a genuine reversal down -- confirms the signal fires and
    measures the reversal correctly."""
    rows = []
    d = date(2024, 1, 2)
    base_vol = 100.0
    for i in range(60):
        price = 100.0 + 0.01 * i  # a mild, unremarkable uptrend
        vol = base_vol
        if i == 25:
            price_high = 110.0  # a dramatic spike to a new session high
            vol = base_vol * 5.0  # a genuine volume climax
            rows.append({"trading_date": d, "ny_time": i, "open": price, "high": price_high,
                         "low": price - 0.05, "close": price + 0.05, "volume": vol})
        elif i == 26:
            # The reversal: price drops sharply after the climax bar.
            rows.append({"trading_date": d, "ny_time": i, "open": 105.0, "high": 105.2,
                         "low": 95.0, "close": 96.0, "volume": base_vol})
        else:
            rows.append({"trading_date": d, "ny_time": i, "open": price, "high": price + 0.1,
                         "low": price - 0.1, "close": price, "volume": vol})
    rth = pd.DataFrame(rows)
    signals = build_signals(rth)
    assert len(signals) >= 1, f"expected at least 1 signal, got {len(signals)}\n{signals}"
    row = signals.iloc[0]
    assert row["direction"] == -1.0, row["direction"]  # new-high climax -> fade short
    assert row["aligned_move"] > 0, row["aligned_move"]  # reversal down realized (aligned positive)
    print("Self-test passed: volume-climax-at-new-extreme signal fires correctly and measures the reversal.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    signals = build_signals(rth)
    print(f"  n = {len(signals)} qualifying sequential signals")
    print(f"  direction counts: {signals['direction'].value_counts().to_dict()}")

    print(f"\n{'='*90}\nUnconditioned: does a volume-climax-at-new-extreme predict reversal?\n{'='*90}")
    t, p = stats.ttest_1samp(signals["aligned_move"], 0)
    print(f"  mean aligned_move={signals['aligned_move'].mean():+.4f}pt  p={p:.4f}  n={len(signals)}")

    print(f"\n{'='*90}\nYear-by-year robustness\n{'='*90}")
    signals["year"] = pd.to_datetime(signals["date"]).dt.year
    for yr, grp in signals.groupby("year"):
        t, p = stats.ttest_1samp(grp["aligned_move"], 0)
        print(f"  {yr}: n={len(grp)}  mean={grp['aligned_move'].mean():+.4f}pt  p={p:.4f}")


if __name__ == "__main__":
    main()
