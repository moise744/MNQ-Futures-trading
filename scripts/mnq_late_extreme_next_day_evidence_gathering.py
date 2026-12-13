"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.50+) --
a carefully-considered, genuinely fresh candidate: for each RTH day,
which extreme (the session's own high or its own low) was set LATER --
closer to the close? A day whose own high occurs late suggests unresolved
bullish momentum still building into the close; a day whose own low
occurs late suggests unresolved weakness. Does this discrete
classification predict the FOLLOWING trading day's own direction?

This is genuinely distinct from the already-tested closing-window screen
(v19.13, NULL): that screen tested a SAME-DAY correlation between an
early-session return and the final-15-minute return (a continuous
measure, one trading day). This screen tests a CROSS-DAY relationship: a
discrete classification of TODAY's own session structure (which extreme
came later) predicting TOMORROW's own return -- a different question
(does unresolved momentum at today's own close carry over the overnight
gap into tomorrow) from same-day closing-window continuation/reversal.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: a CONTINUATION account -- a late high (or low) reflects
genuine, still-building directional pressure that had not yet fully
played out by the time the session ended; participants who could not
react to the late-session extreme before the close (order flow
naturally concentrates near the close, but not everyone can act on new
information immediately) are forced to react at the NEXT session's own
open, extending the move. A REVERSAL account -- a late-session extreme
often reflects an exhausted, overextended push (a "blow-off" into the
close) that squeezed the last late-momentum participants in before
promptly reversing once fresh liquidity arrives at the next open.

Construction: for each RTH day, find the minute-of-session (minutes
since 09:30 ET) at which that day's own high and low each occurred
(first occurrence if tied). If the high occurred later than the low,
direction = +1 (late-high day); if the low occurred later, direction =
-1 (late-low day). Forward return measured from TODAY's own RTH close to
TOMORROW's own RTH close (a full overnight+next-day return), signed onto
direction -- this deliberately spans the overnight gap, since the
mechanism itself is specifically about carrying unresolved momentum
across the session boundary, not a same-day scalp signal (any
scalp-conversion work, if a real effect is found, would come later,
per Part I Sec 7's own "discover the natural horizon" discipline).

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

from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from engine.corpus import load_continuous_front_month

BLOCK_SIZE = 5  # daily-level series
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_late_extreme(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["minutes_since_open"] = rth.groupby("trade_date").cumcount()

    def per_day(g: pd.DataFrame) -> pd.Series:
        high_minute = g.loc[g["high"].idxmax(), "minutes_since_open"]
        low_minute = g.loc[g["low"].idxmin(), "minutes_since_open"]
        direction = 1 if high_minute > low_minute else (-1 if low_minute > high_minute else 0)
        return pd.Series({"direction": direction, "close": g["close"].iloc[-1], "high_minute": high_minute, "low_minute": low_minute})

    daily = rth.groupby("trade_date").apply(per_day)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())].copy()
    log_close = np.log(block["close"])
    block["fwd_ret_1d"] = log_close.shift(-1) - log_close
    events = block[(block["direction"] != 0)].dropna(subset=["fwd_ret_1d"])
    print(f"  n days: {len(events):,} ({(events['direction']==1).sum():,} late-high, {(events['direction']==-1).sum():,} late-low)")

    signed = (events["fwd_ret_1d"] * events["direction"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"    next-day close-to-close: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Classifying each day by which extreme (high/low) occurred later in the session...")
    daily = build_daily_late_extreme(rth)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether a late-session high/low (unresolved momentum into the close) predicts the")
    print("NEXT trading day's own close-to-close return. Continuation and reversal pre-registered as")
    print("equally plausible, informative outcomes.")


if __name__ == "__main__":
    main()
