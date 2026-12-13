"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.381+)
-- Track B, a genuinely fresh magnitude question mirroring v22.381's own
overnight swing-density night-to-night persistence finding, but for
overnight RANGE instead of fractal-complexity: does an overnight
session's own price range predict the FOLLOWING overnight session's own
range?

Distinct from every prior overnight-range construction this program has
run: overnight range -> SAME-night's forward RTH realized volatility
(v22.185, PROMISING/EXPLORATORY), the 30-minute range-persistence
classifier (v22.166/167, intraday, not overnight-to-overnight), and the
daily RTH range-persistence classifier (v22.379, RTH-to-RTH, not
overnight-to-overnight). This is the direct range analogue of v22.381's
own swing-density night-to-night persistence test, completing the
natural pair (does "how choppy" persist night-to-night, and does "how
wide" persist night-to-night).

Question A (magnitude) ONLY, per Part I Sec 6 -- no directional claim.

Construction: reuses the already-verified `build_daily_overnight_range()`
computation from v22.185 verbatim (overnight window = prior RTH close
16:00 ET through today's RTH open 09:30 ET, RTH-only entries/exits per
Part I Sec 2's hard no-overnight-exposure requirement, overnight session
used only to define the signal per Part I Sec 19). Overnight range
terciled within each block; forward target = the immediately following
overnight session's own range. Standard dev 2020-2022/validation
2023-2025 split.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). MNQ_CAA1/XAUUSD_ARLB1 entirely untouched.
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
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range

DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def add_next_night_range(daily: pd.DataFrame) -> pd.DataFrame:
    daily = daily.sort_index().copy()
    daily["next_overnight_range"] = daily["overnight_range"].shift(-1)
    return daily.dropna(subset=["overnight_range", "next_overnight_range"])


def run_block(daily: pd.DataFrame, label: str):
    print(f"\n{'=' * 90}\n{label} -- overnight range -> NEXT overnight session's own range")
    print("=" * 90)
    terciles = daily["overnight_range"].quantile([1 / 3, 2 / 3])
    low = daily[daily["overnight_range"] <= terciles.iloc[0]]
    high = daily[daily["overnight_range"] > terciles.iloc[1]]
    print(f"  n LOW-range nights: {len(low):,}, n HIGH-range nights: {len(high):,}")
    if len(low) < 15 or len(high) < 15:
        print("  too few obs, skipping")
        return
    res = block_bootstrap_difference(high["next_overnight_range"].tolist(), low["next_overnight_range"].tolist(),
                                      block_size_a=5, block_size_b=5, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  LOW mean next-night range: {low['next_overnight_range'].mean():.2f}pt")
    print(f"  HIGH mean next-night range: {high['next_overnight_range'].mean():.2f}pt")
    print(f"  diff={res.point_estimate:+.4f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building daily panel with overnight ranges...")
    daily = build_daily_overnight_range(full, rth)
    daily = add_next_night_range(daily)
    print(f"Total usable trading days (with a following-night reading): {len(daily):,}")

    dev = daily[(daily.index >= pd.Timestamp(DEV_START)) & (daily.index <= pd.Timestamp(DEV_END))]
    val = daily[(daily.index >= pd.Timestamp(VAL_START)) & (daily.index <= pd.Timestamp(VAL_END))]

    run_block(dev, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(val, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Does overnight RANGE persist night-to-night, the way overnight swing-density already does (v22.381)")
    print("and daily RTH range already does (v22.166/379)? Question A (magnitude) only.")


if __name__ == "__main__":
    main()
