"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.412+)
-- Phase 3/4 of the owner-directed research-strategy revision (v22.408):
a genuinely fresh regime/conditional-state test on the program's own
current-best lead, LOW-CLV/REVERSAL (v22.407/409, PROMISING/EXPLORATORY)
-- illiquidity regime, using Roll's (1984) implied bid-ask spread
(already validated as both a forward-volatility magnitude classifier,
v22.290-291, and a day-to-day illiquidity-persistence classifier,
v22.399). Two prior regime-conditioning attempts on this exact
candidate (trend-vs-range, v22.410, NULL; volatility regime, v22.411,
NULL) already closed without a clean discrimination -- this is a third,
genuinely distinct state dimension (liquidity/illiquidity, not
directional trend or realized-volatility level), not a repeat of either.

Mechanism, both tested with equal seriousness: a day closing near its
own low (LOW-CLV) under HIGH illiquidity (an unusually wide Roll-implied
spread that day, relative to its own trailing 20-day average) plausibly
reflects a mechanical, thin-liquidity dislocation -- price pushed to an
extreme by a lack of resting counterparties, not genuine conviction --
favoring a STRONGER reversal once liquidity normalizes. The alternative:
a LOW-CLV close under LOW illiquidity (an orderly, well-supported
session) reflects genuine, broadly-participated selling pressure that
is MORE likely to persist, not reverse.

Construction: reuses build_daily() from
mnq_daily_clv_persistence_evidence_gathering.py verbatim for the CLV/
next-day-return panel, and build_panel() from
mnq_roll_implied_spread_volatility_evidence_gathering.py verbatim for
the per-bar Roll-spread estimator, aggregated to one mean value per RTH
trading day. Illiquidity regime = today's own mean roll_spread relative
to a trailing 20-day rolling average (shifted one day, so the regime
label itself never uses today's own value in its own denominator) --
known at the same causal timing as CLV itself (both are only knowable
at today's own close). Terciled within each block. Applied to the
LOW-CLV event population (the established lead); the HIGH-CLV group
(already NULL unconditioned, v22.407) is checked too for completeness
but not escalated regardless of outcome.

Budget-free Discovery-phase screen (RULES Part II Sec II.12) -- NOT a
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
from mnq_daily_clv_persistence_evidence_gathering import build_daily as build_clv_daily
from mnq_roll_implied_spread_volatility_evidence_gathering import build_panel

TRAILING_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_illiquidity_daily(panel: pd.DataFrame) -> pd.DataFrame:
    daily = panel.groupby("trade_date")["roll_spread"].mean().to_frame("day_roll_spread")
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["trailing_avg"] = daily["day_roll_spread"].rolling(TRAILING_DAYS, min_periods=TRAILING_DAYS).mean().shift(1)
    daily["illiq_ratio"] = daily["day_roll_spread"] / daily["trailing_avg"]
    return daily.dropna(subset=["illiq_ratio"])


def build_merged(rth: pd.DataFrame) -> pd.DataFrame:
    clv_daily = build_clv_daily(rth)
    panel = build_panel(rth)
    illiq_daily = build_illiquidity_daily(panel)
    merged = clv_daily.join(illiq_daily[["illiq_ratio"]], how="inner")
    return merged.dropna(subset=["illiq_ratio", "clv", "next_day_ret"])


def run_group(sub: pd.DataFrame, label: str, implied_sign: int):
    n = len(sub)
    if n < 15:
        print(f"      {label}: too few observations ({n}), skipping")
        return None
    cont_match = (np.sign(sub["next_day_ret"]) == implied_sign).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (sub["next_day_ret"] * implied_sign * 10000).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig_p = "SIG" if prob_res.p_value < 0.05 else "ns"
    sig_r = "SIG" if ret_res.p_value < 0.05 else "ns"
    print(f"      {label}: n={n}, P(continuation)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig_p}] "
          f"| mean={ret_res.point_estimate:+.2f}bp p={ret_res.p_value:.4f} [{sig_r}]")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": ret_res.point_estimate, "ret_p": ret_res.p_value}


def run_block(merged: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = merged[(merged.index >= pd.Timestamp(start)) & (merged.index <= pd.Timestamp(end))]
    lo_clv = block["clv"].quantile(1 / 3)
    hi_clv = block["clv"].quantile(2 / 3)
    low_g = block[block["clv"] <= lo_clv]
    high_g = block[block["clv"] >= hi_clv]

    illiq_lo = block["illiq_ratio"].quantile(1 / 3)
    illiq_hi = block["illiq_ratio"].quantile(2 / 3)

    print(f"  n total: {len(block)} (LOW-CLV n={len(low_g)}, HIGH-CLV n={len(high_g)})")
    print("  LOW-CLV (implied direction DOWN), split by illiquidity regime:")
    low_high_illiq = low_g[low_g["illiq_ratio"] >= illiq_hi]
    low_low_illiq = low_g[low_g["illiq_ratio"] <= illiq_lo]
    print("    HIGH-illiquidity (mechanical dislocation, predicted STRONGER reversal):")
    run_group(low_high_illiq, "high-illiq", -1)
    print("    LOW-illiquidity (orderly session, predicted WEAKER reversal / more continuation):")
    run_group(low_low_illiq, "low-illiq", -1)

    print("  HIGH-CLV (implied direction UP), split by illiquidity regime (already NULL unconditioned):")
    high_high_illiq = high_g[high_g["illiq_ratio"] >= illiq_hi]
    high_low_illiq = high_g[high_g["illiq_ratio"] <= illiq_lo]
    print("    HIGH-illiquidity:")
    run_group(high_high_illiq, "high-illiq", 1)
    print("    LOW-illiquidity:")
    run_group(high_low_illiq, "low-illiq", 1)


def run_year(merged: pd.DataFrame, year: int, illiq_group: str):
    yr = merged[merged.index.year == year]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    lo_clv = yr["clv"].quantile(1 / 3)
    low_g = yr[yr["clv"] <= lo_clv]
    illiq_hi = yr["illiq_ratio"].quantile(2 / 3)
    illiq_lo = yr["illiq_ratio"].quantile(1 / 3)
    sub = low_g[low_g["illiq_ratio"] >= illiq_hi] if illiq_group == "high" else low_g[low_g["illiq_ratio"] <= illiq_lo]
    if len(sub) < 8:
        print(f"  {year}: too few obs in {illiq_group}-illiq group ({len(sub)}), skipping")
        return
    cont_match = (np.sign(sub["next_day_ret"]) == -1).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=2, n_bootstrap=2000, seed=0, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: {illiq_group}-illiq n={len(sub)} P(continuation)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building merged CLV x illiquidity-regime panel...")
    merged = build_merged(rth)
    print(f"Total usable trading days (CLV+illiquidity available): {len(merged)}")

    run_block(merged, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(merged, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication, LOW-CLV / HIGH-illiquidity\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(merged, year, "high")
    print(f"\n{'=' * 90}\nYear-by-year replication, LOW-CLV / LOW-illiquidity\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(merged, year, "low")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Illiquidity-regime conditioning of the LOW-CLV/REVERSAL lead: does market state make it stronger?")


if __name__ == "__main__":
    main()
