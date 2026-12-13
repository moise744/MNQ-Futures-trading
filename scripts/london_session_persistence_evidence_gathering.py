"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` (video_transcripts/, video
90, Scotty): "the thing about Europe is that it always opens in a
consolidation and then typically once it chooses a direction, it stays
in that direction, very much unlike New York."

Genuinely distinct from every candidate tested this project so far:
this project's own hunting has been almost entirely RTH-focused
(09:30-16:00 ET); this tests MNQ's own overnight (Globex) LONDON
session specifically -- a genuinely different part of the trading day,
directly observable in the already-owned continuous 1-minute corpus,
never isolated as its own session before. A same-day, no-overnight-
carry construction (both windows fall well before the next RTH open),
compatible with RESEARCH_RULES.md 0.23's intraday-only final-deployment
requirement.

Construction: does the initial directional move at the top of the
London hour (03:00-03:05 ET, a common retail convention for the London
session's own start) persist through the remainder of the London
morning (03:05-08:00 ET, before US pre-market activity typically
ramps up)? Fixed, non-overlapping, sequential -- one observation per
calendar day. The source's own account is anecdotal with no stated win
rate, so this is treated as a genuine, unproven Discovery-phase
screen, not a near-certainty.
"""
from __future__ import annotations

import sys
from datetime import date, time

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from scripts.phase5_hypothesis_nn_gap_fill_reversion import build_corrected_trading_date

TRIGGER_START = time(3, 0)
TRIGGER_END = time(3, 5)
TARGET_END = time(8, 0)


def build_panel(m: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in m.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        trigger = day_bars[(day_bars["ny_time"] >= TRIGGER_START) & (day_bars["ny_time"] < TRIGGER_END)]
        target = day_bars[(day_bars["ny_time"] >= TRIGGER_END) & (day_bars["ny_time"] < TARGET_END)]
        if len(trigger) == 0 or len(target) == 0:
            continue
        trigger_move = trigger["close"].iloc[-1] - trigger["open"].iloc[0]
        target_move = target["close"].iloc[-1] - target["open"].iloc[0]
        rows.append({"date": d, "trigger_move": trigger_move, "target_move": target_move})
    return pd.DataFrame(rows)


def main():
    print("Loading MNQ 1-minute continuous front-month, dev block 2020-2023 (full session, not RTH-filtered)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    m = build_corrected_trading_date(minute)
    panel = build_panel(m)
    print(f"n = {len(panel)} calendar days with both windows present")

    r, p = stats.pearsonr(panel["trigger_move"], panel["target_move"])
    print(f"\nUnconditioned correlation (continuation/persistence): r={r:+.4f} p={p:.4f} n={len(panel)}")

    aligned = np.sign(panel["trigger_move"]) * panel["target_move"]
    print(f"Aligned mean: {aligned.mean():+.4f}pt, win_rate={(aligned > 0).mean():.1%}, "
          f"t-test p={stats.ttest_1samp(aligned, 0).pvalue:.4f}")

    print("\nYear-by-year (check before any decision to pre-register):")
    panel["year"] = [d.year for d in panel["date"]]
    for yr, grp in panel.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["trigger_move"], grp["target_move"])
        al_y = np.sign(grp["trigger_move"]) * grp["target_move"]
        print(f"  {yr}: n={len(grp)} r={r_y:+.4f} p={p_y:.4f}  aligned_mean={al_y.mean():+.4f} "
              f"win_rate={(al_y > 0).mean():.1%}")


if __name__ == "__main__":
    main()
