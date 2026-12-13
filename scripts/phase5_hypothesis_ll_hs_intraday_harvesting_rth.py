"""Phase 5 -- Hypothesis LL: H_S Same-Day Intraday Harvesting, RTH-Only.
The single, specifically-motivated variant of Hypothesis KK -- restricts
both crossing-detection and exit to RTH hours (09:30-16:00 ET), directly
derived from this session's own already-established finding that RTH
accounts for 79.5% of H_S's own net move (not a blind parameter sweep).

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_LL_PREREGISTRATION.md`. Explicitly the last
variant on this theme this session -- if this is also NOT SUPPORTED, this
research thread is closed for now, not iterated further.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile, HOLIDAY_MERGE_DATES

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
RTH_START = time(9, 30)
RTH_END = time(16, 0)


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))

    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = ny_index.date
    ny_time = ny_index.to_series(index=m.index).dt.time
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()
    adjusted_date = np.array(ny_date, dtype=object)
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date
    m["ny_time"] = ny_time.to_numpy()

    rth = m[(m["ny_time"] >= RTH_START) & (m["ny_time"] < RTH_END)]
    rth_by_date = {d: g.sort_index() for d, g in rth.groupby("trading_date")}

    profile = build_fully_corrected_profile(minute)
    val_by_date = profile.set_index("date_only")["val"]
    trading_dates = list(profile["date_only"])

    print(f"Total corrected trading days: {len(trading_dates)}")

    events = []
    skipped_no_prior_val = 0
    skipped_no_rth = 0
    for i in range(1, len(trading_dates)):
        d = trading_dates[i]
        prior_d = trading_dates[i - 1]
        prior_val = val_by_date.get(prior_d)
        if prior_val is None or pd.isna(prior_val):
            skipped_no_prior_val += 1
            continue
        day_bars = rth_by_date.get(d)
        if day_bars is None or len(day_bars) < 30:
            skipped_no_rth += 1
            continue
        below = day_bars[day_bars["close"] < prior_val]
        if len(below) == 0:
            continue  # no RTH crossing this day -- correctly not a signal
        entry_bar = below.iloc[0]
        entry_price = entry_bar["close"]
        exit_price = day_bars["close"].iloc[-1]  # last RTH bar (RTH close)
        events.append({"date": d, "prior_val": prior_val, "entry_price": entry_price,
                        "exit_price": exit_price, "ret": exit_price - entry_price})

    ev = pd.DataFrame(events)
    print(f"Days skipped (no prior VAL): {skipped_no_prior_val}; days skipped (no/thin RTH bars): {skipped_no_rth}")
    print(f"Days with an RTH crossing below the prior day's VAL (effective bets): {len(ev)}")

    res = block_bootstrap_mean(ev["ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    significant = res.p_value < ALPHA and res.point_estimate > 0
    material = res.point_estimate > MATERIALITY_FLOOR
    supported = significant and material

    print("\n" + "=" * 78)
    print("HYPOTHESIS LL RESULT: RTH-only intraday cross below prior VAL -> RTH-close reversal")
    print("=" * 78)
    print(f"n={len(ev)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")
    print(f"significant={significant}, material={material}")
    print(f"=== DECISION: H_LL {'SUPPORTED' if supported else 'NOT SUPPORTED'} ===")

    print("\n=== Comparison to KK (full 24h day) ===")
    print(f"{'':<25}{'n':>6}{'mean':>10}{'p':>10}")
    print(f"{'KK (full day)':<25}{632:>6}{8.63:>10.2f}{0.2364:>10.4f}")
    print(f"{'LL (RTH-only)':<25}{len(ev):>6}{res.point_estimate:>10.2f}{res.p_value:>10.4f}")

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
        hypothesis_id="H_LL_hs_intraday_harvesting_rth_only",
        description="RTH-only variant of H_KK: intraday cross below the prior trading day's Value Area Low, "
                    "restricted to RTH hours (09:30-16:00 ET) for both entry-detection and exit -- directly "
                    "motivated by this session's own finding that RTH drives 79.5% of H_S's net move",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA, "horizon": "rth_close",
                    "rth_start": "09:30", "rth_end": "16:00"},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(ev),
        sharpe_ratio=None,
        return_series=ev["ret"].tolist(),
        return_series_horizon="rth_same_day",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
