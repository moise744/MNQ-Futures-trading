"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does the SKEWNESS of the prior RTH day's
own 1-minute return distribution -- a higher-moment measure genuinely
distinct from every mean/variance-based construction tried this session --
predict the following day's own RTH direction?

Skewness captures asymmetry: a day built from mostly small, calm up-ticks
punctuated by a few sharp down-spikes (negative skew, a "fear"/crash-risk
signature) is a genuinely different condition from a day built from mostly
small down-ticks punctuated by a few sharp up-spikes (positive skew), even
if both days end up with an identical net close-to-open change, an
identical realized range, and an identical volume-imbalance reading (all
already-tested measures this session). No prior candidate on this project
uses a distributional-shape (third-moment) statistic at all.

Genuinely distinct from every already-closed construction:
- H_WWWWW (close vs. own VWAP) and H_XXXXX (streak length) both use only
  first-moment (mean/level) information about the prior day(s).
- The up/down volume-imbalance idea (ruled out this session) measures
  which DIRECTION most volume traded in, not the SHAPE of the minute-by-
  minute return distribution.
- AAAAA/BBBBB (this project's own already-SUPPORTED volatility-persistence
  family) uses realized RANGE (a second-moment-adjacent measure), never
  skewness, and predicts forward magnitude, not direction.

Mechanism (0.6): a day whose own intraday return distribution is strongly
negatively skewed reflects concentrated, sharp downside shocks against a
generally calm backdrop -- a pattern consistent with acute, event-driven
selling pressure (news, forced liquidation) rather than broad, sustained
directional conviction. Such sharp, concentrated moves are more prone to
short-term overshoot and next-day reversion than a day whose own decline
was spread evenly across many bars (which would show closer to zero or
even positive skew despite an identical net decline). Predicted sign:
POSITIVE correlation between prior-day skew and next-day return (a more
negatively-skewed prior day predicts a HIGHER, i.e. reverting, next-day
return -- the classic mean-reversion-after-a-sharp-shock story). Named
loser: a participant extrapolating a day's own net change without
distinguishing a broad, evenly-distributed move from a handful of sharp,
concentrated spikes that produced the identical net result.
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


def build_daily_skew(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        if len(day_bars) < 60:
            continue
        bar_returns = (day_bars["close"] - day_bars["open"]).to_numpy()
        skew = stats.skew(bar_returns)
        rows.append({
            "date": d,
            "skew": skew,
            "rth_move": day_bars["close"].iloc[-1] - day_bars["open"].iloc[0],
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_panel(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.sort_values("date").reset_index(drop=True)
    daily["prior_skew"] = daily["skew"].shift(1)
    panel = daily.dropna(subset=["prior_skew"]).reset_index(drop=True)
    return panel[["date", "prior_skew", "rth_move"]]


def _self_test():
    # 60 mostly-calm small-up bars, plus a few sharp down-spikes -> negative skew.
    n = 57
    rng = np.random.default_rng(0)
    calm = rng.normal(0.5, 0.3, n)
    spikes = np.array([-8.0, -9.0, -7.5])
    bar_returns = np.concatenate([calm, spikes])
    opens = np.cumsum(np.concatenate([[100.0], bar_returns[:-1]]))
    closes = opens + bar_returns
    highs = np.maximum(opens, closes) + 0.2
    lows = np.minimum(opens, closes) - 0.2

    idx = pd.to_datetime(["2023-01-02"] * len(bar_returns) + ["2023-01-03"] * len(bar_returns))
    # Day 2: the mirror -- mostly calm small-down bars plus a few sharp up-spikes -> positive skew.
    calm2 = rng.normal(-0.5, 0.3, n)
    spikes2 = np.array([8.0, 9.0, 7.5])
    bar_returns2 = np.concatenate([calm2, spikes2])
    opens2 = np.cumsum(np.concatenate([[110.0], bar_returns2[:-1]]))
    closes2 = opens2 + bar_returns2
    highs2 = np.maximum(opens2, closes2) + 0.2
    lows2 = np.minimum(opens2, closes2) - 0.2

    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * len(bar_returns) + [date(2023, 1, 3)] * len(bar_returns2),
        "open": np.concatenate([opens, opens2]),
        "close": np.concatenate([closes, closes2]),
        "high": np.concatenate([highs, highs2]),
        "low": np.concatenate([lows, lows2]),
        "volume": np.full(len(bar_returns) + len(bar_returns2), 100),
    }, index=idx)

    daily = build_daily_skew(rth)
    assert len(daily) == 2, daily
    row1 = daily[daily["date"] == date(2023, 1, 2)].iloc[0]
    row2 = daily[daily["date"] == date(2023, 1, 3)].iloc[0]
    assert row1["skew"] < -0.5, row1["skew"]  # negatively skewed (sharp down-spikes)
    assert row2["skew"] > 0.5, row2["skew"]   # positively skewed (sharp up-spikes)

    print("Self-test passed (intraday return-skewness construction verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_skew(rth)
    print(f"  n = {len(daily)} trading days")

    panel = build_panel(daily)
    print(f"  n = {len(panel)} paired days after one-day lag")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE): prior_skew -> today's rth_move (predicted POSITIVE, reversion-after-shock)\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["prior_skew"], panel["rth_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["prior_skew"], grp["rth_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")

    print(f"\n{'='*90}\nExtreme skew subsets (top/bottom decile, for reference only)\n{'='*90}")
    hi = panel[panel["prior_skew"] >= panel["prior_skew"].quantile(0.9)]
    lo = panel[panel["prior_skew"] <= panel["prior_skew"].quantile(0.1)]
    print(f"  Top decile (strongly positive skew, n={len(hi)}): mean next rth_move={hi['rth_move'].mean():+.4f}pt")
    print(f"  Bottom decile (strongly negative skew, n={len(lo)}): mean next rth_move={lo['rth_move'].mean():+.4f}pt")


if __name__ == "__main__":
    main()
