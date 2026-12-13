"""Phase 5 -- Hypothesis YY: Monday-RTH Effect Conditioned on Prior-Week Trend.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_YY_PREREGISTRATION.md`. First trial under the
raised 85-trial MNQ budget (v17.6).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase5_hypothesis_uu_monday_premarket_vs_rth import build_corrected_trading_date

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation combined)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    m = build_corrected_trading_date(minute)

    # Daily close series, ALL trading days (for the prior-week-trend conditioning variable).
    daily_close = m.groupby("trading_date")["close"].last().sort_index()
    trading_dates = list(daily_close.index)
    close_by_date = daily_close.to_dict()
    idx_by_date = {d: i for i, d in enumerate(trading_dates)}

    from datetime import time as dtime
    RTH_START, RTH_END = dtime(9, 30), dtime(16, 0)
    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    events = []
    for d, day_bars in sorted(rth_by_date.items()):
        if d.weekday() != 0 or len(day_bars) < 30:
            continue
        rth_open = day_bars["open"].iloc[0]
        rth_close = day_bars["close"].iloc[-1]
        rth_component = rth_close - rth_open

        i = idx_by_date.get(d)
        if i is None or i < 5:
            continue
        prior_day = trading_dates[i - 1]
        prior_5 = trading_dates[i - 5]
        prior_week_trend = close_by_date[prior_day] - close_by_date[prior_5]

        events.append({"date": d, "rth_component": rth_component, "prior_week_trend": prior_week_trend})

    ev = pd.DataFrame(events)
    print(f"Monday events with a valid prior-week trend: {len(ev)}")

    up = ev[ev["prior_week_trend"] > 0]
    down = ev[ev["prior_week_trend"] < 0]
    print(f"Up-week group: n={len(up)}   Down-week group: n={len(down)}")

    res_up = block_bootstrap_mean(up["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    res_down = block_bootstrap_mean(down["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)

    def decision(res):
        sig = res.p_value < ALPHA
        mat = abs(res.point_estimate) > MATERIALITY_FLOOR
        correctly_directional = sig and mat
        return sig, mat, correctly_directional

    up_sig, up_mat, up_supported = decision(res_up)
    down_sig, down_mat, down_supported = decision(res_down)

    print("\n" + "=" * 78)
    print("HYPOTHESIS YY RESULT: Monday-RTH effect, conditioned on prior-week trend")
    print("=" * 78)
    print(f"UP week:   n={len(up)}, mean={res_up.point_estimate:+.4f} pts, p={res_up.p_value:.4f}, "
          f"CI=[{res_up.ci_low:+.2f},{res_up.ci_high:+.2f}] -> {'SUPPORTED' if up_supported else 'NOT SUPPORTED'}")
    print(f"DOWN week: n={len(down)}, mean={res_down.point_estimate:+.4f} pts, p={res_down.p_value:.4f}, "
          f"CI=[{res_down.ci_low:+.2f},{res_down.ci_high:+.2f}] -> {'SUPPORTED' if down_supported else 'NOT SUPPORTED'}")

    print("\n=== Reference: pooled (unconditional) Monday RTH effect ===")
    res_pooled = block_bootstrap_mean(ev["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"Pooled: n={len(ev)}, mean={res_pooled.point_estimate:+.4f} pts, p={res_pooled.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_YY_monday_rth_weekly_trend_conditioning",
        description="Monday-RTH effect (UU's own construction) split by prior-week trend direction (5-day "
                    "return ending the day before the Monday) -- a multi-timeframe regime-conditioning check, "
                    "two-group comparison, no direction presupposed",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "split": "zero-based (up/down week)"},
        fold_or_split="2020-2024 combined (dev+validation)",
        phase="6",
        n_bets=len(up),
        sharpe_ratio=None,
        return_series=up["rth_component"].tolist(),
        return_series_horizon="monday_rth_component_up_week",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
