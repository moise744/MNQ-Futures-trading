"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the already-validated "speed of
approach" filter (KKKKKKK, robust per its own CPCV/leave-one-month-out
check) transfer, WITHOUT any modification, to Hypothesis XXX -- WWW's
own sibling construction that isolates STOP WIDTH (an ATR-scaled stop)
rather than KKKKKKK's own touch-bar-extreme stop?

Genuinely distinct question from KKKKKKK itself: does the fast-approach
concentration effect depend on WWW's own specific tight stop, or does it
generalize across a materially different stop design for the identical
underlying Bollinger-touch signal? This directly parallels the already-
established WWW->XXX precedent itself (isolating stop width as a
controlled variable, everything else held fixed) -- here applied to the
filter rather than the base signal.

The frozen speed threshold (>=22.0pt, computed once from WWW's own
dev-block population in the already-closed KKKKKKK trial) is reused
EXACTLY UNCHANGED, not re-derived on XXX's own population -- this is a
transfer test, not a fresh threshold search (RESEARCH_RULES.md 0.7/0.11).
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
from scripts.phase5_hypothesis_xxx_bollinger_atr_stop import (
    ATR_MULT, ATR_WINDOW, BAND_MULT, BAND_WINDOW, HOLD_MINUTES,
)
from scripts.www_speed_of_approach_evidence_gathering import SPEED_LOOKBACK


def build_xxx_signals_with_speed(rth: pd.DataFrame) -> pd.DataFrame:
    """Mirrors Hypothesis XXX's own already-frozen `build_signals` exactly
    (RESEARCH_RULES.md 0.20 -- XXX's own module is not modified), adding only the
    same causal `speed` field already used for WWW/KKKKKKK."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < max(BAND_WINDOW, ATR_WINDOW) + HOLD_MINUTES + 2:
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
            if i + 1 + HOLD_MINUTES >= n:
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

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_distance = ATR_MULT * atr[i]
            stop_level = entry_price - stop_distance if direction > 0 else entry_price + stop_distance

            exit_price, exit_reason = None, None
            for k in range(entry_i, entry_i + HOLD_MINUTES):
                if direction > 0 and lows[k] <= stop_level:
                    exit_price, exit_reason = stop_level, "stop"
                    break
                if direction < 0 and highs[k] >= stop_level:
                    exit_price, exit_reason = stop_level, "stop"
                    break
            if exit_price is None:
                time_exit_i = entry_i + HOLD_MINUTES - 1
                exit_price, exit_reason = closes[time_exit_i], "time"

            trade_return = direction * (exit_price - entry_price)
            rows.append({"trading_date": d, "signal_bar": i, "speed": speed, "trade_return": trade_return})
            last_exit_i = entry_i + HOLD_MINUTES - 1

    return pd.DataFrame(rows)


def main() -> None:
    print("Loading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    signals = build_xxx_signals_with_speed(rth)
    print(f"  n={len(signals)} qualifying sequential Bollinger-touch (ATR-stop) trades "
          f"(should closely match XXX's own already-published dev population, n=14,149)")

    t_all, p_all = stats.ttest_1samp(signals["trade_return"], 0)
    print(f"\nUnconditioned (matches XXX's own dev result): mean={signals['trade_return'].mean():+.4f}pt p={p_all:.4f}")

    fast = signals[signals["speed"] >= SPEED_THRESHOLD]
    slow = signals[signals["speed"] < SPEED_THRESHOLD]
    print(f"\nApplying KKKKKKK's own FROZEN threshold (speed >= {SPEED_THRESHOLD}pt), unchanged, to XXX's own population:")

    for label, sub in [("SLOW/normal approach (below frozen threshold)", slow),
                        ("FAST approach (>= frozen threshold)", fast)]:
        if len(sub) < 10:
            print(f"\n{label}: too few ({len(sub)}) to evaluate.")
            continue
        t, p = stats.ttest_1samp(sub["trade_return"], 0)
        print(f"\n{label}: n={len(sub)} mean={sub['trade_return'].mean():+.4f}pt p={p:.4f} "
              f"win_rate={(sub['trade_return']>0).mean():.1%}")

    print(f"\n{'='*70}\nYear-by-year, FAST-approach subset only\n{'='*70}")
    fast = fast.copy()
    fast["year"] = pd.to_datetime(fast["trading_date"]).dt.year
    for yr, grp in fast.groupby("year"):
        if len(grp) < 15:
            print(f"  {yr}: n={len(grp)} (too few for a meaningful read)")
            continue
        ty, py = stats.ttest_1samp(grp["trade_return"], 0)
        print(f"  {yr}: n={len(grp)} mean={grp['trade_return'].mean():+.4f}pt p={py:.4f}")


if __name__ == "__main__":
    main()
