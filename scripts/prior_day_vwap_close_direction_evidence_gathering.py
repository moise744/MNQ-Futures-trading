"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does yesterday's own RTH session closing
ABOVE or BELOW its own RTH-only VWAP predict TODAY's own RTH direction?

Genuinely distinct from every already-closed construction:
- H_TTT (decisive session-VWAP CROSS momentum, same-day) uses a full-
  Globex-session VWAP (reset at the 23:00 UTC boundary, `engine.features.
  session_vwap.session_cumulative_vwap`) and trades a CROSSING event
  intraday, same day, 10-minute hold. This instead: (a) uses a purely
  RTH-only VWAP (09:30-16:00 ET bars only, no overnight contribution --
  the genuine institutional RTH benchmark, not a 24-hour blend), (b) reads
  the STATE at RTH close (above/below, and by how much), not a crossing
  event, and (c) is a full ONE-TRADING-DAY-LAGGED predictor of the
  FOLLOWING day's own RTH move -- entirely different timescale and
  economic story from TTT's same-day intraday momentum bet.
- H_NN (overnight gap-FILL reversion) uses the raw close-to-close price gap
  as its predictor. This uses a volume-weighted measure of WHERE within the
  day's own trading activity the close settled -- a day can close at the
  identical price level as the prior day's close (zero gap) yet still show
  a strongly positive or negative close-vs-VWAP reading, depending on
  whether that closing print was reached via late buying pressure (paying
  up, above the day's own volume-weighted average) or late selling
  pressure (below it) -- information the raw gap alone cannot see.

Mechanism (0.6): institutional execution algorithms (VWAP-benchmarked
orders) are widely used and widely disclosed as a standard institutional
practice (the Kathy Lien / BK Asset Management corpus itself repeatedly
references VWAP as a professional reference level). A session closing above
its own RTH VWAP means buyers were willing to pay a premium to the day's
own average traded price specifically into the close -- a sign of genuine,
still-active buying pressure that a same-day gap measure cannot distinguish
from an early, already-exhausted rally. Named loser: a participant reading
only the day's net price change, missing that a flat or even negative day
that nonetheless closed ABOVE its own VWAP reflects real buying strength
building into the close, likely to persist into the next session.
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


def build_daily_close_vs_vwap(rth: pd.DataFrame) -> pd.DataFrame:
    """One row per RTH trading day: the day's own RTH-only VWAP (cumulative
    typical-price*volume / cumulative volume over RTH bars only, no
    overnight contribution), the day's own RTH close, the day's own RTH
    open, and the day's own RTH net move -- all strictly within-day, no
    lookahead."""
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        if len(day_bars) < 60:
            continue
        typical = (day_bars["high"] + day_bars["low"] + day_bars["close"]) / 3.0
        pv = (typical * day_bars["volume"]).sum()
        vol = day_bars["volume"].sum()
        if vol <= 0:
            continue
        day_vwap = pv / vol
        rth_open = day_bars["open"].iloc[0]
        rth_close = day_bars["close"].iloc[-1]
        rows.append({
            "date": d,
            "rth_open": rth_open,
            "rth_close": rth_close,
            "rth_move": rth_close - rth_open,
            "day_vwap": day_vwap,
            "close_vs_vwap": rth_close - day_vwap,
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_panel(daily: pd.DataFrame) -> pd.DataFrame:
    """Lag close_vs_vwap by exactly one trading day -- predictor known at
    the close of day D-1 (well before day D's own RTH open), target is
    day D's own RTH move."""
    daily = daily.sort_values("date").reset_index(drop=True)
    daily["prior_close_vs_vwap"] = daily["close_vs_vwap"].shift(1)
    panel = daily.dropna(subset=["prior_close_vs_vwap"]).reset_index(drop=True)
    return panel[["date", "prior_close_vs_vwap", "rth_move"]]


def _self_test():
    # Day 1 (Jan-2): 60 flat, low-volume bars around 100, then a final heavy-volume bar printing well
    # ABOVE that level -- pulls the close to a genuine premium over the day's own volume-weighted VWAP.
    n_flat = 60
    day1_open = np.full(n_flat, 100.0)
    day1_close = np.full(n_flat, 100.0)
    day1_high = np.full(n_flat, 100.2)
    day1_low = np.full(n_flat, 99.8)
    day1_vol = np.full(n_flat, 10)
    day1_open = np.concatenate([day1_open, [100.0]])
    day1_close = np.concatenate([day1_close, [103.0]])  # a genuine late premium print
    day1_high = np.concatenate([day1_high, [103.2]])
    day1_low = np.concatenate([day1_low, [99.9]])
    day1_vol = np.concatenate([day1_vol, [2000]])  # heavy volume on that final premium print

    # Day 2 (Jan-3): the mirror -- flat around 105, then a final heavy-volume bar printing well BELOW.
    day2_open = np.full(n_flat, 105.0)
    day2_close = np.full(n_flat, 105.0)
    day2_high = np.full(n_flat, 105.2)
    day2_low = np.full(n_flat, 104.8)
    day2_vol = np.full(n_flat, 10)
    day2_open = np.concatenate([day2_open, [105.0]])
    day2_close = np.concatenate([day2_close, [102.0]])
    day2_high = np.concatenate([day2_high, [105.1]])
    day2_low = np.concatenate([day2_low, [101.8]])
    day2_vol = np.concatenate([day2_vol, [2000]])

    idx = pd.to_datetime(["2023-01-02"] * (n_flat + 1) + ["2023-01-03"] * (n_flat + 1))
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * (n_flat + 1) + [date(2023, 1, 3)] * (n_flat + 1),
        "open": np.concatenate([day1_open, day2_open]),
        "close": np.concatenate([day1_close, day2_close]),
        "high": np.concatenate([day1_high, day2_high]),
        "low": np.concatenate([day1_low, day2_low]),
        "volume": np.concatenate([day1_vol, day2_vol]),
    }, index=idx)
    daily = build_daily_close_vs_vwap(rth)
    assert len(daily) == 2, daily
    # 1/2: heavy late-volume premium print pulls the day's own VWAP up toward it, but the close (103.0)
    # still sits ABOVE the blended VWAP (which is dragged down by 60 flat bars at 100.0) -> positive.
    row1 = daily[daily["date"] == date(2023, 1, 2)].iloc[0]
    assert row1["close_vs_vwap"] > 0, row1["close_vs_vwap"]
    row2 = daily[daily["date"] == date(2023, 1, 3)].iloc[0]
    assert row2["close_vs_vwap"] < 0, row2["close_vs_vwap"]

    panel = build_panel(daily)
    assert len(panel) == 1, panel  # first day has no prior lag, correctly dropped
    row2 = panel.iloc[0]
    assert row2["date"] == date(2023, 1, 3)
    assert abs(row2["prior_close_vs_vwap"] - row1["close_vs_vwap"]) < 1e-9

    print("Self-test passed (RTH-only session VWAP and one-day lag construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_close_vs_vwap(rth)
    print(f"  n = {len(daily)} MNQ trading days")

    panel = build_panel(daily)
    print(f"  n = {len(panel)} paired days after one-day lag")

    print(f"\n{'='*90}\nUnconditioned: prior_close_vs_vwap -> today's rth_move\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["prior_close_vs_vwap"], panel["rth_move"])
    same_sign = (np.sign(panel["prior_close_vs_vwap"]) == np.sign(panel["rth_move"])).mean()
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}  P(same sign)={100*same_sign:.1f}%")

    print(f"\n{'='*90}\nExtreme prior close-vs-VWAP subsets (top/bottom decile)\n{'='*90}")
    hi = panel[panel["prior_close_vs_vwap"] >= panel["prior_close_vs_vwap"].quantile(0.9)]
    lo = panel[panel["prior_close_vs_vwap"] <= panel["prior_close_vs_vwap"].quantile(0.1)]
    print(f"  Top decile (closed well ABOVE own VWAP, n={len(hi)}): mean next rth_move={hi['rth_move'].mean():+.4f}pt")
    print(f"  Bottom decile (closed well BELOW own VWAP, n={len(lo)}): mean next rth_move={lo['rth_move'].mean():+.4f}pt")


if __name__ == "__main__":
    main()
