"""OHLC-Based Technical Edge Discovery Program -- literature-grounded
screen: intraday momentum (first-half-hour return predicts last-half-hour
return), replicating the core finding of Gao, Han, Li & Zhou, "Market
Intraday Momentum," Journal of Financial Economics 129 (2018) 394-414.

Per the owner's own explicit direction this session ("read academic
papers... deep research"), this candidate is grounded in a specific,
peer-reviewed, published finding rather than an internally-generated
construction -- Part II Sec II.11's own source hierarchy treats academic
literature as a hypothesis generator, evaluated fresh on this program's
own instrument and data, never assumed to transfer without being tested.

Original finding (SPY, 1993-2013, half-hourly bars): the return from the
previous day's close to 10:00 AM ET ("first half-hour return") positively
predicts the return from 3:30 PM to 4:00 PM ET ("last half-hour return"),
scaled slope 6.94, p<0.01, R^2=1.6% unconditionally, R^2 up to 3.3% when
first-half-hour volatility is high. Two named theoretical mechanisms are
cited in the original paper: Bogousslavsky's (2016) infrequent
portfolio-rebalancing model (institutional investors rebalance in blocks
near the close, mechanically linking the morning's move to closing
trades) and a late-informed-trading model (investors who process morning
information more slowly trade on it later in the day, near the close).
Named loser (Part II Sec II.6): early, fast/informed traders who acted on
the first-half-hour's own information are on the winning side of the
counterparties who trade later (near the close) on the same information,
whether due to slower information processing or scheduled/mechanical
rebalancing flow.

Adaptation for this program (disclosed explicitly): the original paper's
own "first half-hour" spans the PRIOR DAY'S CLOSE to 10:00 AM (i.e.
includes the overnight gap, since SPY has no continuous overnight
session in the way MNQ futures do). This program's own primary
construction restricts to RTH-only (Part I Sec 3/Sec 19 -- final
deployment is intraday-only), so the RTH-ONLY version tested here (RTH
open 09:30 to 10:00, predicting RTH 15:30 to close 16:00, entirely
within a single session, no overnight information) is a deliberate,
disclosed adaptation of the published construction, not an identical
replication -- a genuinely different, and arguably cleaner, test for
this project's own deployment constraints.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start. Per this session's own
relearned lesson, a year-by-year replication check will be run before any
promising dev/validation-passing result is reported as encouraging. Per
the original paper's own finding that the effect is volatility-regime
dependent, a volatility-regime-conditioned version is also tested,
reusing this session's own already-built regime-conditioning
infrastructure (Phase D) -- pre-specified here, not a post-hoc rescue.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

RTH_START, RTH_END = "09:30", "16:00"
FIRST_WINDOW_END = "09:59"    # RTH open (09:30) through 09:59 inclusive -- first 30 minutes
LAST_WINDOW_START = "15:30"   # 15:30 through session close (15:59 inclusive) -- last 30 minutes
BLOCK_SIZE = 5

DAILY_VOL_WINDOW_DAYS = 20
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
    df["time_of_day"] = df.index.time

    first_mask = df["time_of_day"] <= pd.Timestamp(FIRST_WINDOW_END).time()
    last_mask = df["time_of_day"] >= pd.Timestamp(LAST_WINDOW_START).time()

    first_open = df.loc[first_mask].groupby("trade_date")["open"].first()
    first_close = df.loc[first_mask].groupby("trade_date")["close"].last()
    last_open = df.loc[last_mask].groupby("trade_date")["open"].first()
    last_close = df.loc[last_mask].groupby("trade_date")["close"].last()

    daily = pd.DataFrame({
        "first_open": first_open, "first_close": first_close,
        "last_open": last_open, "last_close": last_close,
    }).dropna()
    daily["first_half_hour_ret"] = np.log(daily["first_close"]) - np.log(daily["first_open"])
    daily["last_half_hour_ret"] = np.log(daily["last_close"]) - np.log(daily["last_open"])
    daily.index = pd.to_datetime(daily.index)

    # Same daily realized-volatility regime variable used in Phase D, for the pre-specified
    # volatility-conditioned extension below (reused infrastructure, Part II Sec II.8).
    day_open = df.groupby("trade_date")["open"].first()
    day_close = df.groupby("trade_date")["close"].last()
    day_ret = np.log(day_close) - np.log(day_open)
    daily_realized_vol = day_ret.rolling(DAILY_VOL_WINDOW_DAYS).std().shift(1)
    daily_realized_vol.index = pd.to_datetime(daily_realized_vol.index)
    daily["daily_realized_vol"] = daily_realized_vol
    return daily


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = daily.dropna(subset=["first_half_hour_ret", "last_half_hour_ret"])
    xs = sub["first_half_hour_ret"].to_numpy()
    ys = sub["last_half_hour_ret"].to_numpy()
    res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    interp = "MOMENTUM (matches GHLZ)" if res.point_estimate > 0 else "REVERSAL (contradicts GHLZ)"
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  UNCONDITIONAL: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], p={res.p_value:.4f} [{sig}], "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    vol_sub = sub.dropna(subset=["daily_realized_vol"])
    vol_median = vol_sub["daily_realized_vol"].median()
    for regime_name, regime_df in [
        ("HIGH-vol", vol_sub[vol_sub["daily_realized_vol"] > vol_median]),
        ("LOW-vol", vol_sub[vol_sub["daily_realized_vol"] <= vol_median]),
    ]:
        xs_r = regime_df["first_half_hour_ret"].to_numpy()
        ys_r = regime_df["last_half_hour_ret"].to_numpy()
        res_r = block_bootstrap_correlation(xs_r.tolist(), ys_r.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        interp_r = "MOMENTUM" if res_r.point_estimate > 0 else "REVERSAL"
        sig_r = "SIGNIFICANT" if res_r.p_value < 0.05 else "not significant"
        print(f"  {regime_name}: n={len(regime_df):,}, r={res_r.point_estimate:+.4f} [{interp_r}], "
              f"p={res_r.p_value:.4f} [{sig_r}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    daily = build_daily(rth)
    print(f"Total RTH trading days with both windows present: {len(daily):,}")

    dev = daily[(daily.index.date >= pd.Timestamp(DEV_START).date()) & (daily.index.date <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index.date >= pd.Timestamp(VAL_START).date()) & (daily.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Literature-grounded candidate (Gao, Han, Li & Zhou 2018, JFE). Split-sample discipline")
    print("(Part I Sec 10): a result is only described as encouraging if BOTH development and")
    print("validation show the same sign and clear significance -- and, per this session's own")
    print("relearned lesson, checked year-by-year before being trusted.")


if __name__ == "__main__":
    main()
