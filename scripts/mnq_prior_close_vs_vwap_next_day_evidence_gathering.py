"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.357+)
-- Track B, a seventeenth fresh BASE mechanism this segment: whether
YESTERDAY's own RTH session closed ABOVE or BELOW its own session VWAP
-- a cross-day application of the close-location-relative-to-VWAP idea,
genuinely distinct from every same-day VWAP screen already tested
(intraday VWAP deviation v22.25/49-50, VWAP rejection wick v22.113,
VWAP band absorption v22.244, VWAP slope v22.338, first VWAP cross
v22.342, VWAP-TWAP spread v22.284 -- all test the SAME-DAY reaction to
VWAP, never whether yesterday's own closing position relative to its
own VWAP predicts TODAY).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account -- closing above (below) the session's
own volume-weighted average reflects genuine, still-unresolved buying
(selling) pressure into the close, likely to carry forward into the
next session. REVERSION account -- closing away from VWAP means late
participants paid a premium (discount) relative to the session's own
consensus price, and that premium mean-reverts once the next session's
own deeper liquidity reasserts fair value.

Construction: RTH-only, OHLC+volume. Causal within-day cumulative VWAP
(typical price x volume, resets daily, reused convention from v22.25);
prior_close_vs_vwap = sign(prior day's own RTH close - prior day's own
final VWAP reading); forward return = today's own full RTH-session
return (open to close), signed onto that sign. One observation per
trading day, block-bootstrap significance with block_size=5 (matching
this program's own established daily-series convention).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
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

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    typical = (rth["high"] + rth["low"] + rth["close"]) / 3.0
    rth["tp_vol"] = typical * rth["volume"]
    grp = rth.groupby("trade_date")
    cum_tp_vol = grp["tp_vol"].transform("sum")
    cum_vol = grp["volume"].transform("sum")
    rth["day_vwap"] = cum_tp_vol / cum_vol

    daily = rth.groupby("trade_date").agg(
        open=("open", "first"), close=("close", "last"), day_vwap=("day_vwap", "last")
    )
    daily.index = pd.to_datetime(daily.index)
    daily["close_vs_vwap"] = np.sign(daily["close"] - daily["day_vwap"])
    daily["session_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    daily["prior_sign"] = daily["close_vs_vwap"].shift(1)
    return daily


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block.dropna(subset=["prior_sign", "session_ret"])
    block = block[block["prior_sign"] != 0]
    print(f"  n days: {len(block):,}")
    if len(block) < 30:
        print("  too few obs, skipping")
        return

    for name, sign in [("CONTINUATION (matches prior day's own close-vs-VWAP sign)", 1), ("REVERSION (against it)", -1)]:
        signed = (block["session_ret"] * block["prior_sign"] * sign).to_numpy()
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  -- {name} --  mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sigflag}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily close-vs-VWAP signal...")
    daily = build_daily(rth)

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Yesterday's own close-vs-VWAP sign predicting today's own full-session return -- a cross-day")
    print("application never before tested; every prior VWAP screen tested the same-day reaction only.")


if __name__ == "__main__":
    main()
