"""Directional companion to the MNQ Corwin-Schultz spread magnitude
classifier (v22.294, PROMISING/EXPLORATORY, decisive two-gate pass) --
matching this program's own established diligence pattern (every strong
magnitude classifier gets a directional companion test, e.g. Roll's own
spread v22.292, VPIN v22.160). Pre-registered expectation, disclosed up
front: the magnitude finding is expected NOT to imply a directional one.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_corwin_schultz_spread_volatility_evidence_gathering import build_panel
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    panel = build_panel(rth)

    log_close_full = np.log(rth["close"])
    fwd_signed = {}
    for h in FORWARD_HORIZONS_MIN:
        fwd_signed[h] = (log_close_full.shift(-h) - log_close_full).reindex(panel.index)

    for start, end, label in [
        (DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})"),
        (VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})"),
    ]:
        print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
        block = panel[(panel.index.date >= pd.Timestamp(start).date()) & (panel.index.date <= pd.Timestamp(end).date())]
        hi = block["cs_spread"].quantile(0.90)
        events = block[block["cs_spread"] >= hi]
        print(f"  n top-decile-spread events: {len(events):,}")
        for h in FORWARD_HORIZONS_MIN:
            fwd = fwd_signed[h].reindex(events.index).dropna()
            res = block_bootstrap_mean(fwd.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "UP-leaning" if res.point_estimate > 0 else "DOWN-leaning"
            print(f"    horizon={h}m: n={len(fwd):,}, mean_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests whether the top-decile Corwin-Schultz-spread regime carries directional content --")
    print("the magnitude finding (v22.294) stands regardless of this result.")


if __name__ == "__main__":
    main()
