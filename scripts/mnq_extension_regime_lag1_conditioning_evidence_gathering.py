"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.411+)
-- Phase 3 of the owner-directed research-strategy revision (v22.408):
a genuinely fresh STATE-FIRST regime investigation, not anchored to the
CLV lead (which has already had two regime-conditioning attempts closed
NULL, v22.410/411, a reasonable stopping point for that specific
candidate). This tests a state variable never yet used as a regime
classifier in this program: PRICE EXTENSION FROM ITS OWN TRAILING
AVERAGE (how far the day's own close sits, in percentage terms, from a
20-day SMA of daily closes) -- an EXTENDED-vs-EQUILIBRIUM state,
distinct from every prior "trend context" construction (v22.402's own
10-day SMA sign, a directional classifier, not a magnitude/distance
one) and from the already-tested volatility-LEVEL regime (v19.14/15,
v22.411 -- volatility measures how much price moves, not how far it
currently sits from its own recent average).

Applied to an ALREADY-established base signal genuinely distinct from
the CLV lead: the simplest possible daily lag-1 return-sign
autocorrelation (v22.364, MARGINAL -- a real development-block reversal
effect, p=0.0067, that fades to non-significance in validation while
staying correctly signed). This broadens the state-first investigation
beyond CLV specifically, matching the v22.408 framework's own intent
that the state variable, not any one candidate, is the primary object.

Mechanism, both tested with equal seriousness: the classical account
predicts mean-reversion (here, the already-observed reversal lean in
the daily lag-1 autocorrelation) should concentrate in the EXTENDED
regime (price far from its own recent average, more likely a temporary
overshoot that corrects) and weaken or reverse in the EQUILIBRIUM
regime (price near its own recent average, where yesterday's own
direction may instead reflect genuine, still-developing momentum).

Construction: extension = (day_close - SMA20) / SMA20, causal (SMA
computed on the trailing 20 days INCLUDING today, fully known at
today's own close, before tomorrow begins); |extension| median-split
within each block into EXTENDED (top half) and EQUILIBRIUM (bottom
half) regimes. Reuses the already-verified daily-return infrastructure;
forward target = tomorrow's own full RTH-session return, signed onto
REVERSAL of today's own direction (matching v22.364's own already-
established reversal lean).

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

SMA_WINDOW_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    grp = rth.groupby("trade_date")
    daily = grp.agg(day_open=("open", "first"), day_close=("close", "last"))
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["day_ret"] = np.log(daily["day_close"]) - np.log(daily["day_open"])
    daily["sma20"] = daily["day_close"].rolling(SMA_WINDOW_DAYS, min_periods=SMA_WINDOW_DAYS).mean()
    daily["extension"] = ((daily["day_close"] - daily["sma20"]) / daily["sma20"]).abs()
    daily["next_day_ret"] = daily["day_ret"].shift(-1)
    return daily.dropna(subset=["extension", "next_day_ret"])


def run_group(sub: pd.DataFrame, label: str):
    n = len(sub)
    if n < 20:
        print(f"    {label}: too few observations ({n}), skipping")
        return None
    # REVERSAL: today's own direction is sign(day_ret); we bet AGAINST it for tomorrow
    implied_dir = -np.sign(sub["day_ret"])
    cont_match = (np.sign(sub["next_day_ret"]) == implied_dir).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0, null_value=0.5)
    signed_ret = (sub["next_day_ret"] * implied_dir * 10000).tolist()
    ret_res = block_bootstrap_mean(signed_ret, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig_p = "SIG" if prob_res.p_value < 0.05 else "ns"
    sig_r = "SIG" if ret_res.p_value < 0.05 else "ns"
    print(f"    {label}: n={n}, P(reversal)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig_p}] "
          f"| mean reversal return={ret_res.point_estimate:+.2f}bp p={ret_res.p_value:.4f} [{sig_r}]")
    return {"n": n, "prob": prob_res.point_estimate, "prob_p": prob_res.p_value,
            "ret": ret_res.point_estimate, "ret_p": ret_res.p_value}


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    med = block["extension"].median()
    extended = block[block["extension"] > med]
    equilibrium = block[block["extension"] <= med]
    print(f"  n total: {len(block)} (extended n={len(extended)}, equilibrium n={len(equilibrium)})")
    print(f"  EXTENDED regime (|distance from 20d SMA| above block median, {med:.4f}):")
    run_group(extended, "extended")
    print(f"  EQUILIBRIUM regime (below block median):")
    run_group(equilibrium, "equilibrium")


def run_year(daily: pd.DataFrame, year: int, regime: str):
    yr = daily[daily.index.year == year]
    if len(yr) < 20:
        print(f"  {year}: too few obs ({len(yr)}), skipping")
        return
    med = yr["extension"].median()
    sub = yr[yr["extension"] > med] if regime == "extended" else yr[yr["extension"] <= med]
    if len(sub) < 8:
        print(f"  {year}: too few obs in {regime} group ({len(sub)}), skipping")
        return
    implied_dir = -np.sign(sub["day_ret"])
    cont_match = (np.sign(sub["next_day_ret"]) == implied_dir).astype(float)
    prob_res = block_bootstrap_mean(cont_match.tolist(), block_size=2, n_bootstrap=2000, seed=0, null_value=0.5)
    sig = "SIG" if prob_res.p_value < 0.05 else "ns"
    print(f"  {year}: {regime} n={len(sub)} P(reversal)={prob_res.point_estimate:.4f} p={prob_res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily extension-from-SMA x lag-1 reversal panel...")
    daily = build_daily(rth)
    print(f"Total usable trading days: {len(daily)}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nYear-by-year replication, EXTENDED regime\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "extended")
    print(f"\n{'=' * 90}\nYear-by-year replication, EQUILIBRIUM regime\n{'=' * 90}")
    for year in range(2020, 2026):
        run_year(daily, year, "equilibrium")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Phase 3 of the v22.408 research-strategy revision)")
    print("=" * 90)
    print("Extension-from-SMA regime conditioning of daily lag-1 reversal: does market state make it informative?")


if __name__ == "__main__":
    main()
