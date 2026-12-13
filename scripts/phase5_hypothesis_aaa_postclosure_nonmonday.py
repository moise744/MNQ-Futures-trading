"""Phase 5 -- Hypothesis AAA: Is the Monday Effect About Weekends, or Any
Multi-Day Closure?

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_AAA_PREREGISTRATION.md` -- tests non-Monday
trading days that are the first RTH session after a 2+ calendar-day
market closure.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

RTH_START = time(9, 30)
RTH_END = time(16, 0)
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
MIN_GAP_DAYS = 2


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation combined)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    m = build_corrected_trading_date(minute)

    trading_dates = sorted(m["trading_date"].unique())
    gap_days = {trading_dates[i]: (trading_dates[i] - trading_dates[i - 1]).days
                for i in range(1, len(trading_dates))}

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    events = []
    skipped_monday = 0
    for d, day_bars in sorted(rth_by_date.items()):
        gap = gap_days.get(d, 0)
        if gap < MIN_GAP_DAYS or len(day_bars) < 30:
            continue
        if d.weekday() == 0:
            skipped_monday += 1
            continue
        rth_open = day_bars["open"].iloc[0]
        rth_close = day_bars["close"].iloc[-1]
        events.append({"date": d, "gap_days": gap, "rth_component": rth_close - rth_open})

    ev = pd.DataFrame(events)
    print(f"Non-Monday, post-2+-day-closure trading days: {len(ev)} (Mondays excluded: {skipped_monday})")
    print(f"Gap-days distribution: {ev['gap_days'].value_counts().to_dict()}")

    res = block_bootstrap_mean(ev["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS AAA RESULT: non-Monday post-closure RTH effect")
    print("=" * 78)
    print(f"n={len(ev)}, mean={res.point_estimate:+.4f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_AAA {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Reference: Monday's own RTH effect (from Hypothesis UU/XX context) ===")
    print("Monday RTH component: n=254-256, mean~+24 to +26pt, p~0.005-0.007")

    trial = log_trial(
        hypothesis_id="H_AAA_postclosure_nonmonday_rth",
        description="Non-Monday trading days that are the first RTH session after a 2+ calendar-day market "
                    "closure (e.g. Tuesday after a Monday holiday) -- tests whether the Monday-RTH effect is "
                    "weekend/day-of-week-specific or a general post-closure-reopening phenomenon",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "min_gap_days": MIN_GAP_DAYS},
        fold_or_split="2020-2024 combined (dev+validation)",
        phase="6",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["rth_component"].tolist(),
        return_series_horizon="postclosure_rth_component",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
