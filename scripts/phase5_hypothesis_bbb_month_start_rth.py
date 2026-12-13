"""Phase 5 -- Hypothesis BBB: RTH-Decomposed First-Trading-Day-of-Month Effect.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_BBB_PREREGISTRATION.md` -- re-applies the
RTH-decomposition methodology that revealed the Monday effect to OO's own
turn-of-month candidate, isolating just the first trading day of each
month's own RTH component.
"""
from __future__ import annotations

from datetime import date, time

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

RTH_START = time(9, 30)
RTH_END = time(16, 0)
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation combined)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    m = build_corrected_trading_date(minute)

    trading_dates = sorted(m["trading_date"].unique())
    months = [d.month for d in trading_dates]

    first_of_month = [trading_dates[i] for i in range(len(trading_dates))
                       if i == 0 or months[i] != months[i - 1]]
    print(f"First-trading-day-of-month events: {len(first_of_month)}")

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    events = []
    for d in first_of_month:
        day_bars = rth_by_date.get(d)
        if day_bars is None or len(day_bars) < 30:
            continue
        rth_open = day_bars["open"].iloc[0]
        rth_close = day_bars["close"].iloc[-1]
        events.append({"date": d, "rth_component": rth_close - rth_open})

    ev = pd.DataFrame(events)
    print(f"Effective bets (valid RTH session): {len(ev)}")

    res = block_bootstrap_mean(ev["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS BBB RESULT: first-trading-day-of-month RTH effect")
    print("=" * 78)
    print(f"n={len(ev)}, mean={res.point_estimate:+.4f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_BBB {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Regime breakdown (descriptive) ===")
    ev2 = ev.copy()
    ev2["year"] = pd.to_datetime(ev2["date"]).dt.year
    for yr in sorted(ev2["year"].unique()):
        sy = ev2[ev2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["rth_component"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.4f}, p={res_y.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_BBB_month_start_rth_effect",
        description="RTH component (open-to-close) of the first trading day of each calendar month -- "
                    "re-applies the RTH-decomposition methodology that revealed the Monday effect to OO's own "
                    "already-closed turn-of-month candidate, isolating just the single first-day RTH session",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA},
        fold_or_split="2020-2024 combined (dev+validation)",
        phase="5",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["rth_component"].tolist(),
        return_series_horizon="month_start_rth_component",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
