"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.255+)

Track B (owner-directed, standing fully autonomous "continue and never
stop until you find something" instruction, 2026-09-09): a minimal,
genuinely distinct time-of-day construction never isolated on its own
before -- the direction of the SINGLE FIRST 1-minute RTH bar (09:30-09:31
ET), predicting the remainder of the session. Distinct from the opening
-range breakout (v19.11, 15-minute range, NULL), the Initial Balance bias
(v22.52, 60-minute midpoint, NULL), and the midday-lull breakout (v22.125
-126, MARGINAL then cost-rejected) -- none of these isolate the market's
own very first, most immediate directional print in isolation.

Mechanism, named loser (Part II Sec II.6): the first RTH minute reflects
the immediate resolution of overnight order imbalance meeting the
session's own deepest liquidity for the first time -- plausibly the
single most information-dense minute of the day (CONTINUATION account:
this initial resolution persists) vs. a REVERSAL account (the very first
print is disproportionately driven by stop-running/order-imbalance
noise specific to the open, corrected once genuine two-sided RTH
liquidity establishes over the following minutes).

Construction: RTH-only, pure OHLC. Direction = sign(close-open) of the
first RTH bar (09:30-09:31 ET) each day; target = the remainder-of
-session return (09:31 close through 16:00 close), signed onto that
direction.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- not
a pre-registered hypothesis, no variant budget consumed. Split-sample
discipline applied from the first run: dev 2020-2022, validation 2023
-2025.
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

BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    rth["minutes_since_open"] = rth.groupby("trade_date").cumcount()

    first_bar = rth[rth["minutes_since_open"] == 0].set_index("trade_date")
    session_close = rth.groupby("trade_date")["close"].last()

    daily = pd.DataFrame({
        "first_bar_open": first_bar["open"], "first_bar_close": first_bar["close"],
        "session_close": session_close,
    }).dropna()
    daily["direction"] = np.sign(daily["first_bar_close"] - daily["first_bar_open"])
    daily["remainder_ret"] = np.log(daily["session_close"]) - np.log(daily["first_bar_close"])
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start).date()) & (daily.index <= pd.Timestamp(end).date())]
    events = block[block["direction"] != 0]
    print(f"  n days: {len(events):,} ({(events['direction']==1).sum():,} up-open, "
          f"{(events['direction']==-1).sum():,} down-open)")

    signed = (events["remainder_ret"] * events["direction"]).tolist()
    res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSAL"
    print(f"    remainder-of-session return: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, "
          f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    daily = build_daily_panel(rth)
    print(f"Total trading days in panel: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis)")
    print("=" * 90)
    print("Tests whether the direction of the single FIRST RTH minute predicts the remainder of")
    print("the session -- the most minimal possible opening-direction signal, never isolated before.")


if __name__ == "__main__":
    main()
