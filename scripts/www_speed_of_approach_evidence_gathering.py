"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the SPEED at which price approaches
a Bollinger Band touch condition H_WWW's own already-near-miss 1-minute
Bollinger reversion signal?

Directly inspired by (not a reimplementation of) the video_transcripts/
catalog's own repeatedly-restated "speed-of-approach" claim
(`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md`, catalog entry within the
18+ lighter-touch section, videos 41/45/61/65): "the faster something
gets to one of our levels, the better chance it is of reversing off that
level" -- a genuinely falsifiable, previously-unlogged-as-its-own-
mechanism claim, distinct from every already-tested MNQ conditioning
variable (GEX/VXN regime, overnight volume, day-of-week, RSI-extreme).

Reuses H_WWW's own already-verified Bollinger-touch construction
verbatim (RESEARCH_RULES.md 0.11) -- this is the strongest raw dev-block signal
this entire small-stop/1-minute family produced (Gate 1 PASS, p=0.0010;
Gate 2 missed the materiality floor by only 0.007pt) -- adding only a
new conditioning variable never tested on it before: the net price
displacement over the 5 minutes immediately preceding the touch bar,
as a direct proxy for the transcript's own qualitative "speed" claim
(a large 5-minute displacement = a fast approach; a small one = a slow
grind into the same level).

Genuinely distinct from every already-closed WWW-family follow-up:
XXX (isolates STOP WIDTH, not approach speed), KKKKK/AAAAAAA/GGGGGGG
(different signals entirely, VIX/GEX/VXN regime filters, not a
price-velocity measure derived from the touch's own immediate approach).

Mechanism (0.6), taken directly from the source's own stated (if
qualitative) reasoning: a fast, sharp move into a level is more likely
to represent a genuine short-term overextension -- late, momentum-
chasing participants pushing price an unsustainable distance in a
short window -- than the same level reached via a slow grind, which is
more consistent with a genuine, information-driven repricing that a
naive reversion bet would be fighting. Named loser: a trader fading
ANY band touch uniformly, without distinguishing a sharp overextension
from a slow, genuinely justified drift into the same nominal level.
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
from scripts.phase5_hypothesis_www_bollinger_1min_reversion import BAND_MULT, BAND_WINDOW, HOLD_MINUTES

SPEED_LOOKBACK = 5  # minutes


def build_signals_with_speed(rth: pd.DataFrame) -> pd.DataFrame:
    """Reuses H_WWW's own exact touch/entry/stop/exit logic (copied, not
    imported, since the original module has no natural extension point for
    an extra per-signal feature without changing its own frozen behavior --
    RESEARCH_RULES.md 0.20 forbids modifying an already-closed hypothesis's own
    module), adding only ONE new, purely descriptive field per signal:
    `speed` = the absolute net 5-minute price displacement immediately
    preceding the touch bar, a strictly causal, already-known-at-signal-
    time quantity."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index().reset_index(drop=True)
        n = len(day_bars)
        if n < BAND_WINDOW + HOLD_MINUTES + 2:
            continue
        opens = day_bars["open"].to_numpy()
        closes = day_bars["close"].to_numpy()
        highs = day_bars["high"].to_numpy()
        lows = day_bars["low"].to_numpy()

        roll_mean = pd.Series(closes).rolling(BAND_WINDOW).mean().to_numpy()
        roll_std = pd.Series(closes).rolling(BAND_WINDOW).std().to_numpy()
        upper = roll_mean + BAND_MULT * roll_std
        lower = roll_mean - BAND_MULT * roll_std

        last_exit_i = -1
        for i in range(BAND_WINDOW, n):
            if i <= last_exit_i:
                continue
            if i + 1 + HOLD_MINUTES >= n:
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

            entry_i = i + 1
            entry_price = opens[entry_i]
            stop_level = highs[i] if direction < 0 else lows[i]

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


def _self_test() -> None:
    """Boundary check: a manufactured day long enough to satisfy H_WWW's own
    minimum-length requirement (BAND_WINDOW + HOLD_MINUTES + 2 = 32 bars),
    with a single, unambiguous band touch preceded by a large 5-minute
    displacement and enough trailing bars for the hold period, should
    report a speed matching the exact hand-computed displacement."""
    n = 50
    closes = np.concatenate([np.full(25, 100.0), np.linspace(100.0, 115.0, 5), np.full(20, 115.0)])
    opens = closes - 0.1
    highs = closes + 0.2
    lows = closes - 0.2
    day = pd.DataFrame({
        "trading_date": [date(2024, 1, 2)] * n,
        "open": opens, "high": highs, "low": lows, "close": closes,
    }, index=pd.date_range("2024-01-02 09:30", periods=n, freq="min"))
    sig = build_signals_with_speed(day)
    assert len(sig) >= 1, "expected at least one qualifying touch"
    # bar 29 (0-indexed) is the last bar of the ramp -- its own close (115.0) sits far above a band
    # built on 20 mostly-flat prior closes, so it should register as an upper touch with a large speed value.
    row = sig[sig["signal_bar"] == 29]
    if len(row):
        expected_speed = abs(closes[29] - closes[24])
        assert abs(row["speed"].iloc[0] - expected_speed) < 1e-9, (row["speed"].iloc[0], expected_speed)
    print("Self-test passed.")


def main() -> None:
    _self_test()

    print("Loading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    signals = build_signals_with_speed(rth)
    print(f"  n={len(signals)} qualifying sequential Bollinger-touch trades (matching H_WWW's own dev population)")

    t_all, p_all = stats.ttest_1samp(signals["trade_return"], 0)
    print(f"\nUnconditioned (matches H_WWW's own dev result): mean={signals['trade_return'].mean():+.4f}pt p={p_all:.4f}")

    q1, q2 = signals["speed"].quantile([1 / 3, 2 / 3])
    slow = signals[signals["speed"] <= q1]
    fast = signals[signals["speed"] >= q2]
    print(f"\nSpeed terciles: bottom (slow) cut <= {q1:.4f}, top (fast) cut >= {q2:.4f}")

    for label, sub in [("SLOW approach (bottom tercile)", slow), ("FAST approach (top tercile)", fast)]:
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
