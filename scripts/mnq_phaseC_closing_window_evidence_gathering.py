"""OHLC-Based Technical Edge Discovery Program -- MNQ Phase C, third
screen: closing-window behavior. Genuinely distinct from both prior
Phase C screens (opening-range breakout, an intraday breakout event;
day-of-week, a full-session single daily observation) -- this tests
whether the LAST 15 minutes of the RTH session shows a systematic
directional relationship with the immediately preceding intraday trend,
i.e. whether the session's own closing behavior tends to continue or
reverse the day's own move into the close.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start. Per this session's own
relearned lesson, a year-by-year replication check will be run before any
promising dev/validation-passing result here is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.

Construction: for each RTH day, compute the "pre-close" return (RTH open
to 15:45 ET, i.e. the return accumulated before the final 15-minute
window begins) and the "closing" return (15:45 to RTH close, 16:00 ET,
the final 15-minute window itself). Both are fully known only at their
own respective endpoints -- no lookahead, since the closing return is
computed and reported only as a same-day daily-level observation, not
used to predict anything beyond the session's own close. Test whether
the closing-window return correlates with the sign/magnitude of the
pre-close return (continuation of the day's own move into the close, vs.
reversal/profit-taking into the close).

Mechanism, named loser (Part II Sec II.6): the final 15 minutes of RTH is
a well-documented period of concentrated activity (imminent overnight-
session handoff, index-fund/ETF closing-auction-related flow, day-trader
position flattening ahead of session end). MOMENTUM-INTO-CLOSE (the
day's own prevailing move continues as late participants chase it, or as
directional flow mechanically concentrates near the close) vs.
PROFIT-TAKING-REVERSAL (day-session participants unwind winning
positions before the close, causing a reversal of the day's own move).
Both tested, neither assumed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

RTH_START, RTH_END = "09:30", "16:00"
CLOSING_WINDOW_START = "15:45"  # final 15 one-minute bars, 15:45 through 15:59 inclusive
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
    df["time_of_day"] = df.index.time

    closing_mask = df["time_of_day"] >= pd.Timestamp(CLOSING_WINDOW_START).time()

    daily_open = df.groupby("trade_date")["open"].first()
    daily_close = df.groupby("trade_date")["close"].last()
    pre_close_price = df.loc[~closing_mask].groupby("trade_date")["close"].last()
    closing_open_price = df.loc[closing_mask].groupby("trade_date")["open"].first()

    daily = pd.DataFrame({
        "rth_open": daily_open,
        "rth_close": daily_close,
        "pre_close_price": pre_close_price,
        "closing_open_price": closing_open_price,
    }).dropna()

    daily["pre_close_ret"] = np.log(daily["pre_close_price"]) - np.log(daily["rth_open"])
    daily["closing_ret"] = np.log(daily["rth_close"]) - np.log(daily["closing_open_price"])
    daily.index = pd.to_datetime(daily.index)
    return daily


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = daily.dropna(subset=["pre_close_ret", "closing_ret"])
    xs = sub["pre_close_ret"].to_numpy()
    ys = sub["closing_ret"].to_numpy()
    res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    interp = "MOMENTUM-into-close" if res.point_estimate > 0 else "REVERSAL-into-close"
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  pre-close return vs. closing-window return: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], "
          f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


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
    print("Split-sample discipline (Part I Sec 10): a result is only described as encouraging if BOTH")
    print("development and validation show the same sign and clear significance -- and, per this")
    print("session's own relearned lesson, checked year-by-year before being trusted.")


if __name__ == "__main__":
    main()
