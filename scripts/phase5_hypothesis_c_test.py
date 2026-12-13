"""Phase 5 — Hypothesis C test. Implements
`reports/PHASE5_HYPOTHESIS_C_PREREGISTRATION.md` EXACTLY as specified —
every definition, threshold, and decision rule was fixed before this script
was written or run. Do not adjust anything here based on the results it
produces; a change after seeing output requires a new, separately logged
trial per the pre-registration's own terms.

2020-2023 development block ONLY. 2024/2025 are not touched.
"""
from __future__ import annotations

from datetime import date, time

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean, ordered_values_for_horizon
from engine.variant_budget import log_trial

HORIZONS = {"15m": 15, "30m": 30, "60m": 60, "120m": 120}
BLOCK_SIZE = 30
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000


def find_daily_signals(frame: pd.DataFrame) -> tuple[list, list]:
    signals, baselines = [], []
    for _day, day_df in frame.groupby("ny_date"):
        opening = day_df[(day_df["ny_time"] >= time(9, 30)) & (day_df["ny_time"] < time(10, 0))]
        if opening.empty:
            continue
        range_high, range_low = opening["high"].max(), opening["low"].min()

        window = day_df[(day_df["ny_time"] >= time(10, 0)) & (day_df["ny_time"] < time(14, 0))]
        if window.empty:
            continue

        long_breaks = window.index[window["close"] > range_high]
        short_breaks = window.index[window["close"] < range_low]
        first_long = long_breaks.min() if len(long_breaks) else None
        first_short = short_breaks.min() if len(short_breaks) else None

        if first_long is not None and first_short is not None:
            if first_long == first_short:
                pass  # ambiguous same-bar breakout both ways -- no signal, per pre-registration
            elif first_long < first_short:
                signals.append((first_long, 1))
            else:
                signals.append((first_short, -1))
        elif first_long is not None:
            signals.append((first_long, 1))
        elif first_short is not None:
            signals.append((first_short, -1))

        ten_am_bars = day_df.index[day_df["ny_time"] >= time(10, 0)]
        if len(ten_am_bars):
            baselines.append(ten_am_bars.min())
    return signals, baselines


def main():
    print("Loading 1-minute continuous front-month series, 2020-2023...")
    df = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    close, high, low = df["close"], df["high"], df["low"]

    ny_index = close.index.tz_convert("America/New_York")
    frame = pd.DataFrame(
        {"close": close.to_numpy(), "high": high.to_numpy(), "low": low.to_numpy(),
         "ny_time": ny_index.time, "ny_date": ny_index.date},
        index=close.index,
    )
    print(f"  {len(frame):,} bars loaded")

    signals, baselines = find_daily_signals(frame)
    print(f"  {len(signals)} ORB signals, {len(baselines)} baseline reference days")

    signal_idx = pd.DatetimeIndex([ts for ts, _ in signals])
    side = pd.Series([s for _, s in signals], index=signal_idx)
    pool = compute_bar_markouts(signal_idx, side, close, HORIZONS)

    baseline_idx = pd.DatetimeIndex(baselines)
    baseline_side = pd.Series(1, index=baseline_idx)
    baseline_pool = compute_bar_markouts(baseline_idx, baseline_side, close, HORIZONS)

    print("\n=== ORB continuation arm vs. same-window (10:00 ET) baseline ===")
    results, baseline_means = {}, {}
    for label in HORIZONS:
        values = ordered_values_for_horizon(pool, label)
        res = block_bootstrap_mean(values, block_size=BLOCK_SIZE, n_bootstrap=N_BOOTSTRAP, seed=0)
        results[label] = res
        base_values = ordered_values_for_horizon(baseline_pool, label)
        baseline_means[label] = float(np.mean(base_values)) if base_values else 0.0
        print(f"  {label}: n={res.n_observations} orb_mean={res.point_estimate:+.3f} "
              f"CI=[{res.ci_low:+.3f},{res.ci_high:+.3f}] p={res.p_value:.3f} "
              f"baseline={baseline_means[label]:+.3f} excess={res.point_estimate-baseline_means[label]:+.3f}")

    log_trial(
        hypothesis_id="H_C_opening_range_breakout",
        description="Phase 5 Hypothesis C: MNQ 30-min opening-range breakout continuation "
                     "(9:30-10:00 ET range, 10:00-14:00 ET signal window)",
        parameters={"opening_range_minutes": 30, "signal_window": "10:00-14:00 ET",
                    "block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "60m"),
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_C_PREREGISTRATION.md Section 6) ===")
    qualifying = []
    for label in HORIZONS:
        res = results[label]
        excess = res.point_estimate - baseline_means[label]
        if res.significant_at_05 and res.point_estimate > 0 and excess >= MATERIALITY_POINTS:
            qualifying.append(label)
    supported = len(qualifying) >= 2
    print(f"  H_C: qualifying horizons = {qualifying} -> "
          f"{'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
