"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the prior trading day's own
UP-volume-vs-DOWN-volume imbalance (a pure volume-FLOW measure, not a price
level) predict the following day's own RTH direction?

For each 1-minute RTH bar within a day, classify its own volume as "up"
(close > open) or "down" (close < open); flat bars (close == open)
contribute to neither. `volume_imbalance = (up_volume - down_volume) /
(up_volume + down_volume)`, in [-1, +1] -- normalized so it is comparable
across days/regimes with very different absolute volume levels (unlike a
raw volume difference, which would be dominated by whichever days simply
traded more overall).

Genuinely distinct from every already-closed construction:
- H_WWWWW (prior-day RTH close relative to that day's own RTH-only VWAP)
  measures WHERE THE PRICE ENDED UP relative to a volume-weighted average
  price level. This measures WHICH DIRECTION MOST OF THE VOLUME ITSELF
  TRADED IN, independent of where the close ended up -- a day can close
  essentially flat (near-zero close_vs_vwap) while still showing a
  strongly lopsided volume_imbalance (e.g., a sharp down-volume selloff in
  the morning fully round-tripped by a quieter, lower-volume grind back up
  into the close) -- information WWWWW's own price-level measure cannot
  see at all.
- H_CCCC/H_DDDD (single 1-MINUTE bar volume vs. its own trailing 20-MINUTE
  average, a fast momentum/reversal bet held 10 minutes intraday) operate
  at an entirely different, much shorter same-day timescale and predict a
  same-day outcome, not the FOLLOWING day's direction.
- H_UUUUU (the opening 30-min WINDOW's own aggregate relative volume,
  conditioning that SAME window's own net price move) is a same-day,
  same-window construction. This is a FULL prior RTH DAY's own volume
  FLOW DIRECTION, lagged one full trading day.
- H_XXXXX (consecutive same-direction-DAY streak length) uses only price
  direction, no volume information at all.

Mechanism (0.6): heavily one-sided volume flow (most of a day's own
trading volume occurring on up-ticking bars, or on down-ticking bars)
reflects genuine, broadly-distributed participation on one side of the
market that session -- a materially different, richer signal than the
day's own net price change alone, which can be produced by a small number
of large trades and says nothing about how broadly-distributed the
day's own buying or selling pressure actually was. Named loser: a
participant reading only the day's own closing price change, missing that
the underlying volume flow beneath it was heavily one-sided (or, in the
reverse case, missing genuine broad participation on a day that happened
to close roughly flat).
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


def build_daily_volume_imbalance(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        # Cast to float BEFORE summing/subtracting -- the real corpus's own `volume` column is uint64;
        # an unsigned-minus-unsigned subtraction silently wraps around to a huge positive number whenever
        # down_vol > up_vol, rather than producing a negative value. Caught via a direct post-hoc sanity
        # check (492 of 1032 rows landed outside the mathematically required [-1,1] bound) before this
        # candidate's own Discovery-phase conclusion was trusted -- RESEARCH_RULES.md 0.7 boundary-case discipline.
        volume = day_bars["volume"].astype(float)
        up_mask = day_bars["close"] > day_bars["open"]
        down_mask = day_bars["close"] < day_bars["open"]
        up_vol = volume[up_mask].sum()
        down_vol = volume[down_mask].sum()
        total = up_vol + down_vol
        if total <= 0:
            continue
        rth_open = day_bars["open"].iloc[0]
        rth_close = day_bars["close"].iloc[-1]
        rows.append({
            "date": d,
            "volume_imbalance": (up_vol - down_vol) / total,
            "rth_move": rth_close - rth_open,
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_panel(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.sort_values("date").reset_index(drop=True)
    daily["prior_volume_imbalance"] = daily["volume_imbalance"].shift(1)
    panel = daily.dropna(subset=["prior_volume_imbalance"]).reset_index(drop=True)
    return panel[["date", "prior_volume_imbalance", "rth_move"]]


def _self_test():
    idx = pd.to_datetime(["2023-01-02"] * 4 + ["2023-01-03"] * 4)
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * 4 + [date(2023, 1, 3)] * 4,
        # Day 1: mostly UP-ticking bars carry the heavy volume (lopsided up flow), even though the day's own
        # net close-to-open change is modest.
        "open": [100.0, 100.5, 101.0, 101.3, 105.0, 104.8, 104.5, 104.2],
        "close": [100.5, 101.0, 101.3, 101.2, 104.8, 104.5, 104.2, 104.5],
        # dtype deliberately matches the real corpus's own uint64 volume column -- this is exactly the
        # boundary case that caught the unsigned-subtraction-overflow bug fixed above; a plain int/float
        # self-test volume array would NOT have caught it.
        "volume": np.array([500, 500, 500, 50, 500, 500, 500, 50], dtype=np.uint64),
    }, index=idx)
    daily = build_daily_volume_imbalance(rth)
    assert len(daily) == 2, daily
    row1 = daily[daily["date"] == date(2023, 1, 2)].iloc[0]
    row2 = daily[daily["date"] == date(2023, 1, 3)].iloc[0]
    assert -1.0 <= row1["volume_imbalance"] <= 1.0, row1["volume_imbalance"]  # must stay within the
    assert -1.0 <= row2["volume_imbalance"] <= 1.0, row2["volume_imbalance"]  # mathematically required bound
    assert row1["volume_imbalance"] > 0.5, row1["volume_imbalance"]  # heavy up-volume day
    assert row2["volume_imbalance"] < -0.5, row2["volume_imbalance"]  # heavy down-volume day

    panel = build_panel(daily)
    assert len(panel) == 1, panel
    assert abs(panel.iloc[0]["prior_volume_imbalance"] - row1["volume_imbalance"]) < 1e-9

    print("Self-test passed (up/down volume-flow imbalance construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_volume_imbalance(rth)
    print(f"  n = {len(daily)} MNQ trading days")

    panel = build_panel(daily)
    print(f"  n = {len(panel)} paired days after one-day lag")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE, no subsetting): prior_volume_imbalance -> today's rth_move\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["prior_volume_imbalance"], panel["rth_move"])
    same_sign = (np.sign(panel["prior_volume_imbalance"]) == np.sign(panel["rth_move"])).mean()
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}  P(same sign)={100*same_sign:.1f}%")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["prior_volume_imbalance"], grp["rth_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")

    print(f"\n{'='*90}\nExtreme imbalance subsets (top/bottom decile, for reference only)\n{'='*90}")
    hi = panel[panel["prior_volume_imbalance"] >= panel["prior_volume_imbalance"].quantile(0.9)]
    lo = panel[panel["prior_volume_imbalance"] <= panel["prior_volume_imbalance"].quantile(0.1)]
    print(f"  Top decile (heavy prior UP-volume, n={len(hi)}): mean next rth_move={hi['rth_move'].mean():+.4f}pt")
    print(f"  Bottom decile (heavy prior DOWN-volume, n={len(lo)}): mean next rth_move={lo['rth_move'].mean():+.4f}pt")


if __name__ == "__main__":
    main()
