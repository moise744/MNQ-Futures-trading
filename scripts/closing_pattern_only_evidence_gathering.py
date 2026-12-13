"""Free (no variant-budget cost) Discovery-phase screen -- Kevin Davey
Entry #31, "Closing Pattern Only" (`reports/PHASE1_ENTRYEXIT_NOTES.md`
line 246): a simple 3-CLOSE relative-ordering pattern -- three
consecutive closes strictly monotonically ordered (up or down).

The single most important, and genuinely distinctive, fact this book's
own author states about this exact pattern: it is profitable LONG-ONLY
(continuation) in metals, but the OPPOSITE (reversal) version of the
IDENTICAL rule is profitable in the energy sector -- not "works in some
markets, not others" (already well-established throughout this
project's own corpus) but a specific, concrete illustration of the
SAME rule flipping sign entirely between instruments. This makes MNQ's
own eventual sign genuinely, honestly unknown a priori -- there is no
principled reason, from the author's own account, to predict either
continuation or reversal for an equity index specifically. This
script therefore tests BOTH interpretations openly, as a genuinely
two-sided Discovery-phase screen, exactly matching how this project has
already handled every other candidate whose own source material gives
no clear a-priori directional prediction (e.g. Hypothesis H2/H56 on the
XAU/USD track).

Never before tested on MNQ: a full-keyword search of every already-
closed report confirms no prior construction uses a pure 3-consecutive-
close monotonic-ordering signal (distinct from Hypothesis VVV's own
3-CONSECUTIVE-BAR construction, which used 1-MINUTE bars and a
directional-BAR, not close-only, definition -- a materially different
timescale and signal definition; and distinct from every already-closed
streak/momentum construction, none of which used this exact DAILY-close-
only, 3-bar monotonic-ordering rule).

Mechanism (RESEARCH_RULES.md 0.6), stated honestly per the two candidate
interpretations rather than asserted as a single settled story:
CONTINUATION -- three consecutive same-direction daily closes reflect a
genuine, still-developing directional consensus among slower,
information-driven participants, plausibly persisting one more session;
named loser: a trader fading an already-established 3-day directional
run on the belief it is "due" to reverse. REVERSAL -- three consecutive
same-direction closes instead reflect short-term directional
exhaustion/overextension (the mirror-image, mean-reversion story already
well-precedented elsewhere in this project's own MNQ findings, e.g.
VVV/YYY/CCCC's own reversal-after-momentum pattern); named loser: a
trader chasing an already-extended 3-day run expecting it to continue.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.inside_day_breakout_direction_evidence_gathering import build_daily_ohlc
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

MATERIALITY_POINTS = 2.0  # once-daily-signal-class floor, matching FFFFFFF/IIIIIII/premarket-box convention


def find_closing_pattern_trades(daily: pd.DataFrame) -> pd.DataFrame:
    """For each day t (from the 3rd row onward), check whether close[t-2],
    close[t-1], close[t] are strictly monotonically increasing (pattern=+1)
    or strictly monotonically decreasing (pattern=-1). If so, the trade
    predictor is that pattern sign; entry is day t+1's own open, exit is
    day t+1's own close (a 1-day hold, matching this pattern's own
    deliberately simple "closing pattern only" construction -- no
    additional filter or indicator). Returns one row per qualifying
    pattern day with both the CONTINUATION-aligned and REVERSAL-aligned
    (mirror) net point outcome, so both interpretations can be scored from
    a single pass with no double-counting risk."""
    daily = daily.sort_values("trading_date").reset_index(drop=True)
    rows = []
    for i in range(2, len(daily) - 1):  # need t-2, t-1, t, and t+1 (entry/exit day)
        c0, c1, c2 = daily["close"].iloc[i - 2], daily["close"].iloc[i - 1], daily["close"].iloc[i]
        if c2 > c1 > c0:
            pattern = 1
        elif c2 < c1 < c0:
            pattern = -1
        else:
            continue
        entry_day = daily.iloc[i + 1]
        move = entry_day["close"] - entry_day["open"]
        rows.append({
            "trading_date": daily["trading_date"].iloc[i],
            "entry_date": entry_day["trading_date"],
            "pattern": pattern,
            "continuation_pnl": pattern * move,   # bet the pattern direction continues
            "reversal_pnl": -pattern * move,      # bet the pattern direction reverses
        })
    return pd.DataFrame(rows)


def _self_test() -> None:
    dates = pd.date_range("2024-01-01", periods=8, freq="B")
    # closes: 100, 101, 102, 103 (3-up pattern completes at index 3, so trade
    # entry is index 4) then a flat/random remainder for the other rows.
    closes = [100.0, 101.0, 102.0, 103.0, 104.0, 103.5, 104.5, 104.0]
    opens = [c - 0.2 for c in closes]
    daily = pd.DataFrame({
        "trading_date": dates, "open": opens, "high": [c + 0.5 for c in closes],
        "low": [c - 0.5 for c in closes], "close": closes,
    })
    trades = find_closing_pattern_trades(daily)
    # index 2 (closes 100,101,102) is a 3-up pattern -> entry is index 3 (open=102.8, close=103.0)
    row = trades[trades["trading_date"] == dates[2]]
    assert len(row) == 1, "expected exactly one qualifying pattern at index 2"
    assert row["pattern"].iloc[0] == 1, "expected an UP pattern"
    expected_move = closes[3] - opens[3]
    assert abs(row["continuation_pnl"].iloc[0] - expected_move) < 1e-9, "continuation_pnl mismatch"
    assert abs(row["reversal_pnl"].iloc[0] - (-expected_move)) < 1e-9, "reversal_pnl mismatch"
    # index 3 (closes 101,102,103) is ALSO a 3-up pattern (independently valid, not double-counted
    # with index 2 -- each is its own qualifying window) -> entry is index 4
    row2 = trades[trades["trading_date"] == dates[3]]
    assert len(row2) == 1 and row2["pattern"].iloc[0] == 1
    print("Self-test passed.")


def main() -> None:
    _self_test()

    print("Loading MNQ RTH bars, full available range 2020-2024, aggregating to daily...")
    rth = build_rth_bars(date(2020, 1, 1), date(2024, 12, 31))
    daily = build_daily_ohlc(rth)
    print(f"  {len(daily)} daily bars")

    trades = find_closing_pattern_trades(daily)
    n_up = (trades["pattern"] == 1).sum()
    n_down = (trades["pattern"] == -1).sum()
    print(f"\n{len(trades)} qualifying 3-close monotonic-ordering pattern days "
          f"({n_up} up-patterns, {n_down} down-patterns)")

    for label, col in [("CONTINUATION (bet the pattern direction continues)", "continuation_pnl"),
                        ("REVERSAL (bet the pattern direction reverses)", "reversal_pnl")]:
        pnl = trades[col].to_numpy()
        mean, p = pnl.mean(), stats.ttest_1samp(pnl, 0).pvalue
        win_rate = (pnl > 0).mean()
        print(f"\n{'='*70}\n{label}\n{'='*70}")
        print(f"n={len(pnl)} mean={mean:+.4f}pt p={p:.4f} win_rate={win_rate:.1%}")
        print(f"vs materiality floor {MATERIALITY_POINTS}pt: "
              f"{'CLEARS' if mean > MATERIALITY_POINTS and p < 0.05 else 'does NOT clear'}")

        trades["year"] = pd.to_datetime(trades["entry_date"]).dt.year
        print("Year-by-year:")
        for yr, grp in trades.groupby("year"):
            grp_pnl = grp[col].to_numpy()
            if len(grp_pnl) < 20:
                continue
            r_mean, r_p = grp_pnl.mean(), stats.ttest_1samp(grp_pnl, 0).pvalue
            print(f"  {yr}: n={len(grp_pnl)} mean={r_mean:+.4f}pt p={r_p:.4f}")

    # Up-pattern-only and down-pattern-only breakdowns (an author-noted asymmetry check --
    # the book's own example flips sign by INSTRUMENT, not by pattern direction within one
    # instrument, but checking for a within-instrument asymmetry is a legitimate, cheap,
    # purely descriptive addition to the same free screen).
    print(f"\n{'='*70}\nUp-pattern vs. down-pattern breakdown (continuation interpretation)\n{'='*70}")
    for pat, label in [(1, "UP-pattern (3 consecutive up closes)"), (-1, "DOWN-pattern (3 consecutive down closes)")]:
        sub = trades[trades["pattern"] == pat]["continuation_pnl"].to_numpy()
        if len(sub) < 10:
            continue
        mean, p = sub.mean(), stats.ttest_1samp(sub, 0).pvalue
        print(f"{label}: n={len(sub)} mean={mean:+.4f}pt p={p:.4f} win_rate={(sub>0).mean():.1%}")


if __name__ == "__main__":
    main()
