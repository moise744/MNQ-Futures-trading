"""OHLC-Based Technical Edge Discovery Program -- literature-grounded
screen: overnight return predicts first/last half-hour RTH returns,
following Liu & Tse, "Overnight returns of stock indexes: Evidence from
ETFs and futures," International Review of Economics & Finance 48
(2017): 440-451.

Per the owner's own explicit direction this session ("read academic
papers... deep research"), grounded in a specific, peer-reviewed,
published finding (Part II Sec II.11's own source hierarchy).

Published finding (US ETFs and international index futures, 1999-2014):
the overnight return (prior RTH close to today's RTH open) forecasts
BOTH the first-half-hour RTH return, with a NEGATIVE relation (reversal
at the open), AND the last-half-hour RTH return, with a POSITIVE
relation (continuation into the close) -- both in-sample and
out-of-sample. This is a genuinely distinct prediction from this
session's own earlier GHLZ screen (which tested first-half-hour
predicting last-half-hour, not overnight predicting either).

Compliance note (Part I Sec 2, Sec 19): using the OVERNIGHT return as an
input/conditioning variable for a signal executed entirely within RTH is
fully compliant with this program's own hard no-overnight-EXPOSURE rule
-- the position itself, if this were ever converted to a strategy, would
open and close entirely within the RTH session; only the SIGNAL
references pre-session information, exactly as Sec 19 anticipates
("overnight information may serve as context for a signal").

Mechanism, named loser (Part II Sec II.6): the overnight session (thin
liquidity, futures-only trading, driven by after-hours news/global
markets) plausibly produces a price level that over- or under-reacts
relative to where the broader RTH-session participant base will
ultimately value the instrument. REVERSAL AT THE OPEN: participants who
chased or were forced into the overnight move are the losing
counterparty as RTH's own deeper liquidity corrects it. CONTINUATION INTO
THE CLOSE: if the overnight move instead reflects genuine new
information, slower/late-informed participants trading near the close
(the same mechanism as the GHLZ screen) extend it. Both tested, neither
assumed, exactly as the literature itself documents both directions
holding simultaneously at different points in the same session.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start; a year-by-year
replication check will be run before any promising dev/validation-
passing result is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only. RTH bars for the first/last
half-hour returns; the overnight return itself is computed from RTH
close-to-close-and-open bars only (prior RTH close to today's RTH open),
not from actual overnight 1-minute bars -- consistent with Part I Sec 3's
own OHLC-only, no-MBO restriction and this program's own established
RTH-only primary convention.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

RTH_START, RTH_END = "09:30", "16:00"
FIRST_WINDOW_END = "09:59"
LAST_WINDOW_START = "15:30"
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

    first_mask = df["time_of_day"] <= pd.Timestamp(FIRST_WINDOW_END).time()
    last_mask = df["time_of_day"] >= pd.Timestamp(LAST_WINDOW_START).time()

    rth_open = df.groupby("trade_date")["open"].first()
    rth_close = df.groupby("trade_date")["close"].last()
    first_close = df.loc[first_mask].groupby("trade_date")["close"].last()
    last_open = df.loc[last_mask].groupby("trade_date")["open"].first()

    daily = pd.DataFrame({
        "rth_open": rth_open, "rth_close": rth_close,
        "first_close": first_close, "last_open": last_open,
    }).dropna()
    daily.index = pd.to_datetime(daily.index)

    # Overnight return: PRIOR RTH close to TODAY's RTH open (causal -- fully known before today's
    # own session starts). No lookahead: shift(1) uses only the prior day's own close.
    daily["overnight_ret"] = np.log(daily["rth_open"]) - np.log(daily["rth_close"].shift(1))
    daily["first_half_hour_ret"] = np.log(daily["first_close"]) - np.log(daily["rth_open"])
    daily["last_half_hour_ret"] = np.log(daily["rth_close"]) - np.log(daily["last_open"])
    return daily


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = daily.dropna(subset=["overnight_ret", "first_half_hour_ret", "last_half_hour_ret"])

    for target_col, target_name, predicted_sign in [
        ("first_half_hour_ret", "overnight -> FIRST half-hour", "NEGATIVE (reversal, matches Liu&Tse)"),
        ("last_half_hour_ret", "overnight -> LAST half-hour", "POSITIVE (continuation, matches Liu&Tse)"),
    ]:
        xs = sub["overnight_ret"].to_numpy()
        ys = sub[target_col].to_numpy()
        res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        matches = (res.point_estimate < 0) if "NEGATIVE" in predicted_sign else (res.point_estimate > 0)
        match_str = "MATCHES Liu&Tse direction" if matches else "CONTRADICTS Liu&Tse direction"
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  {target_name} (predicted {predicted_sign}): n={len(sub):,}, r={res.point_estimate:+.4f} "
              f"[{match_str}], p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print(f"RTH bars loaded: {len(rth):,}, {rth.index.min()} .. {rth.index.max()}")

    daily = build_daily(rth)
    print(f"Total RTH trading days: {len(daily):,}")

    dev = daily[(daily.index.date >= pd.Timestamp(DEV_START).date()) & (daily.index.date <= pd.Timestamp(DEV_END).date())]
    val = daily[(daily.index.date >= pd.Timestamp(VAL_START).date()) & (daily.index.date <= pd.Timestamp(VAL_END).date())]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Literature-grounded candidate (Liu & Tse 2017, Int'l Review of Econ & Finance). Split-sample")
    print("discipline (Part I Sec 10): only encouraging if BOTH blocks agree in sign and significance --")
    print("checked year-by-year before being trusted, per this session's own relearned lesson.")


if __name__ == "__main__":
    main()
