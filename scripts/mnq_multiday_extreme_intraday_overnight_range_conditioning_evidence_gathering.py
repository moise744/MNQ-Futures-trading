"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.383+)
-- Track B, a fresh conditioning of the intraday-only-hold multi-day
-extreme-move reversal candidate (v22.236-237, MARGINAL -- a real,
cost-surviving edge, CPCV-clean, but statistically underpowered at
~150 events/block) using the newly-validated overnight-range magnitude
classifier (v22.185/382) as the conditioning variable -- a genuinely new
combination never tried on this specific candidate. Distinct from the
two conditioning variables already tried on it: accompanying-3-day
volume (v22.327, NOT confirmed as pre-registered) and daily-aggregate
Roll-implied illiquidity (v22.331, NULL, ordering flip between blocks).

Mechanism, both tested equally: HIGH-overnight-range (the night
immediately preceding entry showed a genuine, still-unresolved price
-discovery event -- a "confirming" precondition, since the multi-day
extreme trigger and an elevated overnight range both point toward
unresolved dislocation) vs. LOW-overnight-range (a calm night ahead of
the RTH entry, suggesting the multi-day move has already been digested
and priced in, a weaker signal).

Construction: reuses the identical intraday-only-hold trigger/entry/exit
construction from v22.236 verbatim (3-day cumulative-return z-score
trigger, extreme decile, RTH-open-to-RTH-close hold, REVERSAL direction
as the primary account); merges with the already-verified overnight
_range computation (v22.185) for the SAME overnight window immediately
preceding entry (prior RTH close through today's own RTH open), terciled
within each block.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
3/60 used). Split-sample discipline (Part I Sec 10): dev 2020-2022,
validation 2023-2025.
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
from mnq_multiday_extreme_intraday_reversal_evidence_gathering import build_daily_panel
from mnq_overnight_range_rth_volatility_evidence_gathering import build_daily_overnight_range

EXTREME_DECILE = 0.10
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_merged_panel(full: pd.DataFrame, rth: pd.DataFrame) -> pd.DataFrame:
    daily = build_daily_panel(rth)
    range_daily = build_daily_overnight_range(full, rth)

    daily.index = pd.to_datetime(daily.index).normalize()
    range_daily.index = pd.to_datetime(range_daily.index).normalize()

    merged = daily.join(range_daily[["overnight_range"]], how="inner")
    return merged.dropna(subset=["trigger_z", "today_ret", "overnight_range"])


def run_block(daily: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = daily[(daily.index >= pd.Timestamp(start)) & (daily.index <= pd.Timestamp(end))]
    lo = block["trigger_z"].quantile(EXTREME_DECILE)
    hi = block["trigger_z"].quantile(1 - EXTREME_DECILE)
    extreme = block[(block["trigger_z"] <= lo) | (block["trigger_z"] >= hi)].copy()
    print(f"  n extreme-trigger days: {len(extreme):,}")
    if len(extreme) < 15:
        print("  too few obs, skipping")
        return

    terciles = extreme["overnight_range"].quantile([1 / 3, 2 / 3])
    low = extreme[extreme["overnight_range"] <= terciles.iloc[0]]
    high = extreme[extreme["overnight_range"] > terciles.iloc[1]]
    for name, sub in [("LOW-overnight-range", low), ("HIGH-overnight-range", high)]:
        signed = (sub["today_ret"] * np.sign(sub["trigger_z"]) * -1).tolist()  # REVERSAL direction
        if len(signed) < 10:
            print(f"    {name}: too few obs (n={len(signed)}), skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    {name}: n={len(sub):,}, mean(reversal-signed)={res.point_estimate:+.6f}, "
              f"p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building intraday-only-hold multi-day-extreme panel with overnight-range conditioning...")
    daily = build_merged_panel(full, rth)
    print(f"Total usable trading days: {len(daily):,}")

    run_block(daily, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(daily, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Does overnight-range regime (immediately preceding entry) discriminate the intraday-only-hold")
    print("multi-day-extreme-move reversal candidate's own edge (v22.236-237, MARGINAL)?")


if __name__ == "__main__":
    main()
