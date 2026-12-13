"""Phase 5 -- Hypothesis DDD: Does Tuesday Reverse or Continue Monday's RTH Move?

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_DDD_PREREGISTRATION.md`.
"""
from __future__ import annotations

from datetime import date, time

import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

RTH_START = time(9, 30)
RTH_END = time(16, 0)
ALPHA = 0.05


def rth_component_by_date(rth_by_date, d):
    day_bars = rth_by_date.get(d)
    if day_bars is None or len(day_bars) < 30:
        return None
    return day_bars["close"].iloc[-1] - day_bars["open"].iloc[0]


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation combined)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    m = build_corrected_trading_date(minute)

    trading_dates = sorted(m["trading_date"].unique())
    idx_by_date = {d: i for i, d in enumerate(trading_dates)}

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    pairs = []
    for d in trading_dates:
        if d.weekday() != 0:
            continue
        i = idx_by_date[d]
        if i + 1 >= len(trading_dates):
            continue
        next_d = trading_dates[i + 1]
        if next_d.weekday() != 1:  # must actually be a Tuesday (handles rare edge cases)
            continue
        mon_rth = rth_component_by_date(rth_by_date, d)
        tue_rth = rth_component_by_date(rth_by_date, next_d)
        if mon_rth is None or tue_rth is None:
            continue
        pairs.append({"monday": d, "tuesday": next_d, "monday_rth": mon_rth, "tuesday_rth": tue_rth})

    ev = pd.DataFrame(pairs)
    print(f"Monday-Tuesday pairs: {len(ev)}")

    res = block_bootstrap_correlation(ev["monday_rth"].tolist(), ev["tuesday_rth"].tolist(),
                                       block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA

    print("\n" + "=" * 78)
    print("HYPOTHESIS DDD RESULT: correlation(Monday RTH, Tuesday RTH)")
    print("=" * 78)
    print(f"n={res.n_observations}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    if significant:
        story = "CONTINUATION" if res.point_estimate > 0 else "REVERSION"
        print(f"=== DECISION: SUPPORTED -- direction: {story} ===")
    else:
        print("=== DECISION: FALSIFIED (not significant) ===")

    trial = log_trial(
        hypothesis_id="H_DDD_monday_tuesday_followthrough",
        description="Correlation between Monday's own RTH component and the immediately following Tuesday's "
                    "RTH component -- undirected, tests whether Monday's move reverses or continues into "
                    "Tuesday",
        parameters={"alpha": ALPHA},
        fold_or_split="2020-2024 combined (dev+validation)",
        phase="6",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["tuesday_rth"].tolist(),
        return_series_horizon="tuesday_rth_component",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
