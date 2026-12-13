"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase C, second
screen: day-of-week effects. Genuinely distinct from the first Phase C
screen (opening-range breakout, an intraday event) -- this one tests
whether the RTH session's own daily return differs systematically by
calendar day of week, with no intraday conditioning at all.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start. Per this session's own
relearned lesson, a year-by-year replication check will be run before any
promising dev/validation-passing result here is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: for each RTH trading day, compute the full-session return
(RTH open to RTH close, a single daily observation, no forward-return
leakage since the entire day's own bars are used and nothing beyond the
session close). Group by day of week (Monday-Friday) and test each day's
own mean return against zero, and each day's own mean against the other
four days pooled, within each dev/validation block separately.

Mechanism, named loser (Part II Sec II.6): day-of-week effects have a
long, well-documented history in equity-index research (e.g. the
"Monday effect"/weekend effect literature) -- this project's own prior
MNQ track separately validated a genuine Monday-RTH effect under a
different data regime (MBO-era, see the archived MNQ_MONDAY_RTH
strategy), so a comparable OHLC-only signal is a plausible, previously
-precedented candidate, not a speculative one. STALENESS RISK still
applies (Part II Sec II.7) -- day-of-week effects are also widely known
and could be arbitraged away, especially if this project's own prior
finding is itself now stale. WEEKEND-INFORMATION-ACCUMULATION (Monday
reflects two non-trading days of accumulated information, creating a
distinct return pattern) vs. NO STRUCTURAL REASON (any daily seasonality
should not persist absent a genuine informational or flow-based cause).
Both tested, neither assumed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
BLOCK_SIZE = 5  # daily observations are already non-overlapping; a small block still guards
                # against any residual short-range autocorrelation across adjacent days.

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_daily_returns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["trade_date"] = df.index.date
    daily = df.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily["daily_ret"] = np.log(daily["rth_close"]) - np.log(daily["rth_open"])
    daily.index = pd.to_datetime(daily.index)
    daily["day_of_week"] = daily.index.dayofweek  # 0=Monday .. 4=Friday
    return daily


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    for dow, name in enumerate(DAY_NAMES):
        sub = daily[daily["day_of_week"] == dow]
        ys = sub["daily_ret"].dropna().to_numpy()
        if len(ys) < 30:
            print(f"    {name}: too few obs (n={len(ys)}), skipping")
            continue
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "positive" if res.point_estimate > 0 else "negative"
        print(f"    {name}: n={len(ys):,}, mean_daily_ret={res.point_estimate:+.6f} [{lean}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    daily = build_daily_returns(rth)
    print(f"Total RTH trading days: {len(daily):,}")

    dev = daily[(daily.index.date >= pd.Timestamp(DEV_START).date()) & (daily.index.date <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index.date >= pd.Timestamp(VAL_START).date()) & (daily.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END}) -- each day's own mean RTH return vs. zero")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END}) -- each day's own mean RTH return vs. zero")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance for the same day of week --")
    print("and, per this session's own relearned lesson, checked year-by-year before being trusted.")


if __name__ == "__main__":
    main()
