"""A genuinely new mechanism-inventory angle, distinct from the five
conditioning attempts already run on MNQ_CAA1 (v22.19-v22.21, all of
which split the SAME event population into subsets and all failed to
discriminate a stronger/weaker sub-edge). This screen instead asks a
different, arguably more important question: does the underlying
MNQ_CAA1 MECHANISM -- continuation after a heavy-volume test of an
objectively-defined level that fails to break -- generalize to a
DIFFERENT, equally objective reference level, or is it specific to the
prior RTH day's own high/low?

Reuses the overnight-session high/low computation verbatim from v21.6
(`mnq_overnight_level_sweep_failure_reclaim_evidence_gathering.py`,
Part II Sec II.8) as the reference level, and MNQ_CAA1's own exact
absorption-test/continuation-entry logic (v22.6/v22.7) applied to that
different level -- an independent replication attempt on a different
event population, not a conditioning split of the same one. If this
mechanism is genuinely about "heavy volume testing an objective level
without breaking it," it should show a similar continuation signature
regardless of which specific objective level is used; if the effect is
specific to the prior-day high/low (a level with a particular kind of
salience -- the most recent full session's own extremes), it should not
replicate here.

PRE-REGISTERED HYPOTHESIS, stated before any result is seen: the
overnight-level version should show a continuation-leaning signed
forward return at the 15-minute horizon, in the same direction and of
broadly similar magnitude to the prior-day-level version (v22.7: dev
+0.000259, val +0.000185). Both blocks reported in full regardless of
outcome (Part I Sec 12). Explicitly not a rescue of MNQ_CAA1 (already
PROMISING/EXPLORATORY) -- this is a generalization/replication test of
the underlying mechanism on a structurally different but analogous
market state, in the same spirit as v21.3 (prior-day level, NULL) and
v21.6 (overnight level, MARGINAL) both testing the sweep-failure-reclaim
family on different levels.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    MAE_MFE_HORIZON_MIN,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_continuation_after_absorption_evidence_gathering import (
    compute_mae_mfe_continuation,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_overnight_level_sweep_failure_reclaim_evidence_gathering import (
    compute_overnight_levels,
)

FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_overnight_level_columns(rth: pd.DataFrame, full: pd.DataFrame) -> pd.DataFrame:
    """Attaches the overnight high/low to each RTH bar, reusing the SAME column names
    (`prior_day_high`/`prior_day_low`) that `find_absorption_tests` expects -- a deliberate reuse
    trick, disclosed here, that lets MNQ_CAA1's own exact construction run unmodified against a
    genuinely different reference level."""
    rth = rth.copy()
    overnight_hi, overnight_lo = compute_overnight_levels(full)
    rth["prior_day_high"] = rth["trade_date"].map(overnight_hi)
    rth["prior_day_low"] = rth["trade_date"].map(overnight_lo)
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_absorption_tests(raw_block, vol_thresh)
    events = marked[marked["test_dir"] != 0].copy()
    print(f"  n absorption-test events (overnight level): {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]  # continuation direction
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

    events_mae_mfe = compute_mae_mfe_continuation(rth_full, events).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): "
          f"MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (full + RTH, cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_overnight_level_columns(rth, full)
    rth = compute_vol_ratio(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Pre-registered expectation: continuation-leaning signed return at 15m, similar sign/magnitude")
    print("to v22.7's own prior-day-level result. A generalization/replication test on a DIFFERENT event")
    print("population, not a conditioning split of the same one. Not a rescue of MNQ_CAA1.")


if __name__ == "__main__":
    main()
