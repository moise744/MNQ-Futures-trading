"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` (video_transcripts/ corpus,
"Deliberate 60-second entry delay at the open," video 63) -- Dave and
Pete describe deliberately NOT trading the very first RTH minute's own
directional print, waiting until 09:31 to enter, specifically because
the first 60 seconds is disproportionately reflexive/algorithmic
reaction to the opening print rather than genuine order flow ("reality
had the market up... four or five points... not 55 points"). Their own
live example: a ~55-handle pop at 09:30 that immediately reversed
("a classic fake").

Genuinely distinct in DIRECTION from this project's own already-closed
continuation test ("does the RTH session's own first-5-minute
directional move predict the rest of the day" -- a clean null) -- this
tests the opposite prediction (REVERSAL/fade of the very first 1-minute
bar specifically), narrower in scope (one bar, not five minutes) and
matching this project's own repeatedly-observed pattern this session
that short-horizon "obvious momentum" on MNQ tends to reverse, not
continue (the VVV/YYY/CCCC family).

Target window reuses this project's own already-established "opening
30-minute window" convention (Hypotheses GGGGG/AAAAAAA) for direct
comparability and to avoid appearing to search for a favorable horizon:
target = 09:31-10:00 ET, the remainder of that window once the first
bar is excluded.
"""
from __future__ import annotations

import sys
from datetime import date, time

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent.parent))

import numpy as np
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

FIRST_BAR_START = time(9, 30)
FIRST_BAR_END = time(9, 31)
TARGET_END = time(10, 0)


def build_panel(rth):
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        first = day_bars[(day_bars["ny_time"] >= FIRST_BAR_START) & (day_bars["ny_time"] < FIRST_BAR_END)]
        target = day_bars[(day_bars["ny_time"] >= FIRST_BAR_END) & (day_bars["ny_time"] < TARGET_END)]
        if len(first) == 0 or len(target) == 0:
            continue
        first_move = first["close"].iloc[-1] - first["open"].iloc[0]
        target_move = target["close"].iloc[-1] - target["open"].iloc[0]
        rows.append({"date": d, "first_move": first_move, "target_move": target_move})
    import pandas as pd
    return pd.DataFrame(rows)


def main():
    print("Loading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    panel = build_panel(rth)
    print(f"n = {len(panel)} trading days")

    r, p = stats.pearsonr(panel["first_move"], panel["target_move"])
    print(f"\nUnconditioned correlation (continuation direction): r={r:+.4f} p={p:.4f} n={len(panel)}")

    faded = -np.sign(panel["first_move"]) * panel["target_move"]
    print(f"Faded (reversal) alignment mean: {faded.mean():+.4f}pt, win_rate={(faded > 0).mean():.1%}, "
          f"t-test p={stats.ttest_1samp(faded, 0).pvalue:.4f}")

    print("\nYear-by-year (check before any decision to pre-register):")
    panel["year"] = [d.year for d in panel["date"]]
    for yr, grp in panel.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["first_move"], grp["target_move"])
        fd_y = -np.sign(grp["first_move"]) * grp["target_move"]
        print(f"  {yr}: n={len(grp)} r={r_y:+.4f} p={p_y:.4f}  faded_mean={fd_y.mean():+.4f} "
              f"win_rate={(fd_y > 0).mean():.1%}")

    # Also check: does the effect concentrate in LARGE first-bar moves specifically
    # (matching the source's own "55-handle pop" example -- an extreme, not an ordinary bar)?
    print("\nTop-tercile |first_move| subset (matching the source's own 'large pop' framing):")
    thresh = panel["first_move"].abs().quantile(2/3)
    extreme = panel[panel["first_move"].abs() >= thresh]
    fd_ext = -np.sign(extreme["first_move"]) * extreme["target_move"]
    print(f"  n={len(extreme)} threshold={thresh:.2f}pt faded_mean={fd_ext.mean():+.4f}pt "
          f"win_rate={(fd_ext > 0).mean():.1%} t-test p={stats.ttest_1samp(fd_ext, 0).pvalue:.4f}")


if __name__ == "__main__":
    main()
