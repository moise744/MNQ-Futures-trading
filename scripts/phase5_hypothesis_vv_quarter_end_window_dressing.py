"""Phase 5 -- Hypothesis VV: Quarter-End Window-Dressing Effect.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_VV_PREREGISTRATION.md` -- construction, decision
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

MATERIALITY_FLOOR = 6.0  # 3 x the session-standard 2.0pt single-day floor
ALPHA = 0.05
WINDOW_DAYS = 3
QUARTER_END_MONTHS = {3, 6, 9, 12}


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)
    profile = profile.sort_values("date_only").reset_index(drop=True)
    dates = profile["date_only"].tolist()
    closes = profile["close"].to_numpy()
    months = np.array([d.month for d in dates])
    print(f"Total corrected trading days: {len(dates)}")

    # Quarter-end boundary: last trading day of a quarter-end month (3/6/9/12) before the month rolls over.
    boundary_idx = []
    for i in range(1, len(dates)):
        if months[i - 1] in QUARTER_END_MONTHS and months[i] != months[i - 1]:
            boundary_idx.append(i - 1)  # i-1 is the last trading day of the quarter
    print(f"Quarter-end boundaries found: {len(boundary_idx)}")

    events = []
    for last_day_idx in boundary_idx:
        window_start = last_day_idx - (WINDOW_DAYS - 1)
        pre_window = window_start - 1
        if pre_window < 0:
            continue
        event_return = closes[last_day_idx] - closes[pre_window]
        events.append({"quarter_end_date": dates[last_day_idx], "ret": event_return})

    ev = pd.DataFrame(events)
    print(f"Quarter-end occurrences (effective bets): {len(ev)}")

    res = block_bootstrap_mean(ev["ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA
    material = abs(res.point_estimate) > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS VV RESULT: Quarter-end window-dressing effect (last 3 trading days of quarter)")
    print("=" * 78)
    print(f"n={len(ev)}, mean={res.point_estimate:+.4f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_VV {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Regime breakdown (descriptive) ===")
    ev2 = ev.copy()
    ev2["year"] = pd.to_datetime(ev2["quarter_end_date"]).dt.year
    for yr in sorted(ev2["year"].unique()):
        sy = ev2[ev2["year"] == yr]
        if len(sy) < 3:
            continue
        res_y = block_bootstrap_mean(sy["ret"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.4f}, p={res_y.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_VV_quarter_end_window_dressing",
        description="Quarter-end window-dressing effect: cumulative return over the last 3 trading days of "
                    "each calendar quarter, two-sided (no sign presupposed) -- distinct from the already-"
                    "falsified turn-of-month candidate (contribution-flow mechanism vs institutional-"
                    "disclosure-deadline mechanism)",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "window_days": WINDOW_DAYS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["ret"].tolist(),
        return_series_horizon="3_trading_day_quarter_end_window",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
