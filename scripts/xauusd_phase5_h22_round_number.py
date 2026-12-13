"""XAU/USD Phase 5 -- Hypothesis H22 (round-number psychological level
reaction) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H22_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
ROUND_INCREMENT = 100.0
TOUCH_THRESHOLD = 0.50
AWAY_THRESHOLD = 5.00
PRIMARY_HORIZON = 15
SECONDARY_HORIZONS = [5, 30, 60]
WORST_CASE_INFLATION = 1.0


def find_touch_events(close: np.ndarray) -> np.ndarray:
    """Sequential state machine: fires a touch event at bar t when
    abs_dist[t] <= TOUCH_THRESHOLD and the max abs_dist since the last
    fired event was >= AWAY_THRESHOLD (price genuinely moved away from a
    round level before approaching one again). Returns an array of
    touch-event bar positions."""
    nearest_level = np.round(close / ROUND_INCREMENT) * ROUND_INCREMENT
    abs_dist = np.abs(close - nearest_level)

    n = len(close)
    touches = []
    since_last_max = 0.0
    for i in range(n):
        d = abs_dist[i]
        if d <= TOUCH_THRESHOLD and since_last_max >= AWAY_THRESHOLD:
            touches.append(i)
            since_last_max = 0.0
        else:
            if d > since_last_max:
                since_last_max = d
    return np.array(touches, dtype=int)


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df = df.set_index("timestamp")
    close = df["close"]
    close_arr = close.to_numpy()
    print(f"  {len(close_arr):,} bars loaded")

    print("Scanning for round-number touch events (sequential state machine)...")
    touch_positions = find_touch_events(close_arr)
    print(f"  {len(touch_positions):,} touch events found")

    approach_open = df["open"].to_numpy()
    nearest_level_at_touch = np.round(close_arr[touch_positions] / ROUND_INCREMENT) * ROUND_INCREMENT
    # approaching_side: +1 if price was below the level and rising into it (open < level), -1 if above and falling
    approaching_side = np.where(approach_open[touch_positions] < nearest_level_at_touch, 1, -1)

    touch_index = close.index[touch_positions]
    side_series = pd.Series(approaching_side, index=touch_index)
    # side for markout purposes: we want signed_reversal_return = -approaching_side * fwd_return,
    # which is exactly what compute_bar_markouts gives if we pass side = -approaching_side directly.
    markout_side = pd.Series(-approaching_side, index=touch_index).astype(int)

    horizons = {f"h{PRIMARY_HORIZON}": PRIMARY_HORIZON, **{f"h{h}": h for h in SECONDARY_HORIZONS}}
    markouts = compute_bar_markouts(touch_index, markout_side, close, horizons)

    print("\n" + "=" * 70)
    print("RESULTS -- all horizons (only the primary horizon determines the decision rule)")
    print("=" * 70)
    horizon_results = {}
    for label in horizons:
        vals = [m.results[label] for m in markouts if m.results[label] is not None]
        res = block_bootstrap_mean(vals, block_size=5, n_bootstrap=2000, seed=0)
        horizon_results[label] = (res, vals)
        marker = " <== PRIMARY (decision-determining)" if label == f"h{PRIMARY_HORIZON}" else ""
        print(f"  {label}: n={res.n_observations:6d}  mean={res.point_estimate:+.4f}  "
              f"CI=[{res.ci_low:+.4f}, {res.ci_high:+.4f}]  p={res.p_value:.4f}  "
              f"significant={res.significant_at_05}{marker}")
    print("  (positive mean = rejection/reversal confirmed; negative mean = magnet/breakthrough confirmed)")

    primary_result, primary_vals = horizon_results[f"h{PRIMARY_HORIZON}"]
    decision = "FALSIFIED"
    reason = f"primary-horizon p={primary_result.p_value:.4f} >= 0.05"

    if primary_result.significant_at_05:
        print("\n" + "=" * 70)
        print("COST-NET CHECK (primary horizon)")
        print("=" * 70)
        entry_spreads = df["spread"].to_numpy()[touch_positions]
        exit_positions = [p + PRIMARY_HORIZON for p in touch_positions if p + PRIMARY_HORIZON < len(df)]
        exit_spreads = df["spread"].to_numpy()[exit_positions]
        entry_spreads = entry_spreads[: len(exit_spreads)]
        best_case = np.array([round_trip_spread_cost_points(e, x) for e, x in zip(entry_spreads, exit_spreads)])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  n={len(best_case):,}  mean worst-case round-trip cost={mean_cost:.4f}")
        print(f"  Primary-horizon mean: {primary_result.point_estimate:+.4f}")
        print(f"  Exceeds cost? {primary_result.point_estimate > mean_cost}")

        if primary_result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"p={primary_result.p_value:.4f}, mean {primary_result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={primary_result.p_value:.4f}, mean {primary_result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H22_round_number_reaction",
        description="Round-$100-level touch reaction: rejection (positive) vs magnet/breakthrough (negative), 15min primary horizon, sign not presupposed",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "round_increment": ROUND_INCREMENT,
                     "touch_threshold": TOUCH_THRESHOLD, "away_threshold": AWAY_THRESHOLD, "primary_horizon": PRIMARY_HORIZON},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=primary_result.n_observations,
        sharpe_ratio=None,
        return_series=primary_vals,  # already the properly SIGNED strategy return (signed_reversal_return)
        return_series_horizon=f"h{PRIMARY_HORIZON}",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
