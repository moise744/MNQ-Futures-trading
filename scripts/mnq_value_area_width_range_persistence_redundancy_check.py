"""Redundancy disclosure check: how correlated is the Value-Area-width
ratio (v22.199) with the already-validated range-persistence classifier's
own range_z (v22.166)? Aligned onto daily frequency (VA width is
inherently daily; range_z averaged per day) for a fair comparison.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_range_persistence_short_horizon_evidence_gathering import build_signal as build_range_signal
from mnq_value_area_width_volatility_evidence_gathering import build_panel


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    va_panel = build_panel(rth)

    range_signal = build_range_signal(rth)
    range_signal["trade_date"] = pd.to_datetime(range_signal.index.date)
    daily_range_z = range_signal.groupby("trade_date")["range_z"].mean()

    merged = va_panel[["va_width_ratio"]].join(daily_range_z.rename("range_z_daily_mean"), how="inner").dropna()
    r, p = stats.pearsonr(merged["va_width_ratio"], merged["range_z_daily_mean"])
    print(f"\nva_width_ratio vs. daily-mean range_z (n={len(merged):,}):")
    print(f"  r={r:+.4f}, p={p:.4g}, r-squared={r**2:.4f}")


if __name__ == "__main__":
    main()
