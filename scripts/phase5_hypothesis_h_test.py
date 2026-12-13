"""Phase 5 — Hypothesis H test. Implements
`reports/PHASE5_HYPOTHESIS_H_PREREGISTRATION.md` EXACTLY as specified —
every definition, threshold, and decision rule was fixed before this script
was written or run. Do not adjust anything here based on the results it
produces; a change after seeing output requires a new, separately logged
trial per the pre-registration's own terms.

2020-2023 development block ONLY. 2024/2025 are not touched.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.variant_budget import log_trial

BLOCK_SIZE = 2
HORIZONS = {"1d": 1, "4d": 4, "6d": 6, "10d": 10}
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000


def build_daily_bars() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    return minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()


def main():
    print("Building daily bars from the 2020-2023 development block only...")
    daily = build_daily_bars()
    close = daily["close"]
    trading_dates = list(daily.index)
    print(f"  {len(daily)} daily bars")

    # Group trading days by (year, month) to find each month's last trading day
    # and the following month's first trading day -- purely calendar bookkeeping,
    # no market-data assumption beyond the already-audited trading-day list itself.
    by_month = {}
    for i, ts in enumerate(trading_dates):
        key = (ts.year, ts.month)
        by_month.setdefault(key, []).append(i)

    month_keys = sorted(by_month.keys())
    signal_positions = []
    for k_idx in range(len(month_keys) - 1):
        this_month_positions = by_month[month_keys[k_idx]]
        last_day_pos = this_month_positions[-1]
        if last_day_pos == 0:
            continue
        signal_positions.append(last_day_pos - 1)  # T-1: day before the window starts

    signal_idx = pd.DatetimeIndex([trading_dates[p] for p in signal_positions])
    side = pd.Series(1, index=signal_idx)  # long-only, per the pre-registration
    print(f"  {len(signal_idx)} turn-of-month signals (of {len(month_keys)-1} candidate month boundaries)")

    pool = compute_bar_markouts(signal_idx, side, close, HORIZONS)
    print(f"  {len(pool)} markouts computed")

    close_arr = close.to_numpy()
    baseline_by_horizon = {label: float(np.mean(close_arr[h:] - close_arr[:-h])) for label, h in HORIZONS.items()}

    print("\n=== Turn-of-month arm vs. unconditional baseline ===")
    results = {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        results[label] = res
        base = baseline_by_horizon[label]
        print(f"  {label}: n={res.n_observations} mean={res.point_estimate:+.3f} "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}] p={res.p_value:.3f} "
              f"baseline={base:+.3f} excess={res.point_estimate-base:+.3f}")

    log_trial(
        hypothesis_id="H_H_turn_of_month",
        description="Phase 5 Hypothesis H: turn-of-month effect, long from the day before each month's "
                     "last trading day through the Ariel (1987) 4-day window",
        parameters={"block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "4d"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_H_PREREGISTRATION.md Section 5) ===")
    r4 = results["4d"]
    excess_4d = r4.point_estimate - baseline_by_horizon["4d"]
    cond1_2 = r4.significant_at_05 and r4.point_estimate > 0 and excess_4d >= MATERIALITY_POINTS
    later_excesses = {label: results[label].point_estimate - baseline_by_horizon[label] for label in ("6d", "10d")}
    dwarfing = {label: (val > excess_4d * 2) and (val >= MATERIALITY_POINTS) for label, val in later_excesses.items()}
    not_dwarfed = not any(dwarfing.values())
    print(f"  Horizon 4d: significant={r4.significant_at_05} positive={r4.point_estimate>0} "
          f"excess={excess_4d:+.3f} (need >= {MATERIALITY_POINTS}) -> condition 1&2: {cond1_2}")
    print(f"  Later excesses (6d/10d): {later_excesses}, dwarfing: {dwarfing} -> not dwarfed: {not_dwarfed}")
    supported = cond1_2 and not_dwarfed
    print(f"  H_H: {'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
