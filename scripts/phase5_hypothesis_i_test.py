"""Phase 5 — Hypothesis I test. Implements
`reports/PHASE5_HYPOTHESIS_I_PREREGISTRATION.md` EXACTLY as specified —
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
from engine.variant_budget import log_trial

N = 10
COUNT_THRESHOLD = 3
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
    print(f"  {len(daily)} daily bars")

    rng_ = daily["high"] - daily["low"]
    upper_wick = daily["high"] - daily[["open", "close"]].max(axis=1)
    lower_wick = daily[["open", "close"]].min(axis=1) - daily["low"]

    bull_tail = (lower_wick >= 0.5 * rng_) & (lower_wick > upper_wick)
    bear_tail = (upper_wick >= 0.5 * rng_) & (upper_wick > lower_wick)
    print(f"  {int(bull_tail.sum())} bull-tail bars, {int(bear_tail.sum())} bear-tail bars "
          f"(of {len(daily)} total days)")

    bull_count = bull_tail.rolling(N).sum()
    bear_count = bear_tail.rolling(N).sum()

    long_signal = (bull_count >= COUNT_THRESHOLD) & (bull_count > bear_count)
    short_signal = (bear_count >= COUNT_THRESHOLD) & (bear_count > bull_count)

    side = pd.Series(0, index=daily.index)
    side.loc[long_signal] = 1
    side.loc[short_signal] = -1
    signal_idx = daily.index[side != 0]
    signal_side = side.loc[signal_idx]
    print(f"  {len(signal_idx)} signals ({int((signal_side==1).sum())} long, {int((signal_side==-1).sum())} short)")

    pool = compute_bar_markouts(signal_idx, signal_side, close, HORIZONS)
    print(f"  {len(pool)} markouts computed")

    close_arr = close.to_numpy()
    baseline_by_horizon = {label: float(np.mean(close_arr[h:] - close_arr[:-h])) for label, h in HORIZONS.items()}

    print("\n=== Rejection-tail-majority arm vs. unconditional baseline ===")
    results = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        results[label] = res
        base = baseline_by_horizon[label]
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.3f} "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}] p={res.p_value:.3f} "
              f"baseline={base:+.3f} excess={res.point_estimate-base:+.3f}")

    log_trial(
        hypothesis_id="H_I_rejection_tail_majority",
        description="Phase 5 Hypothesis I: rejection-tail-bar majority continuation (Entry #36, Big Tail Bars)",
        parameters={"N": N, "count_threshold": COUNT_THRESHOLD, "block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "10d"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_I_PREREGISTRATION.md Section 5) ===")
    qualifying = []
    for label in HORIZONS:
        res = results[label]
        excess = res.point_estimate - baseline_by_horizon[label]
        if res.significant_at_05 and res.point_estimate > 0 and excess >= MATERIALITY_POINTS:
            qualifying.append(label)
    supported = len(qualifying) >= 2
    print(f"  H_I: qualifying horizons = {qualifying} -> "
          f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
