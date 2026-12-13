"""OHLC-Based Technical Edge Discovery Program -- literature-grounded
screen: opening-move reversal, following Grant, Wolf & Yu, "Intraday
price reversals in the US stock index futures market: A 15-year study,"
Journal of Banking & Finance 29(5) (2005): 1311-1327.

Per the owner's own explicit direction this session ("read academic
papers... deep research"), grounded in a specific, peer-reviewed,
published finding (Part II Sec II.11's own source hierarchy: academic
literature as a hypothesis generator, tested fresh on this project's own
data).

Original finding (US stock index futures, Nov 1987-Sep 2002, 15 years):
highly significant intraday price reversals following LARGE price
changes at the market open, more pronounced after large positive opens;
significance sharply reduced once adjusted for a bid-ask transaction-
cost proxy. The paper's own full-text methodology (exact "large price
change" threshold and measurement window) was not accessible in this
environment -- this screen uses a disclosed, reasonable adaptation,
consistent with this project's own already-established conventions
(decile-extreme z-scored magnitude, matching Phase A screen 1's own
approach) rather than an unverified guess at the paper's own exact
numbers.

Genuinely distinct from every prior screen: Phase A screen 1 tested
extreme 5-minute moves occurring AT ANY TIME during the session; Phase C
screen 1 tested BREAKOUTS of the opening range (direction of the break,
not the magnitude of the opening move itself); this screen tests whether
the MAGNITUDE of the opening window's own move -- specifically, only at
the session's own start -- predicts a reversal over the REST of the
session.

Mechanism, named loser (Part II Sec II.6): a large opening move plausibly
reflects overreaction to overnight/pre-market information, or order-flow
imbalance concentrated in the auction-like opening minutes; late/slower
participants entering in the opening move's own direction, after the
initial overreaction, are the structurally slow counterparty once the
session reverts toward a more balanced price. Tested without assuming
reversal in advance (Part I Sec 11) -- continuation is an equally valid
outcome if genuinely new information is being incorporated.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed. Split-sample
discipline (Part I Sec 10) applied from the start; a year-by-year
replication check will be run before any promising dev/validation-
passing result is reported as encouraging.

Data scope (Part I Sec 3): pure OHLC only, RTH session only. No volume.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

RTH_START, RTH_END = "09:30", "16:00"
OPENING_WINDOW_END = "09:44"  # first 15 one-minute bars, matching Phase C screen 1's own definition
EXTREME_PERCENTILE = 0.90     # top/bottom decile, matching Phase A screen 1's own convention
ZSCORE_LOOKBACK_DAYS = 60     # trailing days of opening-move history for the z-score baseline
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

    opening_mask = df["time_of_day"] <= pd.Timestamp(OPENING_WINDOW_END).time()

    rth_open = df.groupby("trade_date")["open"].first()
    rth_close = df.groupby("trade_date")["close"].last()
    opening_close = df.loc[opening_mask].groupby("trade_date")["close"].last()

    daily = pd.DataFrame({"rth_open": rth_open, "rth_close": rth_close, "opening_close": opening_close}).dropna()
    daily["opening_move_ret"] = np.log(daily["opening_close"]) - np.log(daily["rth_open"])
    daily["rest_of_session_ret"] = np.log(daily["rth_close"]) - np.log(daily["opening_close"])
    daily.index = pd.to_datetime(daily.index)

    # Causal z-score of the opening move's own magnitude, using only PRIOR days' opening moves
    # (shifted so today's own opening move never contributes to its own baseline -- no lookahead).
    daily["opening_move_vol"] = daily["opening_move_ret"].rolling(ZSCORE_LOOKBACK_DAYS).std().shift(1)
    daily["opening_move_z"] = daily["opening_move_ret"] / daily["opening_move_vol"]
    return daily


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    sub = daily.dropna(subset=["opening_move_ret", "rest_of_session_ret"])
    xs = sub["opening_move_ret"].to_numpy()
    ys = sub["rest_of_session_ret"].to_numpy()
    res = block_bootstrap_correlation(xs.tolist(), ys.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    interp = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL (matches GWY)"
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  FULL-SAMPLE correlation: n={len(sub):,}, r={res.point_estimate:+.4f} [{interp}], "
          f"p={res.p_value:.4f} [{sig}], CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    extreme_sub = sub.dropna(subset=["opening_move_z"])
    thresh_hi = extreme_sub["opening_move_z"].quantile(EXTREME_PERCENTILE)
    thresh_lo = extreme_sub["opening_move_z"].quantile(1 - EXTREME_PERCENTILE)
    extreme = extreme_sub[(extreme_sub["opening_move_z"] >= thresh_hi) | (extreme_sub["opening_move_z"] <= thresh_lo)]
    signed_rest_ret = extreme["rest_of_session_ret"] * np.sign(extreme["opening_move_ret"])
    res2 = block_bootstrap_mean(signed_rest_ret.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    interp2 = "CONTINUATION" if res2.point_estimate > 0 else "REVERSAL (matches GWY)"
    sig2 = "SIGNIFICANT" if res2.p_value < 0.05 else "not significant"
    print(f"  EXTREME-DECILE opens only: n={len(extreme):,}, mean_signed_rest_ret={res2.point_estimate:+.6f} "
          f"[{interp2}], p={res2.p_value:.4f} [{sig2}]")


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
    print("Literature-grounded candidate (Grant, Wolf & Yu 2005, J. Banking & Finance). Split-sample")
    print("discipline (Part I Sec 10): only encouraging if BOTH blocks agree in sign and significance --")
    print("checked year-by-year before being trusted, per this session's own relearned lesson.")


if __name__ == "__main__":
    main()
