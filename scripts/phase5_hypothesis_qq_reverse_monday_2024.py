"""Phase 5 -- Hypothesis QQ: Reverse Monday Effect, 2024 Validation Block.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_QQ_PREREGISTRATION.md` -- tests the positive-
Monday pattern observed in Hypothesis PP's 2020-2023 development-block data,
genuinely out-of-sample on the untouched 2024 validation block.
"""
from __future__ import annotations

from datetime import date

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def main():
    print("Loading MNQ 1-minute continuous front-month, 2024 validation block ONLY...")
    minute = load_continuous_front_month(start=date(2024, 1, 1), end=date(2024, 12, 31))
    profile = build_fully_corrected_profile(minute)
    profile = profile.sort_values("date_only").reset_index(drop=True)
    profile["ret"] = profile["close"].diff()
    profile["weekday"] = profile["date_only"].apply(lambda d: d.weekday())
    profile = profile.dropna(subset=["ret"])
    print(f"Total corrected 2024 trading days with a valid daily return: {len(profile)}")

    monday = profile[profile["weekday"] == 0]
    print(f"2024 Monday trading days (effective bets): {len(monday)}")

    res = block_bootstrap_mean(monday["ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS QQ RESULT: reverse Monday effect, 2024 validation block")
    print("=" * 78)
    print(f"n={len(monday)}, mean={res.point_estimate:+.4f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_QQ {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Comparison to PP (2020-2023 development block) ===")
    print(f"{'':<30}{'n':>6}{'mean':>10}{'p':>10}")
    print(f"{'PP (2020-2023 dev)':<30}{205:>6}{29.37:>10.2f}{0.0264:>10.4f}")
    print(f"{'QQ (2024 validation)':<30}{len(monday):>6}{res.point_estimate:>10.2f}{res.p_value:>10.4f}")

    print("\n=== Descriptive: other 2024 weekdays, for context ===")
    weekday_names = {1: "Tue", 2: "Wed", 3: "Thu", 4: "Fri"}
    for wd, name in weekday_names.items():
        sub = profile[profile["weekday"] == wd]
        if len(sub) == 0:
            continue
        res_wd = block_bootstrap_mean(sub["ret"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {name}: n={len(sub)}, mean={res_wd.point_estimate:+.4f}, p={res_wd.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_QQ_reverse_monday_effect_2024_validation",
        description="Reverse Monday effect (positive Monday drift), a Discovery-phase observation from "
                    "Hypothesis PP's 2020-2023 data, tested fresh and independently on the untouched 2024 "
                    "validation block -- following the Hypothesis T precedent for avoiding cherry-picking risk",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "direction": "positive"},
        fold_or_split="2024 validation block",
        phase="5",
        n_bets=len(monday),
        sharpe_ratio=None,
        return_series=monday["ret"].tolist(),
        return_series_horizon="1_trading_day",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
