"""Phase 5 -- Hypothesis RR: Decomposing the Monday Effect.

Executed EXACTLY as pre-registered in
`reports/PHASE5_HYPOTHESIS_RR_PREREGISTRATION.md` -- splits PP/QQ's own
Monday total-return finding into a weekend-gap component and a
Monday-session component, to determine where the effect actually lives.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial
from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES, build_fully_corrected_profile

MATERIALITY_FLOOR = 2.0
ALPHA = 0.05


def build_corrected_trading_date(minute: pd.DataFrame) -> pd.DataFrame:
    m = minute.copy()
    ny_index = m.index.tz_convert("America/New_York")
    ny_date = np.array(ny_index.date, dtype=object)
    ny_weekday = ny_index.to_series(index=m.index).dt.weekday.to_numpy()
    adjusted_date = ny_date.copy()
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date
    return m


def decompose(minute: pd.DataFrame) -> pd.DataFrame:
    m = build_corrected_trading_date(minute)
    by_date = {d: g.sort_index() for d, g in m.groupby("trading_date")}
    trading_dates = sorted(by_date.keys())

    events = []
    for i in range(1, len(trading_dates)):
        d = trading_dates[i]
        if d.weekday() != 0:
            continue
        prior_d = trading_dates[i - 1]
        day_bars = by_date[d]
        prior_bars = by_date[prior_d]
        if len(day_bars) < 30 or len(prior_bars) < 30:
            continue
        monday_open = day_bars["open"].iloc[0]
        prior_close = prior_bars["close"].iloc[-1]
        monday_close = day_bars["close"].iloc[-1]
        gap_component = monday_open - prior_close
        session_component = monday_close - monday_open
        total_ret = monday_close - prior_close
        events.append({"date": d, "gap_component": gap_component,
                        "session_component": session_component, "total_ret": total_ret})
    return pd.DataFrame(events)


def main():
    print("=== 2020-2023 development block (primary test) ===")
    minute_dev = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    dev = decompose(minute_dev)
    print(f"Monday trading days: {len(dev)}")

    # Verification: identity check against PP's own construction
    profile = build_fully_corrected_profile(minute_dev)
    profile = profile.sort_values("date_only").reset_index(drop=True)
    profile["ret"] = profile["close"].diff()
    ret_by_date = profile.set_index("date_only")["ret"]
    mismatches = 0
    for _, row in dev.iterrows():
        expected = ret_by_date.get(row["date"])
        if expected is not None and not np.isnan(expected):
            if abs(row["total_ret"] - expected) > 1e-6:
                mismatches += 1
    print(f"Identity check (gap+session == PP's own total return): {len(dev) - mismatches}/{len(dev)} match")

    res_gap = block_bootstrap_mean(dev["gap_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    res_sess = block_bootstrap_mean(dev["session_component"].tolist(), block_size=1, n_bootstrap=5000, seed=0)

    def decision(res):
        sig = res.p_value < ALPHA and res.point_estimate > 0
        mat = res.point_estimate > MATERIALITY_FLOOR
        return sig, mat, sig and mat

    gap_sig, gap_mat, gap_supported = decision(res_gap)
    sess_sig, sess_mat, sess_supported = decision(res_sess)

    print("\n" + "=" * 78)
    print("HYPOTHESIS RR RESULT: Monday effect decomposition, 2020-2023 dev block")
    print("=" * 78)
    print(f"Weekend gap component:    n={len(dev)}, mean={res_gap.point_estimate:+.4f} pts, p={res_gap.p_value:.4f}, "
          f"significant={gap_sig}, material={gap_mat} -> {'SUPPORTED' if gap_supported else 'NOT SUPPORTED'}")
    print(f"Monday session component: n={len(dev)}, mean={res_sess.point_estimate:+.4f} pts, p={res_sess.p_value:.4f}, "
          f"significant={sess_sig}, material={sess_mat} -> {'SUPPORTED' if sess_supported else 'NOT SUPPORTED'}")

    print("\n=== 2024 validation block (descriptive consistency check, already-used data) ===")
    minute_val = load_continuous_front_month(start=date(2024, 1, 1), end=date(2024, 12, 31))
    val = decompose(minute_val)
    res_gap_val = block_bootstrap_mean(val["gap_component"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    res_sess_val = block_bootstrap_mean(val["session_component"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
    print(f"Weekend gap component (2024):    n={len(val)}, mean={res_gap_val.point_estimate:+.4f} pts, p={res_gap_val.p_value:.4f}")
    print(f"Monday session component (2024): n={len(val)}, mean={res_sess_val.point_estimate:+.4f} pts, p={res_sess_val.p_value:.4f}")

    trial = log_trial(
        hypothesis_id="H_RR_monday_effect_decomposition",
        description="Decomposes PP/QQ's own Monday total-return finding into a weekend-gap component "
                    "(Friday close -> Sunday Globex reopen) and a Monday-session component (reopen -> Monday "
                    "close), to determine where the effect lives -- diagnostic on an already-disclosed pattern, "
                    "logged as its own falsifiable claim per RESEARCH_RULES.md 0.19",
        parameters={"materiality_floor": MATERIALITY_FLOOR, "alpha": ALPHA,
                    "gap_component_supported": gap_supported, "session_component_supported": sess_supported},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(dev),
        sharpe_ratio=None,
        return_series=dev["session_component"].tolist(),
        return_series_horizon="monday_session_component",
    )
    print(f"\nLogged as trial_id={trial.trial_id} (primary return_series = Monday-session component)")


if __name__ == "__main__":
    main()
