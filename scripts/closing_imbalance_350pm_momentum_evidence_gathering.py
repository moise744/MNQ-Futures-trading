"""Free (no variant-budget cost) Discovery-phase screen, sourced from
`reports/PHASE1_VIDEO_TRANSCRIPTS_NOTES.md` catalog entries 4/6 (video
1/6, Pete, an ex-NYSE floor broker) -- this project's OWN, MNQ-track
`video_transcripts/` corpus, not the FX-track Kathy Lien one.

Mechanism (RESEARCH_RULES.md 0.6, the single most explicitly named loser
anywhere in that catalog): large institutional/index-benchmarked orders
are executed via a staggered schedule culminating in a closing-auction
component; NYSE floor participants see the NET closing imbalance
continuously from ~2:00 PM, while the general public only learns the
number when it is disseminated at **3:50 PM ET** (a fixed, named clock
time, not a range). The named loser: whoever is on the other side of
the imbalance flow before that 3:50 PM informational-asymmetry closes.

The RAW imbalance number itself requires a paid Bloomberg feed this
project does not own -- already correctly closed as a candidate for
THAT reason (RESEARCH_RULES.md 0.22, cross-referenced in the catalog itself).
But entry 6 explicitly flags a genuinely different, OHLCV-only-testable
consequence, never before tested by this project: **"does price show a
directional move around 3:50 PM ET that persists" through the RTH
close** -- a pure timing/momentum question, answerable entirely from
data already owned, with no dependence on the unowned imbalance number.

This tests exactly that, and only that. Trigger window and target
window are defined from the source material's own stated clock time
(3:50 PM), not chosen by looking at results -- the only free parameter
is where the trigger window ends / the target window begins, fixed here
at 2 minutes after 3:50 (a reasonable, non-tuned choice to let the
initial print settle into a genuine 1-minute-bar close, not searched).
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

TRIGGER_START = time(15, 50)
TRIGGER_END = time(15, 52)  # trigger window: 15:50-15:52 (the print + immediate reaction)
SESSION_END = time(16, 0)   # target window: 15:52 -> RTH close


def build_panel(rth):
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        trigger = day_bars[(day_bars["ny_time"] >= TRIGGER_START) & (day_bars["ny_time"] < TRIGGER_END)]
        target = day_bars[(day_bars["ny_time"] >= TRIGGER_END) & (day_bars["ny_time"] < SESSION_END)]
        if len(trigger) == 0 or len(target) == 0:
            continue
        trigger_move = trigger["close"].iloc[-1] - trigger["open"].iloc[0]
        target_move = target["close"].iloc[-1] - target["open"].iloc[0]
        rows.append({"date": d, "trigger_move": trigger_move, "target_move": target_move})
    import pandas as pd
    return pd.DataFrame(rows)


def _self_test():
    import pandas as pd
    dates = [date(2023, 1, 3)] * 12
    times = [time(15, 49), time(15, 50), time(15, 51), time(15, 52), time(15, 53),
             time(15, 54), time(15, 55), time(15, 56), time(15, 57), time(15, 58),
             time(15, 59), time(16, 0)]
    opens = [100, 100, 101, 102, 102, 103, 104, 105, 106, 107, 108, 109]
    closes = [100, 101, 102, 102, 103, 104, 105, 106, 107, 108, 109, 110]
    df = pd.DataFrame({
        "trading_date": dates, "ny_time": times, "open": opens, "close": closes,
    })
    panel = build_panel(df)
    assert len(panel) == 1, panel
    row = panel.iloc[0]
    # trigger = bars at 15:50, 15:51 -> open=100 (15:50 open) close=102 (15:51 close) -> +2
    assert abs(row["trigger_move"] - 2.0) < 1e-9, row["trigger_move"]
    # target = bars 15:52..15:59 -> open=102 (15:52 open) close=109 (15:59 close) -> +7
    assert abs(row["target_move"] - 7.0) < 1e-9, row["target_move"]
    print("Self-test passed (trigger/target window construction verified, non-overlapping).")


def main():
    _self_test()
    print("\nLoading MNQ RTH bars, dev block 2020-2023...")
    rth = build_rth_bars(date(2020, 1, 1), date(2023, 12, 31))
    panel = build_panel(rth)
    print(f"n = {len(panel)} trading days with both windows present")

    r, p = stats.pearsonr(panel["trigger_move"], panel["target_move"])
    print(f"\nUnconditioned correlation: r={r:+.4f} p={p:.4f} n={len(panel)}")

    aligned = np.sign(panel["trigger_move"]) * panel["target_move"]
    print(f"Aligned (sign(trigger)*target) mean: {aligned.mean():+.4f}pt, "
          f"win_rate={ (aligned > 0).mean():.1%}, t-test p={stats.ttest_1samp(aligned, 0).pvalue:.4f}")

    print("\nYear-by-year (learned from H_WWWWW -- check before any decision to pre-register):")
    panel["year"] = [d.year for d in panel["date"]]
    for yr, grp in panel.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["trigger_move"], grp["target_move"])
        al_y = np.sign(grp["trigger_move"]) * grp["target_move"]
        print(f"  {yr}: n={len(grp)} r={r_y:+.4f} p={p_y:.4f}  aligned_mean={al_y.mean():+.4f} "
              f"win_rate={(al_y > 0).mean():.1%}")


if __name__ == "__main__":
    main()
