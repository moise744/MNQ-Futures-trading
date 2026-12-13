"""Phase 5 -- Hypothesis XX: Wednesday RTH Effect (raw price action).

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_XX_PREREGISTRATION.md` -- identical
pre-market/RTH decomposition methodology to Hypothesis UU, only the
weekday and sample window change. Last MNQ trial before fresh budget
authorization is required.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial

RTH_START = time(9, 30)
RTH_END = time(16, 0)
MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def build_corrected_trading_date(minute: pd.DataFrame) -> pd.DataFrame:
    from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = np.array(ny_index.date, dtype=object)
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()
    ny_time = ny_index.to_series(index=m.index).dt.time.to_numpy()
    adjusted_date = ny_date.copy()
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date
    m["ny_time"] = ny_time
    return m


def decompose(minute: pd.DataFrame, weekday: int) -> pd.DataFrame:
    m = build_corrected_trading_date(minute)
    by_date = {d: g.sort_index() for d, g in m.groupby("trading_date")}

    events = []
    for d, day_bars in sorted(by_date.items()):
        if d.weekday() != weekday or len(day_bars) < 30:
            continue
        day_open = day_bars["open"].iloc[0]
        day_close = day_bars["close"].iloc[-1]

        rth = day_bars[(day_bars["ny_time"] >= RTH_START) & (day_bars["ny_time"] < RTH_END)]
        if len(rth) < 30:
            continue
        rth_open = rth["open"].iloc[0]
        rth_close = rth["close"].iloc[-1]

        premarket_component = rth_open - day_open
        rth_component = rth_close - rth_open
        session_component = day_close - day_open

        events.append({"date": d, "premarket_component": premarket_component,
                        "rth_component": rth_component, "session_component": session_component})
    return pd.DataFrame(events)


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2024 (dev + validation combined)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2024, 12, 31))
    ev = decompose(minute, weekday=2)  # Wednesday
    print(f"Wednesday trading days: {len(ev)}")

    res_pre = block_bootstrap_mean(ev["premarket_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    res_rth = block_bootstrap_mean(ev["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)

    significant = res_rth.p_value < ALPHA and res_rth.point_estimate > 0
    material = res_rth.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS XX RESULT: Wednesday RTH effect, 2020-2024")
    print("=" * 78)
    print(f"Pre-market (descriptive): n={len(ev)}, mean={res_pre.point_estimate:+.4f} pts, "
          f"p={res_pre.p_value:.4f}, CI=[{res_pre.ci_low:+.2f},{res_pre.ci_high:+.2f}]")
    print(f"RTH (primary):            n={len(ev)}, mean={res_rth.point_estimate:+.4f} pts, "
          f"p={res_rth.p_value:.4f}, CI=[{res_rth.ci_low:+.2f},{res_rth.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_XX {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Regime breakdown, RTH component (descriptive) ===")
    ev2 = ev.copy()
    ev2["year"] = pd.to_datetime(ev2["date"]).dt.year
    for yr in sorted(ev2["year"].unique()):
        sy = ev2[ev2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["rth_component"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.4f}, p={res_y.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_XX_wednesday_rth_effect",
        description="Wednesday RTH effect (raw, unconditional price action), pre-market vs RTH decomposition "
                    "identical to Hypothesis UU's methodology -- motivated by (but not a rescue of) WW's own "
                    "flagged, unregistered Wednesday observation on H_S-conditioned days. Last MNQ trial before "
                    "fresh budget authorization required.",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "weekday": "Wednesday"},
        fold_or_split="2020-2024 combined (dev+validation)",
        phase="5",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["rth_component"].tolist(),
        return_series_horizon="wednesday_rth_component",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
