"""Phase 5 -- Hypothesis UU: Is the Monday-Session Effect RTH-Specific or Pre-Market?

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_UU_PREREGISTRATION.md` -- further decomposes
RR's own Monday-session component into pre-market (Sunday reopen -> RTH
open) vs RTH (09:30-16:00 ET) vs post-market sub-components.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05
RTH_START = time(9, 30)
RTH_END = time(16, 0)


def build_corrected_trading_date(minute: pd.DataFrame) -> pd.DataFrame:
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


def decompose(minute: pd.DataFrame) -> pd.DataFrame:
    m = build_corrected_trading_date(minute)
    by_date = {d: g.sort_index() for d, g in m.groupby("trading_date")}
    trading_dates = sorted(by_date.keys())

    events = []
    for d in trading_dates:
        if d.weekday() != 0:
            continue
        day_bars = by_date[d]
        if len(day_bars) < 30:
            continue
        monday_open = day_bars["open"].iloc[0]
        monday_close = day_bars["close"].iloc[-1]

        rth = day_bars[(day_bars["ny_time"] >= RTH_START) & (day_bars["ny_time"] < RTH_END)]
        if len(rth) < 30:
            continue
        rth_open = rth["open"].iloc[0]
        rth_close = rth["close"].iloc[-1]

        premarket_component = rth_open - monday_open
        rth_component = rth_close - rth_open
        postmarket_component = monday_close - rth_close
        session_component = monday_close - monday_open

        events.append({"date": d, "premarket_component": premarket_component,
                        "rth_component": rth_component, "postmarket_component": postmarket_component,
                        "session_component": session_component})
    return pd.DataFrame(events)


def main():
    print("=== 2020-2023 development block (primary test) ===")
    minute_dev = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    dev = decompose(minute_dev)
    print(f"Monday trading days: {len(dev)}")

    # Verification against RR's own session_component construction (identity check)
    identity_ok = ((dev["premarket_component"] + dev["rth_component"] + dev["postmarket_component"]
                     - dev["session_component"]).abs() < 1e-6).sum()
    print(f"Identity check (premarket+rth+postmarket == session_component): {identity_ok}/{len(dev)} match")

    res_pre = block_bootstrap_mean(dev["premarket_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    res_rth = block_bootstrap_mean(dev["rth_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    res_post = block_bootstrap_mean(dev["postmarket_component"].tolist(), block_size=1, n_bootstrap=2000, seed=0)

    def decision(res):
        sig = res.p_value < ALPHA and res.point_estimate > 0
        mat = res.point_estimate > MATERIALITY_FLOOR
        return sig, mat, sig and mat

    pre_sig, pre_mat, pre_supported = decision(res_pre)
    rth_sig, rth_mat, rth_supported = decision(res_rth)

    print("\n" + "=" * 78)
    print("HYPOTHESIS UU RESULT: Monday effect, pre-market vs RTH, 2020-2023 dev block")
    print("=" * 78)
    print(f"Pre-market (Sun reopen -> 09:30 ET):  n={len(dev)}, mean={res_pre.point_estimate:+.4f} pts, "
          f"p={res_pre.p_value:.4f} -> {'SUPPORTED' if pre_supported else 'NOT SUPPORTED'}")
    print(f"RTH (09:30-16:00 ET):                 n={len(dev)}, mean={res_rth.point_estimate:+.4f} pts, "
          f"p={res_rth.p_value:.4f} -> {'SUPPORTED' if rth_supported else 'NOT SUPPORTED'}")
    print(f"Post-market (16:00 ET -> close):      n={len(dev)}, mean={res_post.point_estimate:+.4f} pts, "
          f"p={res_post.p_value:.4f} (descriptive only)")

    print("\n=== 2024 validation block (descriptive re-slice, already-used data, not a fresh OOS test) ===")
    minute_val = load_continuous_front_month(start=date(2024, 1, 1), end=date(2024, 12, 31))
    val = decompose(minute_val)
    res_pre_val = block_bootstrap_mean(val["premarket_component"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    res_rth_val = block_bootstrap_mean(val["rth_component"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"Pre-market (2024): n={len(val)}, mean={res_pre_val.point_estimate:+.4f} pts, p={res_pre_val.p_value:.4f}")
    print(f"RTH (2024):        n={len(val)}, mean={res_rth_val.point_estimate:+.4f} pts, p={res_rth_val.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_UU_monday_premarket_vs_rth",
        description="Further decomposes RR's own Monday-session component into pre-market (Sunday reopen -> "
                    "09:30 ET) vs RTH (09:30-16:00 ET) sub-components -- directly tests whether the Monday "
                    "effect is compatible with RESEARCH_RULES.md 0.23's intraday-only deployment requirement",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA,
                    "premarket_supported": pre_supported, "rth_supported": rth_supported},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(dev),
        sharpe_ratio=None,
        return_series=dev["rth_component"].tolist(),
        return_series_horizon="monday_rth_component",
    )
    print(f"\nLogged as trial_id={trial.trial_id} (primary return_series = RTH component)")


if __name__ == "__main__":
    main()
