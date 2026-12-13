"""FX & XAU/USD track, USD/JPY -- Discovery-phase evidence-gathering
(RESEARCH_RULES.md 0.15/0.20, budget-free, not a pre-registered hypothesis):
DEV-BLOCK-ONLY screen (deliberately NOT touching validation, to preserve
the option of a genuinely blind formal test later) of whether Hypothesis
D's own oil/USD-JPY relationship (dev-fail/validation-pass, a pattern
already flagged elsewhere on this track as a possible 2022-2024-macro-
trend confound) concentrates specifically in a VIX regime, using the
SAME dev-block-frozen median-VIX threshold established in the Turnaround-
Tuesday screen, for methodological consistency.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_fxgold_usdjpy_d_oil import build_panel as build_oil_panel
from scripts.usdjpy_vix_regime_directional_interaction_evidence_gathering import load_vix, vix_on_or_before

DEV_START, DEV_END = "2008-01-01", "2021-12-31"


def main():
    print("Loading VIX...")
    vix = load_vix()
    dev_vix_values = vix[(vix.index >= pd.Timestamp(DEV_START)) & (vix.index <= pd.Timestamp(DEV_END))]
    median_vix = float(dev_vix_values.median())
    print(f"Dev-block median VIX (frozen threshold, same as Turnaround-Tuesday screen): {median_vix:.2f}")

    print("\nLoading oil/USD-JPY panel (dev block ONLY -- validation deliberately not touched)...")
    panel = build_oil_panel(DEV_START, DEV_END)
    panel["date_ts"] = pd.to_datetime(panel["date_only"])
    panel["vix"] = panel["date_ts"].apply(lambda d: vix_on_or_before(vix, d))
    panel = panel.dropna(subset=["vix", "oil_change", "fwd_ret_1d"])

    print(f"n = {len(panel)} qualifying dev-block days with known VIX")

    high = panel[panel["vix"] >= median_vix]
    low = panel[panel["vix"] < median_vix]

    for label, sub in [("HIGH-VIX days", high), ("LOW-VIX days", low)]:
        r, p = stats.pearsonr(sub["oil_change"], sub["fwd_ret_1d"])
        print(f"  {label}: n={len(sub):5d}  r={r:+.4f}  p={p:.4f}")

    print("\n(Validation block deliberately NOT examined -- preserved genuinely blind for any future formal test.)")


if __name__ == "__main__":
    main()
