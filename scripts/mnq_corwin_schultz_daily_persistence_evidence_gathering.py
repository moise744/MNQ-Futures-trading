"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.399+)
-- Track B, extending the "coiled spring" persistence chain to a SIXTH
sampling resolution/data channel: does the Corwin & Schultz (2012)
high-low spread estimator -- already validated as an intraday magnitude
classifier (v22.294, predicting forward realized volatility, genuinely
distinct from Roll's own estimator, r^2=0.054 overlap) and just shown
to have a Roll-spread cousin that clusters day-to-day
(v22.399, decisive two-gate pass, 6/6-year replication) -- ALSO show
day-to-day illiquidity clustering in its own right?

Motivation: v22.399 established that Roll's implied spread clusters
day-to-day (illiquidity persistence, genuinely distinct from "spread
predicts volatility"). Since the Corwin-Schultz estimator is
theoretically distinct from Roll's own (high-low range ratios over 2
consecutive periods, not serial return covariance -- already shown to
share only ~5% variance with Roll's spread, v22.294), this asks whether
the SAME illiquidity-clustering phenomenon is a genuine, estimator-
independent property of MNQ's own microstructure, or an artifact
specific to Roll's own bid-ask-bounce construction.

Construction: reuses `build_panel()` from
mnq_corwin_schultz_spread_volatility_evidence_gathering.py verbatim
(the already-verified causal, day-boundary-respecting CS-spread
estimator) -- only the per-bar `cs_spread` column is used here,
aggregated to one mean value per RTH trading day. Causally normalized
by a trailing 20-day rolling average (shifted one day), terciled within
each block; forward target = the FOLLOWING trading day's own mean
cs_spread. Question A (magnitude) ONLY.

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
from mnq_corwin_schultz_spread_volatility_evidence_gathering import build_panel

TRAILING_DAYS = 20
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily(panel: pd.DataFrame) -> pd.DataFrame:
    panel = panel.copy()
    panel["trade_date"] = panel.index.date
    daily = panel.groupby("trade_date")["cs_spread"].mean().to_frame("day_cs_spread")
    daily.index = pd.to_datetime(list(daily.index))
    daily = daily.sort_index()
    daily["trailing_avg"] = daily["day_cs_spread"].rolling(TRAILING_DAYS, min_periods=TRAILING_DAYS).mean().shift(1)
    daily["spread_ratio"] = daily["day_cs_spread"] / daily["trailing_avg"]
    daily["next_day_spread"] = daily["day_cs_spread"].shift(-1)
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
    print(f"  LOW mean next-day cs_spread: {low['next_day_spread'].mean():.5f}")
    print(f"  HIGH mean next-day cs_spread: {high['next_day_spread'].mean():.5f}")
    print(f"  diff={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")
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
    print(f"  {year}: n_low={len(low)} n_high={len(high)} diff={res.point_estimate:+.6f} p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building per-bar Corwin-Schultz-spread panel (reusing verified build_panel())...")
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
    print("Corwin-Schultz-spread day-to-day persistence -- tests whether the just-validated Roll-spread")
    print("illiquidity-clustering finding (v22.399) is estimator-independent or Roll-specific.")


if __name__ == "__main__":
    main()
