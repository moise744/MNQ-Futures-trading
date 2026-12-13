"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.398+)
-- Track B, a genuinely fresh Question A (magnitude) construction:
extending the already-validated "coiled spring" persistence chain
(overnight range/swing-density night-to-night, v22.381/382; RTH range
day-to-day, v22.379; RTH range 30-min block-to-block, v22.166) to a
data channel never yet tested for its OWN day-to-day persistence: Roll's
(1984) implied bid-ask spread (v22.290, already validated as an
intraday magnitude classifier predicting forward REALIZED VOLATILITY,
but never itself tested for whether the day's own average illiquidity
level persists into the FOLLOWING day's own average illiquidity level
-- an "illiquidity clustering" question, genuinely distinct from
"illiquidity predicts volatility").

Mechanism (Question A only, no directional claim): microstructure
illiquidity (the effective bid-ask spread, however estimated) is
well-documented in the market-microstructure literature to cluster over
time -- periods of thin, uncertain liquidity provision tend to persist
for multiple sessions before genuinely resolving, distinct from (though
plausibly related to) volatility clustering itself. This screen asks
whether that clustering is visible at the coarsest, simplest possible
resolution: a full trading day's own AVERAGE Roll-implied spread
predicting the immediately following day's own average.

Construction: reuses `build_panel()` from
mnq_roll_implied_spread_volatility_evidence_gathering.py verbatim (the
already-verified causal, day-boundary-respecting Roll-spread estimator)
-- only the per-bar `roll_spread` column is used here, aggregated to one
mean value per RTH trading day. Causally normalized by a trailing
20-day rolling average (shifted one day), terciled within each block;
forward target = the FOLLOWING trading day's own mean Roll spread.
Question A (magnitude) ONLY.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025. MNQ_CAA1/MNQ_SMBR1/MNQ_MDEHV1/XAUUSD_ARLB1
entirely untouched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_roll_implied_spread_volatility_evidence_gathering import build_panel

TRAILING_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(panel: pd.DataFrame) -> pd.DataFrame:
    daily = panel.groupby("trade_date")["roll_spread"].mean().to_frame("day_roll_spread")
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["trailing_avg"] = daily["day_roll_spread"].rolling(TRAILING_DAYS, min_periods=TRAILING_DAYS).mean().shift(1)
    daily["spread_ratio"] = daily["day_roll_spread"] / daily["trailing_avg"]
    daily["next_day_spread"] = daily["day_roll_spread"].shift(-1)
    return daily.dropna(subset=["spread_ratio", "next_day_spread"])


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    lo = daily["spread_ratio"].quantile(1 / 3)
    hi = daily["spread_ratio"].quantile(2 / 3)
    low = daily[daily["spread_ratio"] <= lo]
    high = daily[daily["spread_ratio"] > hi]
    print(f"  n LOW-illiquidity days: {len(low):,}, n HIGH-illiquidity days: {len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return None
    res = block_bootstrap_difference(high["next_day_spread"].tolist(), low["next_day_spread"].tolist(),
                                      block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  LOW mean next-day roll_spread: {low['next_day_spread'].mean():.4f}")
    print(f"  HIGH mean next-day roll_spread: {high['next_day_spread'].mean():.4f}")
    print(f"  diff={res.point_estimate:+.5f}, p={res.p_value:.4f} [{sig}]")
    return res


def run_year(daily: pd.DataFrame, year: int):
    sub = daily[daily.index.year == year]
    lo = sub["spread_ratio"].quantile(1 / 3)
    hi = sub["spread_ratio"].quantile(2 / 3)
    low = sub[sub["spread_ratio"] <= lo]
    high = sub[sub["spread_ratio"] > hi]
    if len(low) < 8 or len(high) < 8:
        print(f"  {year}: too few obs, skipping")
        return
    res = block_bootstrap_difference(high["next_day_spread"].tolist(), low["next_day_spread"].tolist(),
                                      block_size_a=3, block_size_b=3, n_bootstrap=2000, seed=0)
    sig = "SIG" if res.p_value < 0.05 else "ns"
    print(f"  {year}: n_low={len(low)} n_high={len(high)} diff={res.point_estimate:+.5f} p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building per-bar Roll-implied-spread panel (reusing verified build_panel())...")
    panel = build_panel(rth)
    daily = build_daily(panel)
    print(f"Total usable trading days: {len(daily):,}")

    dev = daily[(daily.index >= DEV_START) & (daily.index <= DEV_END)]
    val = daily[(daily.index >= VAL_START) & (daily.index <= VAL_END)]

    dev_res = run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    val_res = run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    both_sig = (dev_res is not None and dev_res.p_value < 0.05
                and val_res is not None and val_res.p_value < 0.05)
    same_sign = (dev_res is not None and val_res is not None
                 and np.sign(dev_res.point_estimate) == np.sign(val_res.point_estimate))

    if both_sig and same_sign:
        print(f"\n{'=' * 90}\nTwo-gate PASS -- running year-by-year replication check\n{'=' * 90}")
        for year in range(2020, 2026):
            run_year(daily, year)

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Roll-implied-spread day-to-day persistence (illiquidity clustering) -- tests whether the")
    print("already-validated 'coiled spring' account extends to a liquidity measure at daily resolution.")


if __name__ == "__main__":
    main()
