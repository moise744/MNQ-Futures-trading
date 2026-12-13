"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): does MNQ's own morning trend (09:30 open ->
14:00 ET) predict the LAST HOUR of the session's (15:00 -> 16:00 ET close)
own direction -- confirmation (the day's established trend extends into the
close, e.g. via late-day institutional/index rebalancing flow, a mechanism
explicitly named in the Kathy Lien corpus via a NYSE floor veteran's own
market-on-close order-imbalance observations) vs. reversal (a mean-reverting
give-back into the close).

Genuinely distinct from every already-closed MNQ construction:
- H_FFFF tests the single first 1-minute bar.
- H_QQQQ tests a DIFFERENT window (10:15-11:15 ET), first-5-min vs.
  remaining-55-min, predicting persistence.
- H_RRRR/H_SSSS test a 60-minute trend filter's interaction with 1-minute
  counter-trend moves, not the LAST HOUR of the session specifically.
- H_GGGGG (VIX-conditioned opening-range breakout) and every Bollinger/
  efficiency-ratio family member operate on much shorter (10-30 minute)
  horizons, not a full-morning-to-close relationship.
No MNQ hypothesis in this project's history has tested the specific
morning-trend -> last-hour-of-session relationship.

Mechanism (RESEARCH_RULES.md 0.6): index funds, ETFs, and other benchmark-tracking
flow disproportionately execute in the final trading hour (a well-documented,
named phenomenon -- market-on-close order imbalances), and this flow tends to
be directionally aligned with the day's own already-established trend (funds
rebalancing toward, not against, a day's realized move) rather than random --
predicting late-session continuation of the morning trend, not reversal.
Named loser: a trader assuming the market is "due for a pullback" late in a
trending day and fading the established move into the close.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
MORNING_CHECKPOINT = time(14, 0)
LAST_HOUR_START = time(15, 0)


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    """morning_move = close(14:00) - open(09:30); last_hour_move =
    close(16:00-equivalent, last available bar) - close(15:00). Both
    strictly realized, sequential, no lookahead."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        open_bar = day_bars[day_bars["ny_time"] == time(9, 30)]
        checkpoint_bar = day_bars[day_bars["ny_time"] == MORNING_CHECKPOINT]
        last_hour_start_bar = day_bars[day_bars["ny_time"] == LAST_HOUR_START]
        if len(open_bar) != 1 or len(checkpoint_bar) != 1 or len(last_hour_start_bar) != 1:
            continue
        session_open = open_bar.iloc[0]["open"]
        checkpoint_close = checkpoint_bar.iloc[0]["close"]
        last_hour_open = last_hour_start_bar.iloc[0]["close"]
        session_close = day_bars.iloc[-1]["close"]
        morning_move = checkpoint_close - session_open
        last_hour_move = session_close - last_hour_open
        rows.append({"date": d, "morning_move": morning_move, "last_hour_move": last_hour_move})
    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary case: a day with a clean +12pt morning uptrend and
    a clean +4pt continuation in the last hour -- confirms both legs are
    measured independently and correctly."""
    d = date(2024, 1, 2)
    rows = []
    for m in range(9 * 60 + 30, 16 * 60 + 1):
        hh, mm = divmod(m, 60)
        t = time(hh, mm)
        if m <= 14 * 60:
            price = 100.0 + (m - (9 * 60 + 30)) * (12.0 / (14 * 60 - (9 * 60 + 30)))
        elif m < 15 * 60:
            price = 112.0  # flat mid-afternoon lull
        else:
            price = 112.0 + (m - 15 * 60) * (4.0 / 60.0)
        rows.append({"trading_date": d, "ny_time": t, "open": price, "high": price + 0.5,
                     "low": price - 0.5, "close": price})
    rth = pd.DataFrame(rows)
    panel = build_panel(rth)
    assert len(panel) == 1, f"expected exactly 1 day, got {len(panel)}"
    row = panel.iloc[0]
    assert abs(row["morning_move"] - 12.0) < 0.6, row["morning_move"]
    assert abs(row["last_hour_move"] - 4.0) < 0.6, row["last_hour_move"]
    print("Self-test passed: morning-trend and last-hour moves measured correctly.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    panel = build_panel(rth)
    print(f"  n = {len(panel)} trading days with all checkpoints present")

    print(f"\n{'='*90}\nUnconditioned: does the morning trend predict the LAST HOUR's own direction (confirmation expected)?\n{'='*90}")
    r, p = stats.pearsonr(panel["morning_move"], panel["last_hour_move"])
    print(f"  corr(morning_move, last_hour_move) = {r:+.4f}  p={p:.4f}  n={len(panel)}")
    print(f"  mean morning_move={panel['morning_move'].mean():+.4f}  mean last_hour_move={panel['last_hour_move'].mean():+.4f}")

    print(f"\n{'='*90}\nYear-by-year robustness\n{'='*90}")
    panel["year"] = pd.to_datetime(panel["date"]).dt.year
    for yr, grp in panel.groupby("year"):
        r, p = stats.pearsonr(grp["morning_move"], grp["last_hour_move"])
        print(f"  {yr}: n={len(grp)}  corr={r:+.4f}  p={p:.4f}  mean_morning={grp['morning_move'].mean():+.2f}  mean_lasthour={grp['last_hour_move'].mean():+.2f}")


if __name__ == "__main__":
    main()
