"""Phase 5 -- Hypothesis OO: Turn-of-Month Effect.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_OO_PREREGISTRATION.md` -- construction, decision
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

MATERIALITY_FLOOR = 8.0  # 4 x the session-standard 2.0pt single-day floor
ALPHA = 0.05
WINDOW_LEN = 4  # last trading day of month M + first 3 trading days of month M+1


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)
    profile = profile.sort_values("date_only").reset_index(drop=True)
    dates = profile["date_only"].tolist()
    closes = profile["close"].to_numpy()
    months = np.array([d.month for d in dates])
    print(f"Total corrected trading days: {len(dates)}")

    # Month-boundary indices: i is the first trading day of a new month (months[i] != months[i-1])
    boundary_idx = [i for i in range(1, len(dates)) if months[i] != months[i - 1]]
    print(f"Month boundaries found: {len(boundary_idx)}")

    events = []
    for i in boundary_idx:
        window_start = i - 1          # last trading day of month M
        window_end = i + (WINDOW_LEN - 2)  # i, i+1, i+2 = first 3 trading days of month M+1
        pre_window = window_start - 1  # close immediately before the window began
        if pre_window < 0 or window_end >= len(dates):
            continue
        cum_ret = closes[window_end] - closes[pre_window]
        events.append({"window_start_date": dates[window_start], "window_end_date": dates[window_end],
                        "ret": cum_ret})

    ev = pd.DataFrame(events)
    print(f"TOM occurrences (effective bets): {len(ev)}")

    res = block_bootstrap_mean(ev["ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS OO RESULT: Turn-of-month effect (last day of month + first 3 of next)")
    print("=" * 78)
    print(f"n={len(ev)}, mean={res.point_estimate:+.4f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_OO {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Descriptive: all-4-day-window baseline (non-overlapping, whole sample) ===")
    all_4day_rets = []
    for start in range(0, len(closes) - WINDOW_LEN, WINDOW_LEN):
        pre = start - 1
        end = start + WINDOW_LEN - 1
        if pre < 0:
            continue
        all_4day_rets.append(closes[end] - closes[pre])
    baseline_mean = float(np.mean(all_4day_rets))
    print(f"n={len(all_4day_rets)} non-overlapping 4-day windows, mean={baseline_mean:+.4f} pts "
          f"(baseline for comparison, not a formal test)")

    print("\n=== Regime breakdown (descriptive) ===")
    ev2 = ev.copy()
    ev2["year"] = pd.to_datetime(ev2["window_start_date"]).dt.year
    for yr in sorted(ev2["year"].unique()):
        sy = ev2[ev2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["ret"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.4f}, p={res_y.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_OO_turn_of_month_effect",
        description="Turn-of-month calendar effect (Ariel 1987): last trading day of month + first 3 trading "
                    "days of next month, tested for anomalously positive cumulative return vs a 4x-scaled "
                    "single-day materiality floor",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "window_len": WINDOW_LEN},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["ret"].tolist(),
        return_series_horizon="4_trading_day_tom_window",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
