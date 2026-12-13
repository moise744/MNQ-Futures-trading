"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.409+)
-- Phase 3/4 of the owner-directed research-strategy revision (v22.408):
the first genuine "does market state make pattern X informative" test
under the new framework. Reframes the guiding question away from
"another candle pattern" and toward a multi-day TREND-VS-RANGE regime
classifier (a genuine state variable, not a discrete trigger event)
applied to the program's own best current lead -- the LOW-CLV/REVERSAL
directional-probability finding (v22.407, PROMISING/EXPLORATORY,
reinforced by full parameter-robustness and a cost-surviving pooled
point estimate, v22.409).

Genuinely distinct from every prior gap-fill/CLV conditioning attempt
this program has run (overnight efficiency v22.187/200, gap magnitude
v22.123, prior-day range v22.367, Roll-spread v22.335/336, overnight
illiquidity v22.296 -- all single-day or overnight-specific measures,
none a genuine multi-day trend/range regime classifier). Distinct from
the now-deprioritized "reference-level activity-regime" recipe (which
conditioned already-registered DIRECTIONAL candidates specifically,
e.g. MNQ_CAA1/XAUUSD_ARLB1) -- this conditions a fresh, not-yet-
registered Discovery-phase lead, and the regime variable itself
(multi-day trend/range state) is a genuinely new dimension for this
candidate.

Mechanism, both tested with equal seriousness: the classical account
predicts mean-reversion patterns like LOW-CLV/REVERSAL should
concentrate their own edge in a RANGING regime (price oscillating
without persistent directional momentum, where a weak close is more
likely a temporary imbalance that corrects) and weaken or reverse in a
TRENDING regime (where a weak close may instead reflect genuine,
still-unfolding directional pressure that continues, not reverts).

Construction: TREND regime classifier = Kaufman's Efficiency Ratio (ER)
over a trailing 10-trading-day window: ER = |sum of daily returns| /
(sum of |daily returns|), a value in [0,1] where ER near 1 means price
moved efficiently in one direction (trending) and ER near 0 means price
oscillated without net progress (ranging/choppy). Computed causally
(the 10-day window ending at day t is fully known at day t's own
close, before day t+1 begins) using ONLY days up to and including day
t -- day t's own CLV is not included in its own ER window's target
(the ER window and the CLV trigger day are the same day t, both fully
known before t+1). Reuses build_daily() from
mnq_daily_clv_persistence_evidence_gathering.py verbatim for the
LOW-CLV/REVERSAL event population; median-split ER within each block
into TRENDING (top half) and RANGING (bottom half) regimes.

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
from mnq_daily_clv_persistence_evidence_gathering import build_daily

ER_WINDOW_DAYS = 10
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_trend_regime(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.copy()
    ret = daily["day_ret"]
    net = ret.rolling(ER_WINDOW_DAYS, min_periods=ER_WINDOW_DAYS).sum().abs()
    path = ret.abs().rolling(ER_WINDOW_DAYS, min_periods=ER_WINDOW_DAYS).sum()
    daily["efficiency_ratio"] = net / path
    return daily.dropna(subset=["efficiency_ratio"])


def run_group(sub: pd.DataFrame, label: str):
    n = len(sub)
    if n < 20:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    cont_match = (np.sign(sub["next_day_ret"]) == -1).astype(float)  # LOW-CLV implied direction = DOWN; continuation = down
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (sub["next_day_ret"] * -1 * 10000).tolist()  # REVERSAL direction = betting UP after LOW-CLV
    ret_res = block_bootstrap_mean(signed_ret, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig_p = "SIG" if prob_res.p_value < 0.05 else "ns"
    sig_r = "SIG" if ret_res.p_value < 0.05 else "ns"
    print(f"    {label}: n={n}, P(continuation=down)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig_p}] "
          f"| mean REVERSAL return={ret_res.point_estimate:+.2f}bp p={ret_res.p_value:.4f} [{sig_r}]")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": ret_res.point_estimate, "ret_p": ret_res.p_value}


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    lo = block["clv"].quantile(1 / 3)
    low_clv = block[block["clv"] <= lo]
    print(f"  n total LOW-CLV events: {len(low_clv)}")

    med = block["efficiency_ratio"].median()
    trending = low_clv[low_clv["efficiency_ratio"] > med]
    ranging = low_clv[low_clv["efficiency_ratio"] <= med]
    print(f"  RANGING regime (ER below block median, {med:.3f}) -- classical prediction: STRONGER reversal:")
    run_group(ranging, "ranging")
    print(f"  TRENDING regime (ER above block median) -- classical prediction: WEAKER/reversed reversal:")
    run_group(trending, "trending")


def run_year(daily: pd.DataFrame, year: int):
    yr = daily[daily.index.year == year]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    lo = yr["clv"].quantile(1 / 3)
    low_clv = yr[yr["clv"] <= lo]
    med = yr["efficiency_ratio"].median()
    ranging = low_clv[low_clv["efficiency_ratio"] <= med]
    if len(ranging) < 8:
        print(f"  {year}: too few obs in RANGING group ({len(ranging)}), skipping")
        return
    cont_match = (np.sign(ranging["next_day_ret"]) == -1).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=2, n_bootstrap=2000, seed=0, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: RANGING n={len(ranging)} P(continuation=down)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Rebuilding the frozen daily CLV panel and adding the trend/range regime classifier...")
    daily = build_daily(rth)
    daily = add_trend_regime(daily)
    print(f"Total usable trading days: {len(daily)}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication, RANGING regime\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Phase 3/4 of the v22.408 research-strategy revision)")
    print("=" * 90)
    print("Trend-vs-range regime conditioning of the LOW-CLV/REVERSAL lead: does market state make it informative?")


if __name__ == "__main__":
    main()
