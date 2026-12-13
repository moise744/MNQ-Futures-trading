"""Phase 5 — Hypothesis B test. Implements
`reports/PHASE5_HYPOTHESIS_B_PREREGISTRATION.md` EXACTLY as specified —
every definition, threshold, and decision rule was fixed before this script
was written or run. Do not adjust anything here based on the results it
produces; a change after seeing output requires a new, separately logged
trial per the pre-registration's own terms.

2020-2023 development block ONLY. 2024/2025 are not touched.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.features.structural_breaks import cusum_filter_with_direction
from engine.variant_budget import log_trial

BLOCK_SIZE = 10
HORIZONS = {"1d": 1, "5d": 5, "10d": 10, "20d": 20}
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000


def build_daily_bars() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    return minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()


def main():
    print("Building daily bars from the 2020-2023 development block only...")
    daily = build_daily_bars()
    close = daily["close"]
    log_returns = np.log(close).diff().dropna()
    print(f"  {len(daily)} daily bars, {len(log_returns)} log returns")

    threshold = float(log_returns.std() * 2)
    print(f"  CUSUM threshold (2 std of 2020-2023 daily log returns, computed from this window only): "
          f"{threshold:.5f}")

    events = cusum_filter_with_direction(log_returns, threshold)
    print(f"  {len(events)} CUSUM events detected")

    signal_idx = pd.DatetimeIndex([ts for ts, _ in events])
    side = pd.Series([d for _, d in events], index=signal_idx)

    pool = compute_bar_markouts(signal_idx, side, close, HORIZONS)
    print(f"  {len(pool)} markouts computed")

    # Unconditional baseline: mean forward return at each horizon across
    # EVERY day in the window (constant long exposure), per the pre-
    # registration's Section 3.
    close_arr = close.to_numpy()
    baseline_by_horizon = {}
    for label, h in HORIZONS.items():
        diffs = close_arr[h:] - close_arr[:-h]
        baseline_by_horizon[label] = float(np.mean(diffs))

    print("\n=== CUSUM continuation arm vs. unconditional baseline ===")
    results = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        results[label] = res
        base = baseline_by_horizon[label]
        print(f"  {label}: n={res.n_observations} cusum_mean={res.point_estimate:+.3f} "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}] p={res.p_value:.3f} "
              f"baseline_drift={base:+.3f} excess={res.point_estimate-base:+.3f}")

    log_trial(
        hypothesis_id="H_B_structural_break_continuation",
        description="Phase 5 Hypothesis B: CUSUM-triggered continuation (slow regime recognizer)",
        parameters={"cusum_threshold": threshold, "block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "10d"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_B_PREREGISTRATION.md Section 6) ===")
    qualifying = []
    for label in HORIZONS:
        res = results[label]
        excess = res.point_estimate - baseline_by_horizon[label]
        correct_direction = res.point_estimate > 0
        beats_baseline_materially = excess >= MATERIALITY_POINTS
        if res.significant_at_05 and correct_direction and beats_baseline_materially:
            qualifying.append(label)
    supported = len(qualifying) >= 2
    print(f"  H_B: qualifying horizons = {qualifying} -> "
          f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
