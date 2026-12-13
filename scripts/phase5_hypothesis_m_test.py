"""Phase 5 -- Hypothesis M test. Implements
`reports/PHASE5_HYPOTHESIS_M_CAPITULATION_REVERSION_PREREGISTRATION.md`
EXACTLY as specified -- every threshold, horizon, and decision rule was
fixed before this script was written or run. Do not adjust anything
here based on the results it produces; a change after seeing output
requires a new, separately logged trial per the pre-registration's own
terms.

2020-2023 development block ONLY.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.session_vwap import session_id
from engine.features.significance import block_bootstrap_mean, block_bootstrap_difference
from engine.variant_budget import log_trial

THRESHOLDS = {"primary_330": 330.0, "control_100": 100.0}
HORIZONS_MIN = [15, 30, 60, 120]  # "session_close" handled separately
MIN_REMAINING_MIN = 120
MATERIALITY_POINTS = 2.0
BLOCK_SIZE = 5
N_BOOTSTRAP = 2000


def find_events(minute: pd.DataFrame, threshold: float) -> list[dict]:
    sid = session_id(minute.index)
    events = []
    n_excluded_no_cross = 0
    n_excluded_too_late = 0
    for sid_val, idx in minute.groupby(sid).groups.items():
        g = minute.loc[idx]
        if len(g) < 10:
            continue
        open_px = g["close"].iloc[0]
        session_end_ts = g.index[-1]
        target = open_px - threshold
        crossed = g.index[g["low"] <= target]
        if len(crossed) == 0:
            n_excluded_no_cross += 1
            continue
        trigger_ts = crossed[0]
        trigger_price = g.loc[trigger_ts, "close"]
        remaining_min = (session_end_ts - trigger_ts).total_seconds() / 60.0
        if remaining_min < MIN_REMAINING_MIN:
            n_excluded_too_late += 1
            continue
        row = {"session": sid_val, "trigger_ts": trigger_ts, "trigger_price": trigger_price,
               "year": pd.Timestamp(trigger_ts).year}
        for h in HORIZONS_MIN:
            target_ts = trigger_ts + pd.Timedelta(minutes=h)
            pos = g.index.searchsorted(target_ts)
            pos = min(pos, len(g) - 1)
            row[f"ret_{h}m"] = g["close"].iloc[pos] - trigger_price
        row["ret_close"] = g["close"].iloc[-1] - trigger_price
        events.append(row)
    print(f"  threshold={threshold}: {len(events)} eligible events "
          f"({n_excluded_no_cross} never crossed, {n_excluded_too_late} crossed too late)")
    return events


def main():
    print("Loading 2020-2023 1-minute OHLCV...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    print(f"  {len(minute)} bars")

    results = {}
    for label, threshold in THRESHOLDS.items():
        print(f"\n=== {label} (threshold={threshold}pts) ===")
        events = find_events(minute, threshold)
        results[label] = pd.DataFrame(events)

    horizon_labels = [f"ret_{h}m" for h in HORIZONS_MIN] + ["ret_close"]

    print("\n" + "=" * 70)
    print("Sign-check on a known session: 2020-03-16 (COVID crash)")
    print("=" * 70)
    crash_primary = results["primary_330"][results["primary_330"]["session"].astype(str) == "2020-03-15"]
    if len(crash_primary):
        print(crash_primary[["trigger_ts", "trigger_price"] + horizon_labels].to_string())
    else:
        print("  (no matching session id; sign-check inconclusive from this filter alone)")

    print("\n" + "=" * 70)
    print("PRIMARY RESULT: mean forward return per horizon, both thresholds")
    print("=" * 70)
    condition1 = {}
    condition2 = {}
    for h in horizon_labels:
        vals_330 = results["primary_330"][h].tolist()
        vals_100 = results["control_100"][h].tolist()
        boot_330 = block_bootstrap_mean(vals_330, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, null_value=0.0)
        boot_100 = block_bootstrap_mean(vals_100, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, null_value=0.0)
        diff = block_bootstrap_difference(vals_330, vals_100, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE,
                                           n_bootstrap=N_BOOTSTRAP)
        c1 = boot_330.point_estimate >= MATERIALITY_POINTS and boot_330.p_value < 0.05
        c2 = diff.point_estimate > 0 and diff.p_value < 0.05
        condition1[h] = c1
        condition2[h] = c2
        print(f"[{h}] 330pt: mean={boot_330.point_estimate:+.3f} p={boot_330.p_value:.4f} "
              f"(n={boot_330.n_observations})  |  100pt: mean={boot_100.point_estimate:+.3f} "
              f"p={boot_100.p_value:.4f} (n={boot_100.n_observations})  |  "
              f"diff(330-100)={diff.point_estimate:+.3f} p={diff.p_value:.4f}  "
              f"cond1={c1} cond2={c2}")

    n_cond1 = sum(condition1.values())
    n_cond2 = sum(condition2.values())
    n_both = sum(1 for h in horizon_labels if condition1[h] and condition2[h])
    print(f"\nCondition 1 (>= materiality & sig>0) met at {n_cond1} of {len(horizon_labels)} horizons")
    print(f"Condition 2 (330pt sig > 100pt) met at {n_cond2} of {len(horizon_labels)} horizons")
    print(f"BOTH conditions jointly met at {n_both} of {len(horizon_labels)} horizons")
    majority = len(horizon_labels) / 2
    verdict = "SUPPORTED" if n_both > majority else "NOT SUPPORTED"
    print(f"\nDecision rule (Sec.5): majority requires >{majority:.1f} horizons with BOTH conditions -> {verdict}")

    print("\n" + "=" * 70)
    print("REGIME BREAKDOWN (Sec.6) -- mean 330pt forward return by year")
    print("=" * 70)
    for year, grp in results["primary_330"].groupby("year"):
        means = {h: grp[h].mean() for h in horizon_labels}
        print(f"  {year} (n={len(grp)}): " + ", ".join(f"{h}={v:+.2f}" for h, v in means.items()))

    for label in THRESHOLDS:
        log_trial(
            hypothesis_id="H_M_capitulation_reversion",
            description=f"Phase 5 Hypothesis M: retail-long capitulation reversion, threshold={label}",
            parameters={"threshold_points": THRESHOLDS[label], "min_remaining_min": MIN_REMAINING_MIN,
                        "block_size": BLOCK_SIZE},
            fold_or_split="2020-2023 development block",
            phase="5", n_bets=len(results[label]),
            sharpe_ratio=float(results[label]["ret_close"].mean() / results[label]["ret_close"].std(ddof=1)),
            return_series=results[label]["ret_close"].tolist(),
            return_series_horizon="session_close_from_trigger",
        )
    print("\n2 trial records logged to reports/variant_budget_log.jsonl (1 hypothesis slot, per pre-registration).")


if __name__ == "__main__":
    main()
