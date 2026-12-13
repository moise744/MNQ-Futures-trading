"""Level-controlled robustness check on the VPIN magnitude finding
(mnq_vpin_toxicity_magnitude_evidence_gathering.py, a genuine two-gate
pass: both blocks significant at all 3 horizons, p<0.05, same sign).

Mirrors the discipline already applied to the activity-clustering-ratio
classifier (v22.1): a naive positive result could simply re-derive
already-known volatility clustering (elevated ACTIVITY LEVEL predicting
elevated forward volatility, a standard GARCH-type effect) rather than
genuine order-flow-imbalance content. On a volume clock, each bucket
holds roughly equal VOLUME by construction, so the natural "activity
level" analogue is how fast buckets fill in calendar time -- a trailing
average BUCKET DURATION (minutes/bucket). Short durations = high
activity; long durations = low activity. This demeans both VPIN and
forward realized volatility within terciles of trailing bucket-duration
level, isolating whatever remains associated with order-flow imbalance
specifically, beyond mere activity level.

Budget-free Discovery-phase diagnostic (RESEARCH_RULES.md Part II Sec II.12) --
NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 2/60 used).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_vpin_toxicity_magnitude_evidence_gathering import (
    build_volume_buckets, build_vpin,
)

LEVEL_BINS = 3
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def level_control_residual(level: pd.Series, target: pd.Series) -> pd.Series:
    bins = pd.qcut(level, LEVEL_BINS, labels=False, duplicates="drop")
    means_by_bin = target.groupby(bins).transform("mean")
    return target - means_by_bin


def run_block(rth_full: pd.DataFrame, buckets_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    b_block = buckets_full[(buckets_full.index >= pd.Timestamp(start, tz="America/New_York")) &
                            (buckets_full.index <= pd.Timestamp(end, tz="America/New_York"))].copy()
    # Trailing average bucket duration (minutes), causal (shifted), the volume-clock analogue of
    # "activity level" -- short duration = high activity, long duration = low activity.
    b_block["duration_min"] = b_block.index.to_series().diff().dt.total_seconds() / 60.0
    b_block["activity_level"] = b_block["duration_min"].rolling(50, min_periods=50).mean().shift(1)

    valid = b_block.dropna(subset=["vpin", "activity_level"])
    threshold = valid["vpin"].quantile(0.90)
    events = valid[valid["vpin"] >= threshold]
    print(f"  n elevated-VPIN events: {len(events):,}")

    r_block = rth_full[(rth_full.index >= pd.Timestamp(start, tz="America/New_York")) &
                        (rth_full.index <= pd.Timestamp(end, tz="America/New_York"))]
    log_close = np.log(r_block["close"])
    ret_1m = log_close.diff()

    for h in FORWARD_HORIZONS_MIN:
        fwd_vol = ret_1m.rolling(h).std().shift(-h)
        matched = fwd_vol.reindex(events.index, method="nearest", tolerance=pd.Timedelta(minutes=2)).dropna()
        sub = events.loc[matched.index]

        vpin_vals = sub["vpin"]
        res_raw = block_bootstrap_correlation(vpin_vals.tolist(), matched.tolist(), block_size=BLOCK_SIZE,
                                               n_bootstrap=3000, seed=0)
        sig_raw = "SIGNIFICANT" if res_raw.p_value < 0.05 else "not significant"
        print(f"  horizon={h}m  (1) PRIMARY unconditioned: n={len(matched):,}, r={res_raw.point_estimate:+.4f}, "
              f"p={res_raw.p_value:.4f} [{sig_raw}]")

        vpin_resid = level_control_residual(sub["activity_level"], vpin_vals)
        fwd_resid = level_control_residual(sub["activity_level"], matched)
        res_ctrl = block_bootstrap_correlation(vpin_resid.tolist(), fwd_resid.tolist(), block_size=BLOCK_SIZE,
                                                n_bootstrap=3000, seed=0)
        sig_ctrl = "SIGNIFICANT" if res_ctrl.p_value < 0.05 else "not significant"
        print(f"  horizon={h}m  (2) LEVEL-CONTROLLED (VPIN beyond activity level): "
              f"r={res_ctrl.point_estimate:+.4f}, p={res_ctrl.p_value:.4f} [{sig_ctrl}]")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    print("Building volume-clock buckets...")
    buckets = build_volume_buckets(rth)
    buckets = build_vpin(buckets)

    run_block(rth, buckets, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, buckets, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Level-controlled robustness check on the VPIN magnitude finding, mirroring the discipline")
    print("already applied to the activity-clustering-ratio classifier (v22.1).")


if __name__ == "__main__":
    main()
