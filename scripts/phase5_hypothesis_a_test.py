"""Phase 5 — Hypothesis A test. Implements
`reports/PHASE5_HYPOTHESIS_A_PREREGISTRATION.md` EXACTLY as specified —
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

N = 20                       # breakout lookback, trading days
BLOCK_SIZE = 10               # bootstrap block size, trading days
HORIZONS = {"1d": 1, "5d": 5, "10d": 10, "20d": 20}
MATERIALITY_POINTS = 2.0      # minimum economically-material mean markout, MNQ points
N_BOOTSTRAP = 5000


def build_daily_bars() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    return daily


def build_signals(daily: pd.DataFrame) -> pd.DataFrame:
    close = daily["close"]
    rng = daily["high"] - daily["low"]
    rolling_max = close.shift(1).rolling(N).max()
    rolling_min = close.shift(1).rolling(N).min()
    breakout_long = close > rolling_max
    breakout_short = close < rolling_min
    expansion = rng.shift(1) > rng.shift(2)
    contraction = rng.shift(1) < rng.shift(2)

    out = pd.DataFrame(index=daily.index)
    out["side"] = 0
    out.loc[breakout_long, "side"] = 1
    out.loc[breakout_short, "side"] = -1
    out["is_breakout"] = out["side"] != 0
    out["expansion"] = expansion
    out["contraction"] = contraction
    return out.dropna()


def evaluate_arm(name: str, signal_index: pd.DatetimeIndex, side: pd.Series, close: pd.Series) -> dict:
    pool = compute_bar_markouts(signal_index, side, close, HORIZONS)
    per_horizon = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        if len(values) < 10:
            per_horizon[label] = None
            continue
        result = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        per_horizon[label] = result
    return {"name": name, "n_signals": len(pool), "per_horizon": per_horizon,
            "return_series_10d": ordered_values_for_horizon(pool, "10d")}


def main():
    print("Building daily bars from the 2020-2023 development block only...")
    daily = build_daily_bars()
    print(f"  {len(daily)} daily bars")

    sig = build_signals(daily)
    close = daily["close"]

    arms = {
        "baseline": sig[sig["is_breakout"]],
        "expansion": sig[sig["is_breakout"] & sig["expansion"]],
        "contraction": sig[sig["is_breakout"] & sig["contraction"]],
    }

    results = {}
    for name, arm_df in arms.items():
        r = evaluate_arm(name, arm_df.index, arm_df["side"], close)
        results[name] = r
        print(f"\n=== {name} ({r['n_signals']} signals) ===")
        for label, res in r["per_horizon"].items():
            if res is None:
                print(f"  {label}: insufficient signals")
                continue
            print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.3f} "
                  f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}] p={res.p_value:.3f} "
                  f"sig={res.significant_at_05}")

    # Log all three arms to the variant budget, regardless of outcome.
    for name, r in results.items():
        log_trial(
            hypothesis_id="H_A_range_expansion_vs_contraction",
            description=f"Phase 5 Hypothesis A, arm={name}: N=20-day close breakout"
                        + ({"baseline": "", "expansion": " + range-expansion filter",
                            "contraction": " + range-contraction filter"}[name]),
            parameters={"N": N, "block_size": BLOCK_SIZE, "horizons": HORIZONS, "arm": name},
            fold_or_split="2020-2023 development block",
            phase="5",
            n_bets=r["n_signals"],
            sharpe_ratio=None,
            return_series=r["return_series_10d"],
        )
    print("\n3 trials logged to reports/variant_budget_log.jsonl (baseline, expansion, contraction).")

    # Apply the pre-registered decision rule.
    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_A_PREREGISTRATION.md Section 6) ===")
    for name in ("expansion", "contraction"):
        sig_horizons = []
        for label, res in results[name]["per_horizon"].items():
            if res is None:
                continue
            baseline_res = results["baseline"]["per_horizon"][label]
            beats_baseline = baseline_res is not None and res.point_estimate > baseline_res.point_estimate
            material = abs(res.point_estimate) >= MATERIALITY_POINTS
            correct_direction = res.point_estimate > 0
            if res.significant_at_05 and correct_direction and beats_baseline and material:
                sig_horizons.append(label)
        supported = len(sig_horizons) >= 2
        print(f"  H_{name}: qualifying horizons = {sig_horizons} -> "
              f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
