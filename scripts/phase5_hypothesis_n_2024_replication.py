"""Phase 5 -- Hypothesis N, 2024 out-of-sample replication check for L=126.

Per PHASE5_HYPOTHESIS_N_PREREGISTRATION.md Section 7's
own pre-committed caveat: "any positive result must be treated as
provisional, specifically requiring 2024-validation-block confirmation
before being taken seriously." L=126 was the only lookback that met the
pre-registered decision rule on the 2020-2023 development block. This
script applies the IDENTICAL, already-fixed L=126 signal definition (no
new tuning, no threshold search) to the 2024 validation block only, per
RESEARCH_RULES.md 0.8's provision that 2024 is available for exactly this kind of
policy/parameter-selection confirmation step (2025 remains untouched).
"""
from __future__ import annotations

from datetime import date

from engine.corpus import load_continuous_front_month
from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_n_test import build_signal, count_sign_regimes, HORIZONS, BLOCK_SIZE, N_BOOTSTRAP, MATERIALITY_POINTS

L = 126


def main():
    print("Building daily bars: 2020-01-01 through 2024-12-31 (need 2020-2023 history "
          "for the 126-day lookback to be defined at the start of 2024)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    daily = minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    close = daily["close"]

    side_full = build_signal(close, L)
    side_2024 = side_full[(side_full.index >= "2024-01-01") & (side_full.index <= "2024-12-31")]
    print(f"  {len(side_2024)} signal-days in 2024, ~{count_sign_regimes(side_2024)} sign-regime changes")

    pool = compute_bar_markouts(side_2024.index, side_2024, close, HORIZONS)
    per_horizon = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        if len(values) < 10:
            per_horizon[label] = None
            print(f"  {label}: insufficient signals ({len(values)})")
            continue
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        per_horizon[label] = res
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.3f} "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}] p={res.p_value:.3f} sig={res.significant_at_05}")

    log_trial(
        hypothesis_id="H_N_long_horizon_momentum",
        description="Phase 5 Hypothesis N, L=126d: 2024 out-of-sample replication check "
                    "(identical signal definition, no new tuning, applied to 2024 validation block)",
        parameters={"L": L, "block_size": BLOCK_SIZE, "horizons": HORIZONS,
                    "n_sign_regimes": count_sign_regimes(side_2024)},
        fold_or_split="2024 validation block",
        phase="5",
        n_bets=count_sign_regimes(side_2024),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "20d"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl (2024 replication check).")

    sig_horizons = []
    for label, res in per_horizon.items():
        if res is None:
            continue
        correct_direction = res.point_estimate > 0
        material = abs(res.point_estimate) >= MATERIALITY_POINTS
        if res.significant_at_05 and correct_direction and material:
            sig_horizons.append(label)
    print(f"\nReplication outcome: qualifying horizons in 2024 = {sig_horizons} -> "
          f"{'REPLICATES' if len(sig_horizons) >= 2 else 'DOES NOT REPLICATE'}")


if __name__ == "__main__":
    main()
