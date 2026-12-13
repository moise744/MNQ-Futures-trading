"""Phase 5 -- Hypothesis WW: Does H_S's Own Edge Concentrate on Monday Signal Days?

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_WW_PREREGISTRATION.md` -- reuses H_S's own
fully-corrected 141-event sample exactly, split by signal-day weekday.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile, MATERIALITY_FLOOR, MIN_GAP

ALPHA = 0.05


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (H_S's own corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)

    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    closes = profile["close"].to_numpy()
    profile["fwd_ret_5d"] = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]

    raw_sample = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw_sample["row_idx"] = raw_sample["date_only"].map(idx_by_date)

    selected, last = [], -np.inf
    for _, row in raw_sample.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            selected.append(row)
            last = row["row_idx"]
    eff_sample = pd.DataFrame(selected).reset_index(drop=True)
    s = eff_sample.dropna(subset=["fwd_ret_5d"]).copy()
    print(f"H_S effective bets (fully corrected, reused exactly): {len(s)}")

    s["weekday"] = s["date_only"].apply(lambda d: d.weekday())
    monday = s[s["weekday"] == 0]
    non_monday = s[s["weekday"] != 0]
    print(f"Monday signal days: {len(monday)}   Non-Monday signal days: {len(non_monday)}")

    res_mon = block_bootstrap_mean(monday["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    res_non = block_bootstrap_mean(non_monday["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)

    print("\n" + "=" * 78)
    print("HYPOTHESIS WW RESULT: H_S edge, Monday signal days vs non-Monday")
    print("=" * 78)
    print(f"Monday:     n={res_mon.n_observations}, mean={res_mon.point_estimate:+.2f} pts, p={res_mon.p_value:.4f}, "
          f"CI=[{res_mon.ci_low:+.2f},{res_mon.ci_high:+.2f}]")
    print(f"Non-Monday: n={res_non.n_observations}, mean={res_non.point_estimate:+.2f} pts, p={res_non.p_value:.4f}, "
          f"CI=[{res_non.ci_low:+.2f},{res_non.ci_high:+.2f}]")

    mon_sig = res_mon.p_value < ALPHA and res_mon.point_estimate > 0
    mon_material = res_mon.point_estimate > MATERIALITY_FLOOR
    concentrates = mon_sig and mon_material and res_mon.point_estimate > res_non.point_estimate

    if concentrates:
        finding = "GENUINE CONCENTRATION ON MONDAY SIGNAL DAYS (Discovery-phase only, per this hypothesis's own multiple-testing caveat)"
    elif res_mon.point_estimate > res_non.point_estimate:
        finding = "Monday group larger but NOT independently significant/material -- NO CONFIRMED CONCENTRATION"
    else:
        finding = "NO CONCENTRATION -- Monday group not larger than non-Monday"
    print(f"\n=== FINDING: {finding} ===")

    print("\n=== Breakdown by weekday (fully descriptive) ===")
    for wd, name in {0: "Mon", 1: "Tue", 2: "Wed", 3: "Thu", 4: "Fri"}.items():
        sub = s[s["weekday"] == wd]
        if len(sub) < 5:
            print(f"  {name}: n={len(sub)} (too few to test)")
            continue
        res_wd = block_bootstrap_mean(sub["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {name}: n={len(sub)}, mean={res_wd.point_estimate:+.2f}, p={res_wd.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_WW_hs_monday_interaction",
        description="Does H_S's own Value-Area-breakdown-reversion edge concentrate on signal days that fall "
                    "on a Monday, given this session's independent finding of an RTH-specific Monday effect on "
                    "the same corpus -- explicitly disclosed multiple-testing caution (both patterns mined from "
                    "the same data this session), tested for Stage 2 operational value regardless",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(monday),
        sharpe_ratio=None,
        return_series=monday["fwd_ret_5d"].tolist(),
        return_series_horizon="5_day",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
