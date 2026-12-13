"""Redundancy check between the two OHLC-only spread estimators now
validated in this program: Corwin-Schultz (v22.294) and Roll (v22.290),
matching the established discipline already applied to other classifier
pairs (e.g. VXV/VIX, range-persistence/clustering-ratio, VA-width/range-
persistence)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from mnq_corwin_schultz_spread_volatility_evidence_gathering import compute_cs_spread
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_roll_implied_spread_volatility_evidence_gathering import build_panel as build_roll_panel


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    cs = compute_cs_spread(rth)
    roll_panel = build_roll_panel(rth)

    combined = pd.DataFrame({"cs_spread": cs, "roll_spread": roll_panel["roll_spread"]}).dropna()
    corr = combined["cs_spread"].corr(combined["roll_spread"])
    print(f"n={len(combined):,}")
    print(f"Corwin-Schultz vs Roll correlation: r={corr:.4f}, r^2={corr**2:.4f}")


if __name__ == "__main__":
    main()
