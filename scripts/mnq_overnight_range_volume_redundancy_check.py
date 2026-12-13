"""Redundancy disclosure check: how correlated are the overnight-RANGE
ratio (this screen) and the overnight-VOLUME ratio (v22.102) with each
other? Per this program's own established discipline (e.g. the archived
VXV/VIX spread check), two magnitude findings sharing a data source
should have their own mutual correlation disclosed explicitly rather
than silently assumed independent or redundant.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scipy import stats

from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_range_rth_volatility_evidence_gathering import (
    ADR_WINDOW,
    build_daily_overnight_range,
)
from mnq_overnight_volume_rth_volatility_evidence_gathering import build_daily_panel


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    daily_orange = build_daily_overnight_range(full, rth)
    daily_orange["orange_ratio"] = daily_orange["overnight_range"] / daily_orange["overnight_range"].shift(1).rolling(ADR_WINDOW).mean()

    daily_ovol = build_daily_panel(full, rth)
    daily_ovol["ovol_ratio"] = daily_ovol["overnight_volume"] / daily_ovol["overnight_volume"].shift(1).rolling(ADR_WINDOW).mean()

    merged = daily_orange[["orange_ratio"]].join(daily_ovol[["ovol_ratio"]], how="inner").dropna()
    r, p = stats.pearsonr(merged["orange_ratio"], merged["ovol_ratio"])
    print(f"\nOvernight-range-ratio vs. overnight-volume-ratio correlation (full 2020-2025 history, n={len(merged):,}):")
    print(f"  r={r:+.4f}, p={p:.4g}")
    print(f"  r-squared = {r**2:.4f} (shared variance)")


if __name__ == "__main__":
    main()
