"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.51+) --
a carefully-considered candidate grounded in Auction Market Theory's own
"Initial Balance" (IB) concept, distinct from the already-tested opening-
range breakout screen (v19.11, NULL, which tested a specific 15-minute
BREAKOUT event). This tests a directional-BIAS-persistence framing
instead: after the first 60 minutes establish a range (the IB), which
side of the IB's own MIDPOINT does price sit on at that moment -- and
does that bias predict the REMAINDER of the session's own net direction?

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: a CONTINUATION account -- the IB is the market's own first
"auction" of the day, revealing a genuine early order-flow imbalance; if
price sits above/below the IB's own midpoint by minute 60, that reflects
a real imbalance likely to persist as more participants join the
apparent early trend (this is the classic Market Profile "trend day"
account -- an IB with a clear directional bias is read as an early
signal the rest of the day will extend in that direction). A REVERSAL
account -- the IB itself forms during a comparatively thin, volatile
opening hour, and could represent an overreaction that reverts once the
day's own more considered, higher-volume midday/afternoon flow
reasserts a fairer value.

Construction: IB = high/low of the first 60 RTH minutes (09:30-10:29
ET). At minute 60 (10:30 ET), bias = +1 if the current price is above
the IB's own midpoint, -1 if below (days where price sits exactly at
the midpoint are excluded). Forward return = the REMAINDER of the
session (10:30 ET close to 16:00 ET close), signed onto the bias.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed
(MNQ-OHLC ledger, 1/60 used). Split-sample discipline (Part I Sec 10)
applied from the first run: dev 2020-2022, validation 2023-2025.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

IB_MINUTES = 60  # first 60 minutes of RTH define the Initial Balance
BLOCK_SIZE = 5  # daily-level series
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_ib_bias(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["minutes_since_open"] = rth.groupby("trade_date").cumcount()

    ib_mask = rth["minutes_since_open"] < IB_MINUTES
    ib_high = rth.loc[ib_mask].groupby("trade_date")["high"].max()
    ib_low = rth.loc[ib_mask].groupby("trade_date")["low"].min()
    ib_mid = (ib_high + ib_low) / 2.0

    at_ib_end = rth[rth["minutes_since_open"] == IB_MINUTES].set_index("trade_date")
    session_end = rth.groupby("trade_date")["close"].last()

    daily = pd.DataFrame({"ib_mid": ib_mid, "price_at_ib_end": at_ib_end["close"], "session_close": session_end})
    daily = daily.dropna()
    daily["bias"] = np.sign(daily["price_at_ib_end"] - daily["ib_mid"])
    daily["remainder_ret"] = np.log(daily["session_close"]) - np.log(daily["price_at_ib_end"])
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())]
    events = block[block["bias"] != 0]
    print(f"  n days: {len(events):,} ({(events['bias']==1).sum():,} bullish IB bias, {(events['bias']==-1).sum():,} bearish IB bias)")

    signed = (events["remainder_ret"] * events["bias"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"    remainder-of-session return: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print(f"Computing {IB_MINUTES}-minute Initial Balance and directional bias at IB end...")
    daily = build_daily_ib_bias(rth)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests Auction Market Theory's own Initial Balance bias-persistence account: does which side of")
    print("the first-hour range's own midpoint price sits on predict the REST of the session's own return?")
    print("Continuation and reversal pre-registered as equally plausible, informative outcomes.")


if __name__ == "__main__":
    main()
