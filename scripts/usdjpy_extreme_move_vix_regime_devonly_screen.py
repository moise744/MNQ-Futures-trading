"""FX & XAU/USD track, USD/JPY -- Discovery-phase evidence-gathering
(RESEARCH_RULES.md 0.15/0.20, budget-free, DEV-BLOCK ONLY, validation deliberately
NOT touched): does Hypothesis L's own extreme-single-day-move-reversal
signal (dev r=-0.2503, p=0.0876, a genuine near-miss on a tiny ~1%-of-days
population) show genuine differentiation by VIX regime, or is the
"extreme move" population itself already so confounded with high VIX
that no meaningful split is possible? Checked empirically, not assumed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_fxgold_usdjpy_l_extreme_move_reversal import (
    DEV_END, DEV_START, FWD_DAYS, PCTILE_THRESHOLD, build_daily_returns, restrict_to_window,
)
from scripts.usdjpy_vix_regime_directional_interaction_evidence_gathering import load_vix, vix_on_or_before


def main():
    print("Loading VIX...")
    vix = load_vix()
    dev_vix_values = vix[(vix.index >= pd.Timestamp(DEV_START)) & (vix.index <= pd.Timestamp(DEV_END))]
    median_vix = float(dev_vix_values.median())
    print(f"Dev-block median VIX (frozen threshold, consistent with prior screens): {median_vix:.2f}")

    print(f"\nLoading USD/JPY daily returns, dev block {DEV_START} -> {DEV_END} (validation NOT touched)...")
    full_daily = build_daily_returns(DEV_START, DEV_END)
    dev_daily = restrict_to_window(full_daily, DEV_START, DEV_END)
    threshold = np.percentile(dev_daily["daily_ret"].abs(), PCTILE_THRESHOLD)
    print(f"Extreme-move threshold (top {PCTILE_THRESHOLD}th pctile |daily_ret|, matching L's own frozen "
          f"value): {threshold:.5f}")

    dev_extreme = dev_daily[dev_daily["daily_ret"].abs() > threshold].dropna(subset=[f"fwd_ret_{FWD_DAYS}d"])
    print(f"n = {len(dev_extreme)} qualifying extreme-move days")

    dev_extreme = dev_extreme.copy()
    dev_extreme["vix"] = dev_extreme["date_only"].apply(lambda d: vix_on_or_before(vix, pd.Timestamp(d)))
    dev_extreme = dev_extreme.dropna(subset=["vix"])

    # Empirical check: is the extreme-move population actually confounded with VIX regime?
    n_high = (dev_extreme["vix"] >= median_vix).sum()
    n_low = (dev_extreme["vix"] < median_vix).sum()
    print(f"\nOf {len(dev_extreme)} extreme-move days: {n_high} occur in HIGH-VIX regime, "
          f"{n_low} occur in LOW-VIX regime (a 50/50 split under a real overall population of "
          f"{len(dev_daily)} would be ~{len(dev_daily)//2}/{len(dev_daily)//2})")

    high = dev_extreme[dev_extreme["vix"] >= median_vix]
    low = dev_extreme[dev_extreme["vix"] < median_vix]

    for label, sub in [("HIGH-VIX extreme-move days", high), ("LOW-VIX extreme-move days", low)]:
        if len(sub) < 10:
            print(f"  {label}: n={len(sub)} -- too few to test meaningfully")
            continue
        r, p = stats.pearsonr(sub["daily_ret"], sub[f"fwd_ret_{FWD_DAYS}d"])
        print(f"  {label}: n={len(sub):4d}  r={r:+.4f}  p={p:.4f}")

    print("\n(Validation block deliberately NOT examined -- preserved genuinely blind for any future formal test.)")


if __name__ == "__main__":
    main()
