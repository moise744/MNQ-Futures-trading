"""A second replication test of the MNQ_CAA1 mechanism on a different
objective level, continuing the line of inquiry opened by v22.23 (which
found the mechanism does NOT generalize to the overnight-session level,
and interpreted that as evidence the effect is tied to the SPECIFIC
salience of the prior RTH day's own high/low -- an official, widely-
tracked session boundary).

This screen tests a level with a DIFFERENT kind of salience: round-
number levels (multiples of 100 MNQ index points), a purely psychological/
attentional anchor rather than an official session boundary, reusing the
round-level definition from the already-tested literature-grounded
round-number-barrier screen (v19.25, MARGINAL for a breakout-reaction
construction; this is a structurally different construction -- absorption
-> continuation, not a breakout reaction).

PRE-REGISTERED HYPOTHESIS, stated before any result is seen: given
v22.23's own interpretation (the mechanism is tied to a level's own
salience, not to "any objective level" generically), round numbers --
being salient for a different, psychological/attentional reason rather
than an official-boundary reason -- could plausibly show EITHER a
continuation effect (if any sufficiently salient level triggers the same
underlying participant behavior) OR no effect (if the effect is
specifically about official session boundaries and not psychological
round numbers). Both outcomes are informative and both are reported in
full regardless of which occurs (Part I Sec 12) -- this is deliberately
not a directional bet on which way it goes, but a further test of the
"salience" account's own scope.

Level tolerance: a fixed 10 points (10% of the 100-point round
increment), a disclosed, reasonable choice analogous to the original
construction's own 10%-of-reference-range tolerance, adapted because
round levels are a fixed grid rather than a day-dependent range.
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
)
from mnq_continuation_after_absorption_evidence_gathering import (
    compute_mae_mfe_continuation,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

ROUND_INCREMENT = 100.0
TOLERANCE_POINTS = 10.0
FORWARD_HORIZONS_MIN = [5, 10, 15]
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def find_round_number_tests(rth: pd.DataFrame, vol_thresh: float) -> pd.DataFrame:
    rth = rth.copy()
    highs = rth["high"].to_numpy()
    lows = rth["low"].to_numpy()
    closes = rth["close"].to_numpy()
    vol_ratio = rth["vol_ratio"].to_numpy()
    n = len(rth)

    level_above = (np.floor(closes / ROUND_INCREMENT) + 1) * ROUND_INCREMENT
    level_below = np.floor(closes / ROUND_INCREMENT) * ROUND_INCREMENT

    group_above = (pd.Series(level_above) != pd.Series(level_above).shift(1)).cumsum().to_numpy()
    group_below = (pd.Series(level_below) != pd.Series(level_below).shift(1)).cumsum().to_numpy()

    test_dir = np.zeros(n, dtype=int)
    tested_above, tested_below = set(), set()
    for i in range(n):
        if np.isnan(vol_ratio[i]) or vol_ratio[i] < vol_thresh:
            continue
        if (level_above[i] - TOLERANCE_POINTS) <= highs[i] < level_above[i] and group_above[i] not in tested_above:
            test_dir[i] = 1
            tested_above.add(group_above[i])
        if level_below[i] < lows[i] <= (level_below[i] + TOLERANCE_POINTS) and group_below[i] not in tested_below:
            test_dir[i] = -1
            tested_below.add(group_below[i])

    rth["test_dir"] = test_dir
    return rth


def run_block(rth_full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label}\n{'=' * 78}")
    raw_block = rth_full[(rth_full.index.date >= pd.Timestamp(start).date()) & (rth_full.index.date <= pd.Timestamp(end).date())]
    vol_thresh = raw_block["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
    marked = find_round_number_tests(raw_block, vol_thresh)
    events = marked[marked["test_dir"] != 0].copy()
    print(f"  n round-number-test events: {len(events):,}")
    if len(events) < 30:
        print("  too few events, skipping")
        return

    log_close = np.log(rth_full["close"])
    for h in FORWARD_HORIZONS_MIN:
        fwd = log_close.shift(-h) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        print(f"    horizon={h}m: n={len(signed):,}, mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}]")

    events_mae_mfe = compute_mae_mfe_continuation(rth_full, events).dropna(subset=["mfe_points", "mae_points"])
    mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
    ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")
    print(f"\n  MAE/MFE ({MAE_MFE_HORIZON_MIN}min, n={len(events_mae_mfe):,}): "
          f"MFE mean={mfe_mean:.3f}, MAE mean={mae_mean:.3f}, ratio={ratio:.3f}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = compute_vol_ratio(rth)

    run_block(rth, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END})")
    run_block(rth, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END})")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Second replication test on a level with a DIFFERENT kind of salience (psychological round")
    print("number vs. official session boundary). Both outcomes (continuation or no effect) informative")
    print("about the scope of the 'salience' account from v22.23 -- not a directional bet either way.")


if __name__ == "__main__":
    main()
