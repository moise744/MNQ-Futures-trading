"""Phase 5 -- Hypothesis PP: Monday (Weekend) Effect.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_PP_PREREGISTRATION.md` -- construction, decision
rule, and sample fixed before this script was run.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
WEEKDAY_NAMES = {0: "Mon", 1: "Tue", 2: "Wed", 3: "Thu", 4: "Fri"}


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)
    profile = profile.sort_values("date_only").reset_index(drop=True)
    profile["ret"] = profile["close"].diff()
    profile["weekday"] = profile["date_only"].apply(lambda d: d.weekday())
    profile = profile.dropna(subset=["ret"])
    print(f"Total corrected trading days with a valid daily return: {len(profile)}")

    monday = profile[profile["weekday"] == 0]
    print(f"Monday trading days (effective bets): {len(monday)}")

    res = block_bootstrap_mean(monday["ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate < 0
    material = res.point_estimate < -MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS PP RESULT: Monday (weekend) effect")
    print("=" * 78)
    print(f"n={len(monday)}, mean={res.point_estimate:+.4f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_PP {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Descriptive: other weekdays, for context only ===")
    for wd in [1, 2, 3, 4]:
        sub = profile[profile["weekday"] == wd]
        if len(sub) == 0:
            continue
        res_wd = block_bootstrap_mean(sub["ret"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {WEEKDAY_NAMES[wd]}: n={len(sub)}, mean={res_wd.point_estimate:+.4f}, p={res_wd.p_value:.4f}")

    print("\n=== Regime breakdown, Monday only (descriptive) ===")
    monday2 = monday.copy()
    monday2["year"] = pd.to_datetime(monday2["date_only"]).dt.year
    for yr in sorted(monday2["year"].unique()):
        sy = monday2[monday2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["ret"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.4f}, p={res_y.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_PP_monday_weekend_effect",
        description="Classic Monday/weekend effect (French 1980): Monday's own mean daily return tested against "
                    "the literature's claimed negative direction, using the corrected trading-day sequence's own "
                    "Sunday-evening-folded-into-Monday convention",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "direction": "negative"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(monday),
        sharpe_ratio=None,
        return_series=monday["ret"].tolist(),
        return_series_horizon="1_trading_day",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
