"""Phase 5 — Hypothesis N test. Implements
`reports/PHASE5_HYPOTHESIS_N_PREREGISTRATION.md` EXACTLY as specified --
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

LOOKBACKS = [63, 126, 252]     # trading days (~3, 6, 12 months)
BLOCK_SIZE = 63                 # bootstrap block size, trading days
HORIZONS = {"5d": 5, "20d": 20, "60d": 60}
MATERIALITY_POINTS = 2.0        # minimum economically-material mean markout, MNQ points
N_BOOTSTRAP = 5000


def build_daily_bars() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    return daily


def build_signal(close: pd.Series, L: int) -> pd.Series:
    trailing_return = close.shift(1) / close.shift(1 + L) - 1.0
    side = pd.Series(0, index=close.index, dtype=int)
    side[trailing_return > 0] = 1
    side[trailing_return < 0] = -1
    side = side[trailing_return.notna() & (side != 0)]
    return side


def count_sign_regimes(side: pd.Series) -> int:
    """Honest 'bets, not bars' diagnostic (RESEARCH_RULES.md 0.5): number of contiguous
    same-sign stretches, i.e. how many times the signal actually flipped."""
    if len(side) == 0:
        return 0
    changes = (side != side.shift(1)).sum()
    return int(changes)


def evaluate_lookback(L: int, side: pd.Series, close: pd.Series) -> dict:
    pool = compute_bar_markouts(side.index, side, close, HORIZONS)
    per_horizon = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        if len(values) < 10:
            per_horizon[label] = None
            continue
        result = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        per_horizon[label] = result
    return {
        "L": L,
        "n_signals": len(pool),
        "n_sign_regimes": count_sign_regimes(side),
        "per_horizon": per_horizon,
        "return_series_20d": ordered_values_for_horizon(pool, "20d"),
    }


def main():
    print("Building daily bars from the 2020-2023 development block only...")
    daily = build_daily_bars()
    print(f"  {len(daily)} daily bars")
    close = daily["close"]

    results = {}
    for L in LOOKBACKS:
        side = build_signal(close, L)
        r = evaluate_lookback(L, side, close)
        results[L] = r
        print(f"\n=== L={L} trading days ({r['n_signals']} signal-days, "
              f"~{r['n_sign_regimes']} sign-regime changes) ===")
        for label, res in r["per_horizon"].items():
            if res is None:
                print(f"  {label}: insufficient signals")
                continue
            print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.3f} "
                  f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}] p={res.p_value:.3f} "
                  f"sig={res.significant_at_05}")

    # Log all three lookbacks to the variant budget, regardless of outcome.
    for L, r in results.items():
        log_trial(
            hypothesis_id="H_N_long_horizon_momentum",
            description=f"Phase 5 Hypothesis N, L={L}d: sign-based trailing-return continuation "
                        f"({L}-trading-day lookback)",
            parameters={"L": L, "block_size": BLOCK_SIZE, "horizons": HORIZONS,
                        "n_sign_regimes": r["n_sign_regimes"]},
            fold_or_split="2020-2023 development block",
            phase="5",
            n_bets=r["n_sign_regimes"],
            sharpe_ratio=None,
            return_series=r["return_series_20d"],
        )
    print("\n3 trials logged to reports/variant_budget_log.jsonl (L=63, L=126, L=252).")

    # Apply the pre-registered decision rule.
    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_N_PREREGISTRATION.md Section 6) ===")
    any_supported = False
    for L in LOOKBACKS:
        sig_horizons = []
        for label, res in results[L]["per_horizon"].items():
            if res is None:
                continue
            correct_direction = res.point_estimate > 0  # side is defined so continuation implies positive markout
            material = abs(res.point_estimate) >= MATERIALITY_POINTS
            if res.significant_at_05 and correct_direction and material:
                sig_horizons.append(label)
        supported = len(sig_horizons) >= 2
        any_supported = any_supported or supported
        print(f"  L={L}: qualifying horizons = {sig_horizons} -> "
              f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")

    print(f"\nOverall: {'AT LEAST ONE LOOKBACK SUPPORTED' if any_supported else 'ALL LOOKBACKS FALSIFIED'}")


if __name__ == "__main__":
    main()
