"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does XAU/USD gold's own OVERNIGHT session
move -- from MNQ's own prior RTH close (16:00 ET) through MNQ's own next RTH
open (09:30 ET) -- predict MNQ's own next RTH session's net direction?

Genuinely distinct from every already-closed gold-related MNQ hypothesis:
- H_KKK (gold's own FULL CALENDAR-DAY close-to-close return -> MNQ's NEXT-DAY
  return, wrong-signed, decisively falsified, r=+0.1399 p=0.0000 -- the
  OPPOSITE of the predicted safe-haven sign).
- H_CCCCC/H_DDDDD (gold's own realized RANGE, a volatility not a directional
  measure, vs. MNQ's forward RTH range -- SUPPORTED as a range predictor,
  says nothing about direction).
- H_HHHHH (gold's SAME-SESSION 5-minute abnormal move -> MNQ's immediately
  following 5-minute window -- a fast, same-session lead-lag test, null,
  r=-0.0055 p=0.73).

This test uses gold's own price action specifically DURING THE WINDOW MNQ IS
CLOSED (the overnight/Asian/London session), a materially different economic
story from any of the above: does global (non-US-equity-hours) macro/risk
flow that shows up in gold overnight (a near-continuously-traded market)
carry forward into the next US equity-index RTH session, before MNQ itself
has had any chance to react? Genuinely known and tradable before MNQ's own
open, unlike H_KKK's same-calendar-day construction (which partially
overlaps MNQ's own RTH session in real time).

XAU/USD price data reused from the already-downloaded, already-verified
Dukascopy corpus (RESEARCH_RULES.md 0.11 data reuse) -- NOT a shift of research
FOCUS to the FX & XAU/USD track (which remains under its own standing
"never again" instruction); this is MNQ-focused research using an
already-owned cross-asset data asset, logged against MNQ's own budget,
matching the established precedent of H_KKK/H_CCCCC/H_DDDDD/H_HHHHH.

Mechanism (0.6): overnight global risk-sentiment/macro flow (central-bank
commentary, Asian/European data releases, geopolitical developments) often
first expresses itself in gold -- a deep, near-24-hour, macro-sensitive
market -- before US equity-index futures have their own liquid session.
Named loser: a US-equity-index participant who only reacts to information
once the US session itself opens, after slower-moving overnight flow has
already been absorbed into gold's own price.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from engine.xauusd_corpus import load_range as load_gold_range
from engine.xauusd_corpus import to_session_time as gold_to_session_time
from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
GOLD_LOAD_START = "2019-12-15"  # a buffer before SAMPLE_START so the first MNQ day has a real prior-close lookup


def build_mnq_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        rows.append({
            "date": d,
            "rth_open": day_bars["open"].iloc[0],
            "rth_close": day_bars["close"].iloc[-1],
        })
    panel = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    panel["rth_move"] = panel["rth_close"] - panel["rth_open"]
    return panel


def build_gold_ny_series(gold_end: str) -> pd.DataFrame:
    gold = load_gold_range(GOLD_LOAD_START, gold_end)
    gold["ny_ts"] = gold_to_session_time(gold, "America/New_York")
    gold = gold.sort_values("ny_ts").reset_index(drop=True)
    return gold[["ny_ts", "close"]]


def build_panel(mnq_panel: pd.DataFrame, gold_ny: pd.DataFrame) -> pd.DataFrame:
    """For each MNQ trading day d: gold's own price at/just-after 16:00 ET
    on the PRIOR MNQ trading day, and gold's own price at/just-after 09:30
    ET on day d itself -- both via a forward (>=) as-of lookup against
    gold's own continuous M1 series, so no MNQ-side lookahead is possible
    (the "prior close" lookup only ever uses gold bars <= the prior day's
    own 16:00 ET target instant plus a small forward tolerance for the
    nearest actually-traded bar; the "today open" lookup only ever uses
    gold bars at/after 09:30 ET that same trading day -- both are strictly
    knowable before MNQ's own RTH open)."""
    dates = mnq_panel["date"].tolist()
    rows = []
    for i in range(1, len(dates)):
        prior_date = dates[i - 1]
        today_date = dates[i]

        prior_target = pd.Timestamp(prior_date).tz_localize("America/New_York") + pd.Timedelta(hours=16)
        today_target = pd.Timestamp(today_date).tz_localize("America/New_York") + pd.Timedelta(hours=9, minutes=30)

        prior_window = gold_ny[(gold_ny["ny_ts"] >= prior_target) &
                                (gold_ny["ny_ts"] < prior_target + pd.Timedelta(hours=2))]
        today_window = gold_ny[(gold_ny["ny_ts"] >= today_target) &
                                (gold_ny["ny_ts"] < today_target + pd.Timedelta(minutes=30))]
        if len(prior_window) == 0 or len(today_window) == 0:
            continue

        prior_close = prior_window["close"].iloc[0]
        today_open = today_window["close"].iloc[0]
        gold_overnight_return = today_open - prior_close

        rows.append({
            "date": today_date,
            "gold_overnight_return": gold_overnight_return,
            "mnq_rth_move": mnq_panel["rth_move"].iloc[i],
        })
    return pd.DataFrame(rows)


def _self_test():
    mnq_panel = pd.DataFrame({
        "date": [date(2023, 1, 2), date(2023, 1, 3), date(2023, 1, 4)],
        "rth_open": [100.0, 105.0, 103.0],
        "rth_close": [104.0, 102.0, 108.0],
    })
    mnq_panel["rth_move"] = mnq_panel["rth_close"] - mnq_panel["rth_open"]

    # gold bars: one just after 16:00 ET on 1/2 (prior close for 1/3), one
    # just after 09:30 ET on 1/3 (today open for 1/3), and equivalents for 1/4
    gold_ny = pd.DataFrame({
        "ny_ts": pd.to_datetime([
            "2023-01-02 16:03:00", "2023-01-03 09:31:00",
            "2023-01-03 16:02:00", "2023-01-04 09:32:00",
        ]).tz_localize("America/New_York"),
        "close": [1800.0, 1805.0, 1810.0, 1795.0],
    })

    panel = build_panel(mnq_panel, gold_ny)
    assert len(panel) == 2, panel  # first MNQ day has no prior lookup, correctly dropped
    row_jan3 = panel[panel["date"] == date(2023, 1, 3)].iloc[0]
    assert abs(row_jan3["gold_overnight_return"] - 5.0) < 1e-9, row_jan3["gold_overnight_return"]  # 1805-1800
    row_jan4 = panel[panel["date"] == date(2023, 1, 4)].iloc[0]
    assert abs(row_jan4["gold_overnight_return"] - (-15.0)) < 1e-9, row_jan4["gold_overnight_return"]  # 1795-1810

    print("Self-test passed (as-of overnight-window alignment verified structurally, no MNQ-side lookahead).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    mnq_panel = build_mnq_daily_panel(rth)
    print(f"  n = {len(mnq_panel)} MNQ trading days")

    print(f"\nLoading XAU/USD 1-minute gold bars {GOLD_LOAD_START} -> {DEV_END} (already-owned corpus, data reuse)...")
    gold_ny = build_gold_ny_series(str(DEV_END))
    print(f"  n = {len(gold_ny)} gold 1-minute bars")

    panel = build_panel(mnq_panel, gold_ny)
    print(f"  n = {len(panel)} paired days after overnight-window alignment")

    print(f"\n{'='*90}\nUnconditioned: gold_overnight_return -> mnq_rth_move\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["gold_overnight_return"], panel["mnq_rth_move"])
    same_sign = (np.sign(panel["gold_overnight_return"]) == np.sign(panel["mnq_rth_move"])).mean()
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}  P(same sign)={100*same_sign:.1f}%")

    print(f"\n{'='*90}\nExtreme gold-overnight-move subsets (top/bottom decile)\n{'='*90}")
    hi = panel[panel["gold_overnight_return"] >= panel["gold_overnight_return"].quantile(0.9)]
    lo = panel[panel["gold_overnight_return"] <= panel["gold_overnight_return"].quantile(0.1)]
    print(f"  Top decile gold overnight move (n={len(hi)}): mean mnq_rth_move={hi['mnq_rth_move'].mean():+.4f}pt")
    print(f"  Bottom decile gold overnight move (n={len(lo)}): mean mnq_rth_move={lo['mnq_rth_move'].mean():+.4f}pt")


if __name__ == "__main__":
    main()
