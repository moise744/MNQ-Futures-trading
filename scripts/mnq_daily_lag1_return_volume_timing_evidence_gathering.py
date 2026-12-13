"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.363+)
-- Track B, a twenty-first fresh BASE mechanism this segment: the
simplest possible daily-resolution construction never yet tested on its
own in this program -- yesterday's own full-session (open-to-close)
return predicting today's own full-session return (a plain lag-1 daily
autocorrelation) -- genuinely distinct from the already-tested 3-day
streak-continuation screen (v22.137, NULL, requires a streak reaching
length 3, not a single prior day) and week-over-week return persistence
(v22.242, NULL, weekly not daily resolution). Paired with a genuinely
fresh conditioning variable: whether yesterday's own volume was
concentrated in the AFTERNOON or the MORNING (a volume-TIMING measure,
distinct from every volume-LEVEL classifier already tested).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: CONTINUATION account (a genuine directional day reflects
real information continuing to be priced in) vs. REVERSAL account
(a full session's own move is often overextended by the close, correcting
the next day). For the volume-timing regimes specifically: AFTERNOON-
heavy volume account -- late-session institutional positioning is more
likely to reflect genuine, still-unfolding conviction that carries
overnight, favoring CONTINUATION; MORNING-heavy volume account -- early
interest that fades by the afternoon suggests the day's own move lacked
staying power, favoring REVERSAL.

Construction: daily resolution (RTH full-session bars). prior_day_dir =
sign(yesterday's own full-session return). volume_skew = (afternoon
volume - morning volume) / total volume, using the same RTH-open/10:30
ET morning-afternoon split already used for the Effort-vs-Result screen
(v22.360), terciled within each block. Forward return = today's own
full RTH-session return, signed onto prior_day_dir. Both the
unconditioned test and the volume-skew-terciled discrimination test
reported.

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

MORNING_END_HHMM = (10, 30)
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    morning_mask = (rth.index.hour < MORNING_END_HHMM[0]) | (
        (rth.index.hour == MORNING_END_HHMM[0]) & (rth.index.minute < MORNING_END_HHMM[1])
    )
    morning_vol = rth[morning_mask].groupby("trade_date")["volume"].sum()
    afternoon_vol = rth[~morning_mask].groupby("trade_date")["volume"].sum()

    daily = rth.groupby("trade_date").agg(open=("open", "first"), close=("close", "last"))
    daily["morning_vol"] = morning_vol
    daily["afternoon_vol"] = afternoon_vol
    daily.index = pd.to_datetime(daily.index)
    daily = daily.sort_index()
    daily["total_vol"] = daily["morning_vol"] + daily["afternoon_vol"]
    daily["volume_skew"] = (daily["afternoon_vol"] - daily["morning_vol"]) / daily["total_vol"].replace(0, np.nan)

    daily["session_ret"] = np.log(daily["close"]) - np.log(daily["open"])
    daily["prior_dir"] = np.sign(daily["session_ret"].shift(1))
    daily["prior_volume_skew"] = daily["volume_skew"].shift(1)
    return daily


def run_unconditioned(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label} -- UNCONDITIONED\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block.dropna(subset=["prior_dir", "session_ret"])
    block = block[block["prior_dir"] != 0]
    print(f"  n days: {len(block):,}")
    for name, sign in [("CONTINUATION", 1), ("REVERSAL", -1)]:
        signed = (block["session_ret"] * block["prior_dir"] * sign).to_numpy()
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"  -- {name} --  mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sigflag}]")


def run_conditioned(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{label} -- VOLUME-TIMING CONDITIONED")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    block = block.dropna(subset=["prior_dir", "session_ret", "prior_volume_skew"])
    block = block[block["prior_dir"] != 0]
    if len(block) < 30:
        print("  too few obs, skipping")
        return
    terciles = pd.qcut(block["prior_volume_skew"], 3, labels=["MORNING_heavy", "MID", "AFTERNOON_heavy"])
    block = block.assign(tercile=terciles)
    for tname in ["MORNING_heavy", "MID", "AFTERNOON_heavy"]:
        sub = block[block["tercile"] == tname]
        print(f"  -- {tname} (n={len(sub):,}) --")
        for name, sign in [("CONTINUATION", 1), ("REVERSAL", -1)]:
            signed = (sub["session_ret"] * sub["prior_dir"] * sign).to_numpy()
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sigflag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    {name}: mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sigflag}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily lag-1 return + volume-timing signal...")
    daily = build_daily(rth)

    run_unconditioned(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_unconditioned(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")
    run_conditioned(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_conditioned(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Plain lag-1 daily return autocorrelation, conditioned on yesterday's own volume-timing")
    print("skew (morning- vs afternoon-heavy) -- never before tested in this program.")


if __name__ == "__main__":
    main()
