"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.406+)
-- Track B, under the v22.385 conditional-directional-probability
objective: a genuinely fresh BASE mechanism -- the daily RTH bar's own
close-location-value (CLV, where the day's own close sits within its
own high-low range) predicting the FOLLOWING trading day's own
direction. Pure OHLC, no volume needed. Genuinely distinct from every
prior CLV-style construction: the already-tested WEEKLY CLV persistence
screen (v22.255, NULL) uses a full ISO week's own high-low-close, not a
single trading day; the prior-close-vs-VWAP next-day screen (v22.358,
MARGINAL) anchors against the session's own VOLUME-WEIGHTED average,
not the day's own simple high-low range; every intraday CLV/rejection-
candle construction (v19.3, v22.4, v22.113 -- all NULL) operates at
1-minute bar resolution within a session, never as a full-day summary
statistic.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: a day closing near its own HIGH (CLV near +0.5) reflects
genuine, still-unfolding buying pressure that carries into the next
session (CONTINUATION) vs. a day closing near its own high reflecting
an overextended, unsustainable push that reverses once the position is
re-evaluated overnight (REVERSAL/mean-reversion) -- the same "does a
strong close carry forward or snap back" question already explored at
weekly resolution (NULL) and via a VWAP anchor (MARGINAL), now asked via
the simplest possible pure-OHLC daily measure.

Construction: RTH-only; CLV = (close - low) / (high - low) - 0.5,
centered on zero (positive = closed in the upper half of the day's own
range); top/bottom tercile defines the event; forward target = the
FOLLOWING trading day's own full RTH-session return, signed onto
direction (CONTINUATION = matches CLV's own implied direction).
Reports both the hit-rate/probability metric and the mean-return metric
per the v22.385 framing.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Standard dev 2020-2022/validation 2023-2025 split.
MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1 entirely untouched.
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
    grp = rth.groupby("trade_date")
    daily = grp.agg(day_open=("open", "first"), day_close=("close", "last"),
                     day_high=("high", "max"), day_low=("low", "min"))
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    rng = daily["day_high"] - daily["day_low"]
    daily = daily[rng > 0]
    daily["clv"] = (daily["day_close"] - daily["day_low"]) / (daily["day_high"] - daily["day_low"]) - 0.5
    daily["day_ret"] = np.log(daily["day_close"]) - np.log(daily["day_open"])
    daily["next_day_ret"] = daily["day_ret"].shift(-1)
    return daily.dropna(subset=["clv", "next_day_ret"])


def run_group(sub: pd.DataFrame, label: str, implied_sign: int):
    n = len(sub)
    if n < 20:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    cont_match = (np.sign(sub["next_day_ret"]) == implied_sign).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (sub["next_day_ret"] * implied_sign * 10000).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig_p = "SIG" if prob_res.p_value < 0.05 else "ns"
    sig_r = "SIG" if ret_res.p_value < 0.05 else "ns"
    print(f"    {label}: n={n}, P(continuation)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig_p}] "
          f"| mean={ret_res.point_estimate:+.2f}bp p={ret_res.p_value:.4f} [{sig_r}]")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": ret_res.point_estimate, "ret_p": ret_res.p_value}


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    lo = block["clv"].quantile(1 / 3)
    hi = block["clv"].quantile(2 / 3)
    low_g = block[block["clv"] <= lo]
    high_g = block[block["clv"] >= hi]
    print(f"  n total: {len(block)} (low n={len(low_g)}, high n={len(high_g)})")
    print("  LOW-CLV (closed near session low, implied direction DOWN):")
    run_group(low_g, "low", -1)
    print("  HIGH-CLV (closed near session high, implied direction UP):")
    run_group(high_g, "high", 1)


def run_year(daily: pd.DataFrame, year: int, group: str):
    yr = daily[daily.index.year == year]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    lo = yr["clv"].quantile(1 / 3)
    hi = yr["clv"].quantile(2 / 3)
    sub = yr[yr["clv"] >= hi] if group == "high" else yr[yr["clv"] <= lo]
    sign = 1 if group == "high" else -1
    if len(sub) < 8:
        print(f"  {year}: too few obs in group ({len(sub)}), skipping")
        return
    cont_match = (np.sign(sub["next_day_ret"]) == sign).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=2, n_bootstrap=2000, seed=0, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: n={len(sub)} P(continuation)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily CLV x next-day direction panel...")
    daily = build_daily(rth)
    print(f"Total usable trading days: {len(daily)}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication, HIGH-CLV group\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "high")
    print(f"\n{'=' * 90}\nYear-by-year replication, LOW-CLV group\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "low")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Daily close-location-value (pure OHLC) -> next-day direction, both accounts tested.")


if __name__ == "__main__":
    main()
