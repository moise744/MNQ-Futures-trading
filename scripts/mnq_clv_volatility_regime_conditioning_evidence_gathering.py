"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.410+)
-- Phase 3/4 of the owner-directed research-strategy revision (v22.408):
a second regime/conditional-state test on the program's own best current
lead, LOW-CLV/REVERSAL (v22.407/409, PROMISING/EXPLORATORY). Genuinely
distinct from the just-closed trend-vs-range test (v22.410, NULL) --
this asks whether VOLATILITY REGIME (a classic, well-established
conditioning dimension in this program's own Phase D history, e.g.
v19.14/v19.15, but never yet applied to the CLV lead specifically)
makes the reversal effect more or less informative.

Mechanism, both tested with equal seriousness: HIGH-volatility regime
(elevated trailing realized daily-return volatility) -- a weak close
during an already-volatile period may reflect forced, urgent
liquidation more likely to snap back once the immediate pressure
passes (STRONGER reversal); alternatively, a HIGH-volatility regime may
instead reflect a genuine, still-unfolding directional dislocation that
a weak close simply continues (WEAKER/reversed reversal) -- the same
"forced-flow vs. genuine-information" question already explored on
other candidates this program (v19.14/15, v22.19-21), now asked fresh
on this specific lead.

Construction: volatility regime = trailing 20-day realized standard
deviation of daily RTH returns (causal, shifted one day, matching this
program's own established Phase D convention). Reuses build_daily()
from mnq_daily_clv_persistence_evidence_gathering.py verbatim for the
LOW-CLV/REVERSAL event population; median-split volatility within each
block into HIGH and LOW regimes.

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

VOL_WINDOW_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_volatility_regime(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.copy()
    daily["realized_vol"] = daily["day_ret"].rolling(VOL_WINDOW_DAYS, min_periods=VOL_WINDOW_DAYS).std().shift(1)
    return daily.dropna(subset=["realized_vol"])


def run_group(sub: pd.DataFrame, label: str):
    n = len(sub)
    if n < 20:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    cont_match = (np.sign(sub["next_day_ret"]) == -1).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (sub["next_day_ret"] * -1 * 10000).tolist()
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

    med = block["realized_vol"].median()
    high_vol = low_clv[low_clv["realized_vol"] > med]
    low_vol = low_clv[low_clv["realized_vol"] <= med]
    print(f"  HIGH-volatility regime (above block median, {med:.5f}):")
    run_group(high_vol, "high_vol")
    print(f"  LOW-volatility regime (below block median):")
    run_group(low_vol, "low_vol")


def run_year(daily: pd.DataFrame, year: int, regime: str):
    yr = daily[daily.index.year == year]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    lo = yr["clv"].quantile(1 / 3)
    low_clv = yr[yr["clv"] <= lo]
    med = yr["realized_vol"].median()
    sub = low_clv[low_clv["realized_vol"] > med] if regime == "high" else low_clv[low_clv["realized_vol"] <= med]
    if len(sub) < 8:
        print(f"  {year}: too few obs in {regime} group ({len(sub)}), skipping")
        return
    cont_match = (np.sign(sub["next_day_ret"]) == -1).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=2, n_bootstrap=2000, seed=0, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: {regime} n={len(sub)} P(continuation=down)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Rebuilding the frozen daily CLV panel and adding the volatility-regime classifier...")
    daily = build_daily(rth)
    daily = add_volatility_regime(daily)
    print(f"Total usable trading days: {len(daily)}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication, HIGH-volatility regime\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "high")
    print(f"\n{'=' * 90}\nYear-by-year replication, LOW-volatility regime\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "low")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Phase 3/4 of the v22.408 research-strategy revision)")
    print("=" * 90)
    print("Volatility-regime conditioning of the LOW-CLV/REVERSAL lead: does market state make it informative?")


if __name__ == "__main__":
    main()
