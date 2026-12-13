"""Phase 5 — Hypothesis D test. Implements
`reports/PHASE5_HYPOTHESIS_D_PREREGISTRATION.md` EXACTLY as specified —
every definition, threshold, and decision rule was fixed before this script
was written or run. Do not adjust anything here based on the results it
produces; a change after seeing output requires a new, separately logged
trial per the pre-registration's own terms.

2020-2023 development block ONLY. 2024/2025 are not touched. Baseline is
REUSED from Hypothesis A's already-computed, already-logged results (same
underlying breakout construction), not recomputed here.
"""
from __future__ import annotations

from datetime import date

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.adx import adx
from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.variant_budget import log_trial

N = 20
BLOCK_SIZE = 10
HORIZONS = {"1d": 1, "5d": 5, "10d": 10, "20d": 20}
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000
ADX_PERIOD = 15
ADX_THRESHOLD = 20.0

# Hypothesis A's already-logged, unfiltered baseline arm (PHASE5_HYPOTHESIS_A_RESULTS.md Section 2) --
# same N=20 close breakout, no filter. Reused deliberately per the pre-registration, not recomputed.
BASELINE_A = {"1d": -6.591, "5d": -6.096, "10d": +16.511, "20d": -31.585}


def build_daily_bars() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    return minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()


def main():
    print("Building daily bars from the 2020-2023 development block only...")
    daily = build_daily_bars()
    close = daily["close"]
    print(f"  {len(daily)} daily bars")

    rolling_max = close.shift(1).rolling(N).max()
    rolling_min = close.shift(1).rolling(N).min()
    breakout_long = close > rolling_max
    breakout_short = close < rolling_min

    adx_series = adx(daily["high"], daily["low"], daily["close"], period=ADX_PERIOD)
    adx_prev = adx_series.shift(1)  # ADX(t-1): knowable before day t's breakout closes, no lookahead
    low_adx = adx_prev < ADX_THRESHOLD

    side = pd.Series(0, index=daily.index)
    side.loc[breakout_long] = 1
    side.loc[breakout_short] = -1
    is_breakout = side != 0

    filtered = daily.index[is_breakout & low_adx]
    filtered_side = side.loc[filtered]
    print(f"  {is_breakout.sum()} total breakout signals; {len(filtered)} pass the ADX(15)<{ADX_THRESHOLD} filter "
          f"({len(filtered)/is_breakout.sum():.1%} of all breakouts)")

    pool = compute_bar_markouts(filtered, filtered_side, close, HORIZONS)
    print(f"  {len(pool)} markouts computed")

    print("\n=== ADX-filtered breakout arm vs. Hypothesis A's already-logged unfiltered baseline ===")
    results = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        results[label] = res
        base = BASELINE_A[label]
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.3f} "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}] p={res.p_value:.3f} "
              f"baseline={base:+.3f} excess={res.point_estimate-base:+.3f}")

    log_trial(
        hypothesis_id="H_D_low_adx_breakout",
        description="Phase 5 Hypothesis D: N=20-day close breakout filtered to ADX(15)<20 at signal-1 "
                     "(low-ADX/non-trending precondition)",
        parameters={"N": N, "adx_period": ADX_PERIOD, "adx_threshold": ADX_THRESHOLD,
                    "block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "10d"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_D_PREREGISTRATION.md Section 5) ===")
    qualifying = []
    for label in HORIZONS:
        res = results[label]
        excess = res.point_estimate - BASELINE_A[label]
        if res.significant_at_05 and res.point_estimate > 0 and excess >= MATERIALITY_POINTS:
            qualifying.append(label)
    supported = len(qualifying) >= 2
    print(f"  H_D: qualifying horizons = {qualifying} -> "
          f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
