"""Phase 5 — Hypothesis J test. Implements
`reports/PHASE5_HYPOTHESIS_J_PREREGISTRATION.md` EXACTLY as specified —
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

ENTROPY_WINDOW = 20
MOMENTUM_LOOKBACK = 5
BLOCK_SIZE = 20
HORIZONS = {"1d": 1, "5d": 5, "10d": 10, "20d": 20}
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000


def build_daily_bars() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    return minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()


def freedman_diaconis_bins(x: np.ndarray) -> int:
    q75, q25 = np.percentile(x, [75, 25])
    iqr = q75 - q25
    n = len(x)
    bin_width = 2 * iqr / (n ** (1 / 3))
    if bin_width <= 0:
        return 10  # degenerate fallback, not expected for real return data
    return max(2, int(np.ceil((x.max() - x.min()) / bin_width)))


def rolling_shannon_entropy(bin_labels: np.ndarray, k: int, window: int) -> np.ndarray:
    out = np.full(len(bin_labels), np.nan)
    for i in range(window - 1, len(bin_labels)):
        segment = bin_labels[i - window + 1: i + 1]
        counts = np.bincount(segment, minlength=k)
        probs = counts[counts > 0] / window
        out[i] = -np.sum(probs * np.log2(probs))
    return out


def main():
    print("Building daily bars from the 2020-2023 development block only...")
    daily = build_daily_bars()
    close = daily["close"]
    log_returns = np.log(close).diff().dropna()
    print(f"  {len(daily)} daily bars, {len(log_returns)} log returns")

    # Section 0: Freedman-Diaconis bin count + fixed quantile breakpoints, computed ONCE from the
    # full dev-block return distribution (not recomputed per rolling window -- see pre-registration).
    ret_arr = log_returns.to_numpy()
    k = freedman_diaconis_bins(ret_arr)
    quantile_edges = np.quantile(ret_arr, np.linspace(0, 1, k + 1))
    quantile_edges[0], quantile_edges[-1] = -np.inf, np.inf  # ensure all values are captured
    bin_labels = np.digitize(ret_arr, quantile_edges[1:-1])
    print(f"  Freedman-Diaconis bin count k={k} (computed once from the full 2020-2023 return distribution)")

    entropy = rolling_shannon_entropy(bin_labels, k, ENTROPY_WINDOW)
    entropy_series = pd.Series(entropy, index=log_returns.index)
    median_entropy = np.nanmedian(entropy)
    low_entropy = entropy_series < median_entropy
    print(f"  median rolling entropy = {median_entropy:.4f} bits (max possible = {np.log2(k):.4f} bits)")

    # Momentum leg: sign of trailing 5-day return, aligned to daily index.
    momentum_side = np.sign(close - close.shift(MOMENTUM_LOOKBACK))
    momentum_side = momentum_side.reindex(entropy_series.index)

    valid = momentum_side.notna() & entropy_series.notna() & (momentum_side != 0)
    momentum_side = momentum_side[valid]
    low_entropy = low_entropy[valid]

    conditioned_side = momentum_side.where(low_entropy, -momentum_side)
    reversion_side = -momentum_side

    print(f"  {len(momentum_side)} valid days after alignment "
          f"({int(low_entropy.sum())} low-entropy, {int((~low_entropy).sum())} high-entropy)")

    pool_conditioned = compute_bar_markouts(momentum_side.index, conditioned_side, close, HORIZONS)
    pool_momentum = compute_bar_markouts(momentum_side.index, momentum_side, close, HORIZONS)
    pool_reversion = compute_bar_markouts(momentum_side.index, reversion_side, close, HORIZONS)

    print("\n=== Conditioned strategy vs. always-momentum and always-reversion (paired per-day differences) ===")
    qualifying = []
    # Pair by position: compute_bar_markouts preserves input order (aligned to momentum_side.index).
    for label in HORIZONS:
        cond_arr = np.array(ordered_values_for_horizon(pool_conditioned, label))
        mom_arr = np.array(ordered_values_for_horizon(pool_momentum, label))
        rev_arr = np.array(ordered_values_for_horizon(pool_reversion, label))
        n = min(len(cond_arr), len(mom_arr), len(rev_arr))
        diff_vs_mom = (cond_arr[:n] - mom_arr[:n]).tolist()
        diff_vs_rev = (cond_arr[:n] - rev_arr[:n]).tolist()

        res_mom = block_bootstrap_mean(diff_vs_mom, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        res_rev = block_bootstrap_mean(diff_vs_rev, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: vs momentum: n={res_mom.n_observations} mean_diff={res_mom.point_estimate:+.3f} "
              f"p={res_mom.p_value:.3f} | vs reversion: mean_diff={res_rev.point_estimate:+.3f} p={res_rev.p_value:.3f}")

        beats_both = (res_mom.significant_at_05 and res_mom.point_estimate > 0
                      and res_rev.significant_at_05 and res_rev.point_estimate > 0)
        material = min(res_mom.point_estimate, res_rev.point_estimate) >= MATERIALITY_POINTS
        if beats_both and material:
            qualifying.append(label)

    log_trial(
        hypothesis_id="H_J_entropy_conditioned_momentum_reversion",
        description="Phase 5 Hypothesis J: entropy-conditioned momentum (low-entropy) vs. mean-reversion "
                     "(high-entropy), AFML Ch.18 candidates #50/#51",
        parameters={"entropy_window": ENTROPY_WINDOW, "momentum_lookback": MOMENTUM_LOOKBACK,
                    "bins_k": k, "block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(momentum_side),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool_conditioned, "10d"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_J_PREREGISTRATION.md Section 5) ===")
    supported = len(qualifying) >= 2
    print(f"  H_J: qualifying horizons = {qualifying} -> "
          f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
