"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.332+)
-- Track B, third application of the intraday Roll-implied illiquidity
estimator (v22.290-291) as a conditioning variable, motivated directly by
v22.332's own genuinely interesting (though non-monotonic) result on the
structurally similar swing-structure-break candidate: does the same
HIGH-illiquidity/stronger-reclaim account appear on the prior-day-level
liquidity-sweep-failure-reclaim candidate (v21.3, NULL, pooled) -- a
different reference level (a fixed daily boundary, not a locally-adaptive
fractal swing point) but the identical sweep/reclaim mechanism shape.

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: HIGH-illiquidity account -- a prior-day-level sweep and
reclaim occurring while the effective bid-ask spread is genuinely wide
is more likely a mechanical stop-hunt/liquidity-grab in a thin market,
favoring a STRONGER reclaim/fade once real liquidity returns.
LOW-illiquidity account -- a sweep occurring in a genuinely liquid,
efficient environment is more likely a real breakout attempt, favoring
continuation (or a WEAKER reclaim).

Construction: reuses the frozen prior-day-level sweep/reclaim event
population verbatim (v21.3: build_prior_day_levels, find_sweeps,
find_reclaims); reuses the already-validated intraday Roll-spread
bar-level construction verbatim (20-bar trailing rolling covariance of
consecutive close-to-close price changes, per-day, shifted by one bar --
no lookahead), terciled within each block.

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
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    to_rth, build_prior_day_levels, find_sweeps, find_reclaims,
)
from mnq_swing_break_roll_spread_conditioning_evidence_gathering import add_roll_spread

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())].copy()
    events = block[(block["reclaim_dir"] != 0) & block["roll_spread"].notna()].copy()
    print(f"  n reclaim events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    lo = events["roll_spread"].quantile(1 / 3)
    hi = events["roll_spread"].quantile(2 / 3)

    log_close = np.log(block["close"])
    for name, mask in [("LOW illiquidity (efficient)", events["roll_spread"] <= lo),
                        ("MID illiquidity", (events["roll_spread"] > lo) & (events["roll_spread"] < hi)),
                        ("HIGH illiquidity (dislocation)", events["roll_spread"] >= hi)]:
        sub = events.loc[mask]
        print(f"  -- {name} (n={len(sub):,}) --")
        for h in FORWARD_HORIZONS_MIN:
            fwd = log_close.shift(-h) - log_close
            sub_fwd = fwd.reindex(sub.index).dropna()
            e = sub.loc[sub_fwd.index]
            if len(sub_fwd) < 15:
                print(f"    horizon={h}m: too few obs (n={len(sub_fwd)}), skipping")
                continue
            signed = sub_fwd * (-e["reclaim_dir"])
            res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            print(f"    horizon={h}m: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)

    print("Building prior-day-level sweep/reclaim event population and intraday Roll-spread series...")
    rth = build_prior_day_levels(rth)
    rth = find_sweeps(rth)
    rth = find_reclaims(rth)
    rth = add_roll_spread(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (Track B, not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Intraday Roll-implied illiquidity, applied to the prior-day-level sweep-reclaim candidate --")
    print("does the same reference-level-agnostic account already found on the swing-break candidate hold here?")


if __name__ == "__main__":
    main()
