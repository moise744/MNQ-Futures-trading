"""Phase 5 -- Hypothesis EEE: Does Friday's RTH Move Predict the Following Monday's?

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_EEE_PREREGISTRATION.md`.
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
        if d.weekday() != 4:  # Friday
            continue
        i = idx_by_date[d]
        if i + 1 >= len(trading_dates):
            continue
        next_d = trading_dates[i + 1]
        if next_d.weekday() != 0:  # must actually be a Monday
            continue
        fri_rth = rth_component_by_date(rth_by_date, d)
        mon_rth = rth_component_by_date(rth_by_date, next_d)
        if fri_rth is None or mon_rth is None:
            continue
        pairs.append({"friday": d, "monday": next_d, "friday_rth": fri_rth, "monday_rth": mon_rth})

    ev = pd.DataFrame(pairs)
    print(f"Friday-Monday pairs: {len(ev)}")

    res = block_bootstrap_correlation(ev["friday_rth"].tolist(), ev["monday_rth"].tolist(),
                                       block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA

    print("\n" + "=" * 78)
    print("HYPOTHESIS EEE RESULT: correlation(Friday RTH, following Monday RTH)")
    print("=" * 78)
    print(f"n={res.n_observations}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")
    if significant:
        story = "CONTINUATION" if res.point_estimate > 0 else "REVERSION"
        print(f"=== DECISION: SUPPORTED -- direction: {story} ===")
    else:
        print("=== DECISION: FALSIFIED (not significant) ===")

    trial = log_trial(
        hypothesis_id="H_EEE_friday_monday_followthrough",
        description="Correlation between Friday's own RTH component and the immediately following Monday's "
                    "RTH component -- undirected, tests whether Friday's move reverses or continues across "
                    "the weekend into Monday",
        parameters={"alpha": ALPHA},
        fold_or_split="2020-2024 combined (dev+validation)",
        phase="6",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["monday_rth"].tolist(),
        return_series_horizon="monday_rth_component",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
