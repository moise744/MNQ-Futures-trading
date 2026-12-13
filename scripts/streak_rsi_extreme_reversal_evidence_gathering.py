"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does adding a daily RSI(14)-extreme
CONFIRMATION filter to Hypothesis XXXXX's own already-near-miss
3-consecutive-same-direction-day streak reversal signal strengthen it?

Directly inspired by (not a reimplementation of) the video_transcripts/
catalog's own Catalog Entry 5 ("Reversal swing trade": 3-days-same-
direction + RSI extreme, `reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` line
265) -- a daily/swing-horizon RSI-extreme-reversal setup with an
explicitly stated behavioral mechanism (an early-informed-buyer ->
FOMO-buyer -> late-buyer participant sequence) and an explicit rule that
day 3 of the streak, not day 1 or 2, is required -- matching XXXXX's own
already-chosen >=3-day threshold exactly.

Genuinely distinct from every already-closed/near-miss construction:
- H_XXXXX (streak length >=3 alone, no RSI condition): NOT SUPPORTED, a
  correctly-signed near-miss (dev n=245, mean=-19.69pt, p=0.0556; validation
  n=53, mean=-12.90pt, p=0.4592, correctly signed but underpowered). This
  script asks whether an RSI-extreme CONFIRMATION on top of that same
  streak condition concentrates the effect the way an analogous
  confirmation filter did for other MNQ candidates this session (e.g.
  GGGGGGG's own GEX+VXN filter on TTTTTT).
- H_E (3-day streak + a 10-DAY-HIGH rolling threshold, not RSI): a
  different, already-closed overextension confirmation, clean null.
- H_O (intraday 5-minute RSI(14,5m) fresh-crossing 80/20, NO multi-day
  streak requirement at all): a materially different timescale and
  construction -- daily RSI here, not 5-minute; a streak precondition
  here, not present in O.
- Every other member of the already-closed short-horizon RSI-extreme-
  reversal family (B/C/G/L) checked directly: none uses a daily RSI(14)
  combined with a multi-day close-streak precondition.

Mechanism (0.6), combining XXXXX's own already-stated exhaustion story
with entry 5's own explicit participant sequence: a same-direction streak
that has ALSO pushed daily RSI to an extreme level is doubly evidence of
exhaustion -- not just duration (streak length) but momentum MAGNITUDE
(RSI extremity) both signaling the same late-stage, FOMO-driven
participant cohort is now dominant. Named loser: a trend-following
participant entering on day 3+ of an already-extended run that has ALSO
already reached an extreme RSI reading, doubly overextended by both
measures at once.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.features.rsi import rsi
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars
from scripts.streak_length_reversal_evidence_gathering import build_streak_panel

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
STREAK_THRESHOLD = 3
RSI_HIGH, RSI_LOW = 80.0, 20.0


def build_daily_close_and_moves(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        rows.append({
            "date": d,
            "rth_move": day_bars["close"].iloc[-1] - day_bars["open"].iloc[0],
            "close": day_bars["close"].iloc[-1],
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_streak_rsi_panel(daily: pd.DataFrame) -> pd.DataFrame:
    """Reuses XXXXX's own already-verified streak construction verbatim
    (RESEARCH_RULES.md 0.11), then joins each day's own PRIOR-day RSI(14) reading
    (computed causally on daily closes -- the RSI as of the streak's own
    final/most-recent day, D-1, fully known before day D's own RTH open)."""
    panel = build_streak_panel(daily[["date", "rth_move"]])
    daily_rsi_series = rsi(daily.set_index("date")["close"], period=14)
    # panel's own "date" column is day D; the streak (and its own confirming RSI reading) is
    # measured as of D-1 -- an explicit prior-day lookup, never a same-date join.
    rsi_by_date = dict(zip(daily["date"], daily_rsi_series))
    dates_sorted = daily["date"].tolist()
    date_to_prev = {dates_sorted[i]: dates_sorted[i - 1] for i in range(1, len(dates_sorted))}
    panel["rsi_at_streak_end"] = panel["date"].map(
        lambda d: rsi_by_date.get(date_to_prev.get(d), np.nan)
    )
    return panel


def _self_test() -> None:
    dates = pd.date_range("2023-01-02", periods=20, freq="B").date.tolist()
    # A monotonic 20-day rising-close series -- guarantees RSI approaches 100 by the end, and
    # guarantees a long same-direction streak throughout, so the filter should retain rows near the end.
    closes = [100.0 + i * 2.0 for i in range(20)]
    opens = [c - 1.0 for c in closes]
    daily = pd.DataFrame({"date": dates, "close": closes,
                           "rth_move": [c - o for c, o in zip(closes, opens)]})
    panel = build_streak_rsi_panel(daily)
    # By day index ~15+, the streak length is long (>=3) and RSI should be pinned near 100 (all gains).
    late_row = panel[panel["date"] == dates[15]]
    assert len(late_row) == 1
    assert late_row["prior_streak_len"].iloc[0] >= 3
    assert late_row["rsi_at_streak_end"].iloc[0] > 90, late_row["rsi_at_streak_end"].iloc[0]
    print("Self-test passed (streak+RSI join verified structurally).")


def main() -> None:
    _self_test()

    print(f"\nLoading MNQ RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_close_and_moves(rth)
    panel = build_streak_rsi_panel(daily)
    print(f"  n = {len(panel)} trading days total")

    long_streak = panel[panel["prior_streak_len"] >= STREAK_THRESHOLD].dropna(subset=["rsi_at_streak_end"])
    print(f"\n{'='*90}\nStreak>=3 alone (H_XXXXX's own already-tested population, for comparison)\n{'='*90}")
    t, p = stats.ttest_1samp(long_streak["aligned_move"], 0)
    print(f"  n={len(long_streak)} mean={long_streak['aligned_move'].mean():+.4f}pt p={p:.4f}")

    # RSI-extreme CONFIRMATION aligned with the streak's own direction: an up-streak (sign=+1) confirmed
    # by RSI>=80 (overbought), a down-streak (sign=-1) confirmed by RSI<=20 (oversold) -- matching
    # entry 5's own explicit "3-day streak AND RSI extreme" combined condition.
    confirmed = long_streak[
        ((long_streak["prior_streak_sign"] == 1) & (long_streak["rsi_at_streak_end"] >= RSI_HIGH))
        | ((long_streak["prior_streak_sign"] == -1) & (long_streak["rsi_at_streak_end"] <= RSI_LOW))
    ]
    print(f"\n{'='*90}\nStreak>=3 AND RSI-extreme confirmation (this screen's own new construction)\n{'='*90}")
    if len(confirmed) >= 10:
        t2, p2 = stats.ttest_1samp(confirmed["aligned_move"], 0)
        print(f"  n={len(confirmed)} mean={confirmed['aligned_move'].mean():+.4f}pt p={p2:.4f} "
              f"win_rate(reversal)={((confirmed['aligned_move']<0).mean()):.1%}")
    else:
        print(f"  Only {len(confirmed)} qualifying days -- too few to evaluate.")

    print(f"\n{'='*90}\nYear-by-year robustness on the RSI-confirmed subset -- learned from H_WWWWW's own diagnostic\n{'='*90}")
    confirmed = confirmed.copy()
    confirmed["year"] = pd.to_datetime(confirmed["date"]).dt.year
    for yr, grp in confirmed.groupby("year"):
        if len(grp) < 5:
            print(f"  {yr}: n={len(grp)} (too few for a meaningful read)")
            continue
        ty, py = stats.ttest_1samp(grp["aligned_move"], 0)
        print(f"  {yr}: n={len(grp)} mean={grp['aligned_move'].mean():+.4f}pt p={py:.4f}")


if __name__ == "__main__":
    main()
