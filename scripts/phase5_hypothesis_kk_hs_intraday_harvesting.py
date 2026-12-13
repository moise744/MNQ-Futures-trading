"""Phase 5 -- Hypothesis KK: H_S Same-Day (Intraday) Harvesting. Tests
whether an intraday cross below the PRIOR trading day's Value Area Low
(a real-time-observable trigger, no lookahead) reverses before that same
day's own close -- a genuinely intraday, zero-overnight-exposure version
of H_S's own mechanism, directly addressing RESEARCH_RULES.md 0.23's own
intraday-harvesting research question for H_S.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_KK_PREREGISTRATION.md` -- no trigger
definition, exit rule, or threshold may be changed after seeing output.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile, HOLIDAY_MERGE_DATES

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    # Build the corrected trading_date tag for every 1-minute bar (same Sunday/holiday merge as
    # build_fully_corrected_profile), so we can walk each trading day's own bars in order.
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = ny_index.date
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()
    adjusted_date = np.array(ny_date, dtype=object)
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date

    profile = build_fully_corrected_profile(minute)
    val_by_date = profile.set_index("date_only")["val"]
    trading_dates = list(profile["date_only"])
    date_to_pos = {d: i for i, d in enumerate(trading_dates)}

    print(f"Total corrected trading days: {len(trading_dates)}")

    events = []
    skipped_no_prior_val = 0
    for i in range(1, len(trading_dates)):
        d = trading_dates[i]
        prior_d = trading_dates[i - 1]
        prior_val = val_by_date.get(prior_d)
        if prior_val is None or pd.isna(prior_val):
            skipped_no_prior_val += 1
            continue
        day_bars = m[m["trading_date"] == d].sort_index()
        if len(day_bars) < 30:
            continue
        below = day_bars[day_bars["close"] < prior_val]
        if len(below) == 0:
            continue  # no crossing this day -- correctly not a signal, not a zero
        entry_bar = below.iloc[0]
        entry_price = entry_bar["close"]
        exit_price = day_bars["close"].iloc[-1]
        events.append({"date": d, "prior_val": prior_val, "entry_price": entry_price,
                        "exit_price": exit_price, "ret": exit_price - entry_price,
                        "entry_time": entry_bar.name})

    ev = pd.DataFrame(events)
    print(f"Days with a valid prior VAL: {len(trading_dates) - 1 - skipped_no_prior_val}")
    print(f"Days with an intraday crossing below the prior day's VAL (effective bets): {len(ev)}")

    res = block_bootstrap_mean(ev["ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS KK RESULT: Intraday cross below prior VAL -> same-day close reversal")
    print("=" * 78)
    print(f"n={len(ev)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_KK {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Regime breakdown (descriptive) ===")
    ev2 = ev.copy()
    ev2["year"] = pd.to_datetime(ev2["date"]).dt.year
    for yr in sorted(ev2["year"].unique()):
        sy = ev2[ev2["year"] == yr]
        if len(sy) < 8:
            continue
        res_y = block_bootstrap_mean(sy["ret"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(sy)}, mean={res_y.point_estimate:+.2f}, p={res_y.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_KK_hs_intraday_harvesting_same_day",
        description="Intraday cross below the prior trading day's Value Area Low (real-time-observable "
                    "trigger) predicts a same-day (zero overnight exposure) close-to-entry reversal -- "
                    "tests whether H_S's own mechanism can be harvested via a genuinely intraday-only "
                    "translation, per RESEARCH_RULES.md 0.23 v17.5",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "horizon": "same_day_close"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["ret"].tolist(),
        return_series_horizon="same_day",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
