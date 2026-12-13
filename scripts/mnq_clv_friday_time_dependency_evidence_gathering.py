"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.413+)
-- Phase 6 of the owner-directed research-strategy revision (v22.408):
an explicit TIME-DEPENDENCY test on the program's own current-best Track
B lead, LOW-CLV/REVERSAL (v22.407/409, PROMISING/EXPLORATORY) --
genuinely distinct from the three already-closed market-STATE
regime-conditioning attempts (trend-vs-range v22.410, volatility v22.411,
illiquidity v22.413, all NULL): this tests whether the effect's own
informativeness concentrates at a specific point in the WEEKLY calendar
cycle, not a market-condition regime.

A single, pre-registered split is used (not a five-way weekday fishing
expedition, per Part I Sec 12's own anti-data-mining discipline): FRIDAY
LOW-CLV events (the trading day immediately preceding the weekend, whose
own "next day" return per the already-verified build_daily() shift(-1)
convention correctly resolves to the following Monday, skipping the
weekend) vs. every OTHER weekday's LOW-CLV events. This specific split
is independently motivated by this program's own already-documented
finding that the weekend gap behaves qualitatively differently from an
ordinary weekday gap (v22.43: the weekday-only subset of the overnight
gap-fill screen replicated MORE cleanly than the pooled version, while
the weekend-specific subset showed no stable effect at all) -- raising a
directly analogous question for CLV: does a Friday close's own implied
reversal signal survive being tested across the much larger information
gap of a full weekend, or is it specific to an ordinary single-night
gap?

Mechanism, both tested with equal seriousness: FRIDAY LOW-CLV might show
a WEAKER reversal (the ~60-hour weekend gap gives genuinely new
information time to arrive and confirm or overwrite Friday's own closing
weakness, diluting any pure mean-reversion signal) or a STRONGER
reversal (thin, closing-hour Friday liquidity plausibly overshoots more
than an ordinary session, and the weekend itself provides no new trading
to extend the move, so the first Monday session cleanly corrects it).

Construction: reuses build_daily() from
mnq_daily_clv_persistence_evidence_gathering.py verbatim; Friday
detection via the CLV daily panel's own index.dayofweek == 4 (Monday=0);
LOW-CLV bottom-tercile split applied separately to the Friday and
non-Friday subsets within each block. Reports both the hit-rate/
probability metric and the mean-return metric per the v22.385 framing.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered formal hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 3/60 used). Standard dev 2020-2022/validation 2023-2025 split.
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

BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_group(sub: pd.DataFrame, label: str, implied_sign: int = -1):
    n = len(sub)
    if n < 15:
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
    low_g = block[block["clv"] <= lo]
    is_friday = low_g.index.dayofweek == 4
    friday_g = low_g[is_friday]
    other_g = low_g[~is_friday]
    print(f"  n total LOW-CLV: {len(low_g)} (Friday n={len(friday_g)}, other-weekday n={len(other_g)})")
    print("  FRIDAY LOW-CLV (next day = Monday, crosses the weekend gap):")
    run_group(friday_g, "friday")
    print("  OTHER-WEEKDAY LOW-CLV (ordinary single-night gap):")
    run_group(other_g, "other")


def run_year(daily: pd.DataFrame, year: int, group: str):
    yr = daily[daily.index.year == year]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    lo = yr["clv"].quantile(1 / 3)
    low_g = yr[yr["clv"] <= lo]
    is_friday = low_g.index.dayofweek == 4
    sub = low_g[is_friday] if group == "friday" else low_g[~is_friday]
    if len(sub) < 8:
        print(f"  {year}: too few obs in {group} group ({len(sub)}), skipping")
        return
    cont_match = (np.sign(sub["next_day_ret"]) == -1).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=2, n_bootstrap=2000, seed=0, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: {group} n={len(sub)} P(continuation)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily CLV panel (reusing verified build_daily())...")
    daily = build_daily(rth)
    print(f"Total usable trading days: {len(daily)}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication, FRIDAY LOW-CLV\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "friday")
    print(f"\n{'=' * 90}\nYear-by-year replication, OTHER-WEEKDAY LOW-CLV\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "other")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Time-dependency check (Phase 6, v22.408): does the LOW-CLV/REVERSAL effect concentrate on Fridays?")


if __name__ == "__main__":
    main()
