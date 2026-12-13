"""OHLC-Based Technical Edge Discovery Program -- literature-grounded
screen: the turn-of-the-month effect, following Ariel (1987) and
Lakonishok & Smidt (1988), "Are Seasonal Anomalies Real? A Ninety-Year
Perspective," Review of Financial Studies 1(4): 403-425.

Per the owner's own explicit direction this session ("read academic
papers... deep research"), grounded in a specific, peer-reviewed,
extensively-replicated finding (Part II Sec II.11's own source
hierarchy) -- confirmed over 109 years (1897-2005) of DJIA/CRSP data and
internationally (per this screen's own verification search).

Published finding: the four-trading-day window beginning with the LAST
trading day of a calendar month and ending with the THIRD trading day of
the following month accounts for essentially ALL of the positive return
to the broad market -- average daily returns of roughly 12 basis points
in that window, versus close to zero on every other day.

Genuinely distinct from every prior screen this session: conditions on
POSITION WITHIN THE CALENDAR MONTH (a day's own trading-day-of-month
index), a time dimension never touched this session -- Phase C's own
prior day-of-week screen (Monday effect, MARGINAL) conditions on a
completely different calendar cycle (7-day week vs. ~21-trading-day
month) with no necessary relationship to this one.

Mechanism, named loser (Part II Sec II.6): the original literature cites
institutional cash-flow and portfolio-rebalancing patterns concentrated
at month boundaries (payroll-driven retirement-account contributions,
month-end institutional rebalancing, pension fund flows) as the
plausible driver -- participants NOT positioned for this mechanical,
recurring flow are the structurally slow counterparty. STALENESS RISK
(Part II Sec II.7) applies explicitly: this is one of the most famous,
widely-published calendar anomalies in the finance literature, so any
positive replication is treated with the same skepticism already applied
to the day-of-week and round-number screens.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start; a year-by-year
replication check will be run before any promising dev/validation-
passing result is reported as encouraging, per this session's own
relearned lesson.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
BLOCK_SIZE = 5

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def to_rth(df: pd.DataFrame) -> pd.DataFrame:
    idx_ny = df.index.tz_convert("America/New_York")
    mask = (idx_ny.time >= pd.Timestamp(RTH_START).time()) & (idx_ny.time <= pd.Timestamp(RTH_END).time())
    out = df.loc[mask].copy()
    out.index = idx_ny[mask]
    return out


def build_daily(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["trade_date"] = df.index.date
    daily = df.groupby("trade_date").agg(rth_open=("open", "first"), rth_close=("close", "last"))
    daily["daily_ret"] = np.log(daily["rth_close"]) - np.log(daily["rth_open"])
    daily.index = pd.to_datetime(daily.index)

    # Trading-day-of-month index (1-based, causal -- purely a calendar-position label, no
    # lookahead) and last-trading-day-of-month flag, both computed from the trading calendar
    # itself (the actual sequence of RTH days present in this corpus), not a naive calendar-date
    # count that would misdate around weekends/holidays.
    daily["month_key"] = daily.index.to_period("M")
    daily["trading_day_of_month"] = daily.groupby("month_key").cumcount() + 1
    month_sizes = daily.groupby("month_key")["trading_day_of_month"].transform("max")
    daily["is_last_trading_day"] = daily["trading_day_of_month"] == month_sizes

    # Turn-of-month window (Lakonishok & Smidt 1988's own exact definition): the last trading day
    # of month M, plus the first three trading days of month M+1.
    is_last = daily["is_last_trading_day"]
    is_first_three_next = daily["trading_day_of_month"].isin([1, 2, 3])
    # A "first three of month" day only counts if the PRECEDING day was the prior month's own
    # last trading day, per the literature's own strict 4-day-window definition -- but since every
    # month's own days 1-3 are, by construction, always adjacent to that month's own last-trading-
    # day predecessor in a continuous trading calendar, this reduces to simply combining both
    # flags directly.
    daily["is_tom_window"] = is_last | is_first_three_next
    return daily


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    for window_name, mask in [("TURN-OF-MONTH window (last day + first 3)", daily["is_tom_window"]),
                               ("REST-OF-MONTH (all other days)", ~daily["is_tom_window"])]:
        ys = daily.loc[mask, "daily_ret"].dropna().to_numpy()
        if len(ys) < 30:
            print(f"    {window_name}: too few obs (n={len(ys)}), skipping")
            continue
        res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "positive" if res.point_estimate > 0 else "negative"
        print(f"    {window_name}: n={len(ys):,}, mean_daily_ret={res.point_estimate:+.6f} [{lean}], "
              f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")


def run_year(daily: pd.DataFrame, year: int):
    sub = daily[(daily.index.year == year) & daily["is_tom_window"]]
    ys = sub["daily_ret"].dropna().to_numpy()
    if len(ys) < 10:
        print(f"  {year}: too few obs (n={len(ys)}), skipping")
        return
    res = block_bootstrap_mean(ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "positive" if res.point_estimate > 0 else "negative"
    print(f"  {year}: n={len(ys):,}, mean_daily_ret={res.point_estimate:+.6f} [{lean}], p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    daily = build_daily(rth)
    n_tom = daily["is_tom_window"].sum()
    print(f"Total RTH trading days: {len(daily):,}  Turn-of-month days: {n_tom:,}")

    dev = daily[(daily.index.date >= pd.Timestamp(DEV_START).date()) & (daily.index.date <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index.date >= pd.Timestamp(VAL_START).date()) & (daily.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nYear-by-year replication (turn-of-month window only)")
    print("=" * 78)
    for year in [2020, 2021, 2022, 2023, 2024, 2025]:
        run_year(daily, year)

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Literature-grounded (Ariel 1987 / Lakonishok & Smidt 1988). Split-sample discipline")
    print("(Part I Sec 10): only encouraging if BOTH blocks agree in sign and significance --")
    print("checked year-by-year before being trusted, per this session's own relearned lesson.")


if __name__ == "__main__":
    main()
