"""FX Macro Nowcasting Program -- the genuine JOINT-horizon test named as
the one un-tried construction in the 5-country accumulation pilot's own
report (`reports/FXGOLD_MACRO_NOWCASTING_ACCUMULATED_SIGNAL_PILOT_GERMANY_
FRANCE.md`, third addendum): every horizon tested individually (1/5/10/20
trading days) leans the same direction, but no single horizon has both a
significant dev cell and a significant validation cell simultaneously --
the identical validation-passes/dev-fails shape that sank Hypothesis OO's
own formal test. This asks whether a genuine JOINT target across all four
already-used horizons (not a new, cherry-picked horizon) resolves that
gap.

Budget-free Discovery-phase screen -- NOT a pre-registered hypothesis, no
variant budget consumed.

Joint-target construction, defined here and NOT altered after being run:
for each monthly observation, take the forward log-return at each of the
four already-established horizons (1/5/10/20 trading days), z-score each
horizon's OWN return distribution within its own block (dev z-scored
against dev's own mean/std, validation against validation's own -- this
is a target-side normalization, not a predictor-side one, and does not
leak across the dev/validation boundary), then average the four z-scored
returns into one composite target per observation. This avoids the raw
average being dominated by the naturally larger variance of longer
horizons, and combines exactly the four horizons already used throughout
this thread -- not a new, arbitrarily chosen single horizon.
"""
from __future__ import annotations

import numpy as np

from engine.features.significance import block_bootstrap_correlation
from scripts.eurusd_accumulated_signal_5country_evidence_gathering import (
    BLOCK_SIZE,
    DEV_END,
    DEV_START,
    HORIZONS_DAYS,
    VAL_END,
    VAL_START,
    build_accumulated_signal,
    build_daily,
    forward_return_after_publish,
)

ALPHA = 0.05


def build_joint_target(sig_block, daily) -> tuple[list, list]:
    """Returns (xs, joint_target) paired lists, dropping any observation
    missing a forward return at any of the four horizons."""
    xs_full = sig_block["accumulated_signal"].to_numpy()
    per_horizon_returns = []
    for h in HORIZONS_DAYS:
        fwd = forward_return_after_publish(daily, sig_block["publish_date"], h)
        per_horizon_returns.append(np.array(fwd, dtype=float))

    # Keep only rows with a valid return at ALL four horizons.
    valid_mask = np.all([~np.isnan(r) for r in per_horizon_returns], axis=0)
    xs = xs_full[valid_mask]
    horizon_matrix = np.array([r[valid_mask] for r in per_horizon_returns])  # shape (4, n)

    # Z-score each horizon's own return distribution WITHIN this block only.
    z_matrix = np.zeros_like(horizon_matrix)
    for i in range(horizon_matrix.shape[0]):
        col = horizon_matrix[i]
        z_matrix[i] = (col - col.mean()) / col.std()

    joint_target = z_matrix.mean(axis=0)
    return xs.tolist(), joint_target.tolist()


def main():
    sig = build_accumulated_signal()
    dev = sig[(sig["month"] >= DEV_START) & (sig["month"] <= DEV_END)]
    val = sig[(sig["month"] >= VAL_START) & (sig["month"] <= VAL_END)]
    dev_daily = build_daily(DEV_START, "2019-06-30")
    val_daily = build_daily(VAL_START, "2026-08-31")

    print("=" * 78)
    print("JOINT-HORIZON TEST -- composite target: mean of z-scored forward returns at 1/5/10/20 trading days")
    print("(each horizon z-scored against its OWN block's own mean/std, no target-side leakage across blocks)")
    print("=" * 78)

    print(f"\n--- Development block ({DEV_START}..{DEV_END}) ---")
    dev_xs, dev_target = build_joint_target(dev, dev_daily)
    dev_res = block_bootstrap_correlation(dev_xs, dev_target, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
    print(f"  n={len(dev_xs)}, r={dev_res.point_estimate:+.4f}, p={dev_res.p_value:.4f}, "
          f"CI=[{dev_res.ci_low:+.4f},{dev_res.ci_high:+.4f}]")
    gate1_pass = dev_res.p_value < ALPHA and dev_res.point_estimate > 0
    print(f"  Gate 1: {'PASS' if gate1_pass else 'FAIL'}")

    print(f"\n--- Validation block ({VAL_START}..{VAL_END}) ---")
    val_xs, val_target = build_joint_target(val, val_daily)
    val_res = block_bootstrap_correlation(val_xs, val_target, block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0)
    print(f"  n={len(val_xs)}, r={val_res.point_estimate:+.4f}, p={val_res.p_value:.4f}, "
          f"CI=[{val_res.ci_low:+.4f},{val_res.ci_high:+.4f}]")
    gate2_pass = val_res.p_value < ALPHA and val_res.point_estimate > 0
    print(f"  Gate 2: {'PASS' if gate2_pass else 'FAIL'}")

    supported = gate1_pass and gate2_pass
    print(f"\n{'=' * 78}\nJOINT-HORIZON DISCOVERY-PHASE RESULT: {'BOTH GATES PASS' if supported else 'NOT BOTH GATES PASS'}")
    print("=" * 78)
    print("This is still a Discovery-phase screen, not a formal hypothesis -- no variant budget consumed.")
    print("A pass on both gates here would be the first evidence in this program that the accumulation")
    print("signal's own predictive content is genuine but horizon-diffuse, not confined to (or absent from)")
    print("any single lag -- worth a real pre-registration if so. A fail on either gate closes this specific")
    print("joint construction, the last untried angle for this candidate, honestly.")


if __name__ == "__main__":
    main()
