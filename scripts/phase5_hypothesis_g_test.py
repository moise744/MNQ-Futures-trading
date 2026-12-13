"""Phase 5 — Hypothesis G test. Implements
`reports/PHASE5_HYPOTHESIS_G_PREREGISTRATION.md` EXACTLY as specified —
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

BLOCK_SIZE = 30
HORIZONS = {"5m": 5, "15m": 15, "30m": 30, "60m": 60}
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close = df["close"]
    log_returns = np.log(close).diff().dropna()
    print(f"  {len(close):,} bars, {len(log_returns):,} 1-minute log returns")

    threshold = float(log_returns.std() * 2)
    print(f"  CUSUM threshold (2 std of 2020-2023 1-minute log returns, this window only): {threshold:.6f}")

    events = cusum_filter_with_direction(log_returns, threshold)
    print(f"  {len(events)} CUSUM shock events detected")

    signal_idx = pd.DatetimeIndex([ts for ts, _ in events])
    side = pd.Series([-d for _, d in events], index=signal_idx)  # REVERSAL: opposite of trigger direction

    pool = compute_bar_markouts(signal_idx, side, close, HORIZONS)
    print(f"  {len(pool)} markouts computed")

    close_arr = close.to_numpy()
    baseline_by_horizon = {label: float(np.mean(close_arr[h:] - close_arr[:-h])) for label, h in HORIZONS.items()}

    print("\n=== Post-shock reversal arm vs. unconditional baseline ===")
    results = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        results[label] = res
        base = baseline_by_horizon[label]
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.4f} "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}] p={res.p_value:.3f} "
              f"baseline={base:+.4f} excess={res.point_estimate-base:+.4f}")

    log_trial(
        hypothesis_id="H_G_intraday_post_shock_reversal",
        description="Phase 5 Hypothesis G: intraday reversal after a 1-minute CUSUM-detected shock "
                     "(candidate #147, transient liquidity-provision impact reversion)",
        parameters={"cusum_threshold": threshold, "block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "30m"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_G_PREREGISTRATION.md Section 5) ===")
    qualifying = []
    for label in HORIZONS:
        res = results[label]
        excess = res.point_estimate - baseline_by_horizon[label]
        if res.significant_at_05 and res.point_estimate > 0 and excess >= MATERIALITY_POINTS:
            qualifying.append(label)
    supported = len(qualifying) >= 2
    print(f"  H_G: qualifying horizons = {qualifying} -> "
          f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
