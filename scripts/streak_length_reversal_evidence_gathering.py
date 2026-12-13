"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the LENGTH of MNQ's own current
consecutive same-direction-day streak (not merely yesterday's single-day
sign) predict a stronger reversal the following day -- an exhaustion
mechanism -- and, per the lesson learned from Hypothesis WWWWW's own
year-breakdown diagnostic this session, is any such pattern robust across
years, or concentrated in 2020's own anomalous COVID-crash whipsaws?

Genuinely distinct from every already-closed construction:
- The raw AR(1) daily-return autocorrelation (yesterday's own single-day
  net RTH move -> today's, unconditioned -- checked as a baseline during
  Hypothesis WWWWW's own due-diligence pass, r=-0.0645 p=0.0387, itself
  weak) uses only the SIGN of a single day. This conditions on STREAK
  LENGTH -- how many consecutive days have already closed in the same
  direction -- a genuinely richer variable an exhaustion mechanism
  specifically implies (a market that has moved the same direction for
  several consecutive days is more likely running out of participants
  willing to extend it further than a market on only its first day of a
  new direction).
- H_Y (weekly return short-term reversal) tests WEEK-over-week aggregate
  returns, an entirely different resolution and construction from a
  day-level consecutive-streak count.
- H_VVV (1-MINUTE consecutive-bar momentum, decisively reversed) operates
  at 1-minute intraday resolution with a fixed 3-bar window, not a
  variable-length daily streak.
- H_WWWWW (prior-day close vs. own VWAP) uses a volume-weighted
  within-day measure, not a multi-day streak count at all -- and was
  shown, via its own year-breakdown diagnostic, to be substantially a
  2020 artifact; that lesson directly motivates checking year-robustness
  for THIS construction before any formal pre-registration.

Mechanism (0.6): a directional move that has already persisted for several
consecutive days is progressively more likely to have already exhausted the
fresh participation that initiated it -- each additional same-direction day
adds a further cohort of increasingly late, increasingly momentum-chasing
participants, while the pool of still-uncommitted counter-trend capital
available to reverse the move, once it finally does, grows. Named loser: a
trend-following participant entering on the Nth consecutive day of an
already-extended run, extrapolating persistence from a streak that is, on
average, statistically closer to its own exhaustion point than a fresh
first-day move.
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


def build_daily_moves(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        rth_open = day_bars["open"].iloc[0]
        rth_close = day_bars["close"].iloc[-1]
        rows.append({"date": d, "rth_move": rth_close - rth_open})
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_streak_panel(daily: pd.DataFrame) -> pd.DataFrame:
    """For each day D: the length of the consecutive same-direction streak
    ENDING at day D-1 (i.e., how many consecutive trading days up to and
    including D-1 all closed the same direction as D-1 itself), the sign
    of that streak, and day D's own forward move -- all strictly causal
    (the streak is fully known before day D's own RTH open)."""
    signs = np.sign(daily["rth_move"].to_numpy())
    n = len(signs)
    streak_len = np.zeros(n, dtype=int)
    for i in range(n):
        if signs[i] == 0:
            streak_len[i] = 0
            continue
        length = 1
        j = i - 1
        while j >= 0 and signs[j] == signs[i]:
            length += 1
            j -= 1
        streak_len[i] = length

    daily = daily.copy()
    daily["streak_len"] = streak_len
    daily["streak_sign"] = signs

    daily["prior_streak_len"] = daily["streak_len"].shift(1)
    daily["prior_streak_sign"] = daily["streak_sign"].shift(1)
    panel = daily.dropna(subset=["prior_streak_len", "prior_streak_sign"]).reset_index(drop=True)
    # "aligned_move": today's own forward move measured AGAINST the prior streak's own direction --
    # positive means CONTINUATION of the streak, negative means REVERSAL.
    panel["aligned_move"] = panel["prior_streak_sign"] * panel["rth_move"]
    return panel


def _self_test():
    # A synthetic sequence: 3 consecutive up days (signs +1,+1,+1) then a down day, then flat.
    daily = pd.DataFrame({
        "date": [date(2023, 1, 2), date(2023, 1, 3), date(2023, 1, 4), date(2023, 1, 5), date(2023, 1, 6)],
        "rth_move": [10.0, 5.0, 8.0, -3.0, 2.0],
    })
    panel = build_streak_panel(daily)
    # Row for Jan-5 (index where date==Jan-5): the streak ending at Jan-4 is 3 consecutive up days.
    row = panel[panel["date"] == date(2023, 1, 5)].iloc[0]
    assert row["prior_streak_len"] == 3, row["prior_streak_len"]
    assert row["prior_streak_sign"] == 1, row["prior_streak_sign"]
    # Jan-5's own move is -3.0 (a reversal against the up-streak) -> aligned_move = 1 * -3.0 = -3.0 (negative)
    assert abs(row["aligned_move"] - (-3.0)) < 1e-9, row["aligned_move"]

    # Row for Jan-6: the streak ending at Jan-5 is length 1 (a single down day, since Jan-4 was up).
    row2 = panel[panel["date"] == date(2023, 1, 6)].iloc[0]
    assert row2["prior_streak_len"] == 1, row2["prior_streak_len"]
    assert row2["prior_streak_sign"] == -1, row2["prior_streak_sign"]

    print("Self-test passed (streak-length construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_moves(rth)
    panel = build_streak_panel(daily)
    print(f"  n = {len(panel)} trading days")

    print(f"\n{'='*90}\nUnconditioned: streak_len -> aligned_move (does longer streak predict MORE reversal?)\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["prior_streak_len"], panel["aligned_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nShort (length 1-2) vs. Long (length >=3) streaks\n{'='*90}")
    short = panel[panel["prior_streak_len"] <= 2]
    long_ = panel[panel["prior_streak_len"] >= 3]
    print(f"  Short streaks (n={len(short)}): mean aligned_move={short['aligned_move'].mean():+.4f}pt")
    t_short, p_short = stats.ttest_1samp(short["aligned_move"], 0)
    print(f"    one-sample t-test vs 0: p={p_short:.4f}")
    print(f"  Long streaks  (n={len(long_)}): mean aligned_move={long_['aligned_move'].mean():+.4f}pt")
    t_long, p_long = stats.ttest_1samp(long_["aligned_move"], 0)
    print(f"    one-sample t-test vs 0: p={p_long:.4f}")

    print(f"\n{'='*90}\nYear-by-year robustness check on the long-streak (>=3) subset -- LEARNED FROM WWWWW\n{'='*90}")
    long_["year"] = pd.to_datetime(long_["date"]).dt.year
    for yr, grp in long_.groupby("year"):
        if len(grp) < 10:
            print(f"  {yr}: n={len(grp)} (too few for a meaningful read)")
            continue
        t, p = stats.ttest_1samp(grp["aligned_move"], 0)
        print(f"  {yr}: n={len(grp)}  mean aligned_move={grp['aligned_move'].mean():+.4f}pt  p={p:.4f}")


if __name__ == "__main__":
    main()
