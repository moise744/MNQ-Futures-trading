"""Phase 5 — Hypothesis P test. Implements
`reports/PHASE5_HYPOTHESIS_P_PREREGISTRATION.md` EXACTLY as specified — every definition,
threshold, and decision rule was fixed before this script was written or run. Do not adjust
anything here based on the results it produces; a change after seeing output requires a new,
separately logged trial per the pre-registration's own terms.

2020-2023 development block ONLY. 2024/2025 are not touched, even though the underlying CPI/NFP
source data technically covers 2024 (see pre-registration Section 6).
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
HORIZONS = {"1d": 1, "2d": 2, "3d": 3, "5d": 5}
MATERIALITY_POINTS = 2.0
N_BOOTSTRAP = 5000

# Reused verbatim from Hypothesis F (verified against federalreserve.gov) -- RESEARCH_RULES.md 0.11.
FOMC_DATES = [
    "2020-01-29", "2020-04-29", "2020-06-10", "2020-07-29", "2020-09-16", "2020-11-05", "2020-12-16",
    "2021-01-27", "2021-03-17", "2021-04-28", "2021-06-16", "2021-07-28", "2021-09-22", "2021-11-03", "2021-12-15",
    "2022-01-26", "2022-03-16", "2022-05-04", "2022-06-15", "2022-07-27", "2022-09-21", "2022-11-02", "2022-12-14",
    "2023-02-01", "2023-03-22", "2023-05-03", "2023-06-14", "2023-07-26", "2023-09-20", "2023-11-01", "2023-12-13",
]
ECON_CALENDAR_PATH = "data/econ_calendar/cpi_nfp_dates_2020_2024.csv"


def build_daily_bars() -> pd.DataFrame:
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    return minute.resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()


def load_pooled_event_dates() -> list[str]:
    econ = pd.read_csv(ECON_CALENDAR_PATH, parse_dates=["date_parsed"])
    econ = econ[econ["date_parsed"] <= "2023-12-31"]
    cpi_nfp_dates = econ["date_parsed"].dt.strftime("%Y-%m-%d").tolist()
    fomc_set = set(FOMC_DATES)
    cpi_nfp_set = set(cpi_nfp_dates)
    pooled = sorted(fomc_set | cpi_nfp_set)
    return pooled


def main():
    print("Loading pooled FOMC + CPI + NFP event dates (2020-2023)...")
    pooled_dates = load_pooled_event_dates()
    print(f"  FOMC: {len(FOMC_DATES)}, pooled distinct event-days: {len(pooled_dates)}")

    print("\nBuilding daily bars from the 2020-2023 development block only...")
    daily = build_daily_bars()
    close = daily["close"]
    trading_dates = list(daily.index)
    date_to_pos = {ts.date(): i for i, ts in enumerate(trading_dates)}
    print(f"  {len(daily)} daily bars")

    signal_positions = []
    unmatched = 0
    for d_str in pooled_dates:
        d = date.fromisoformat(d_str)
        pos = date_to_pos.get(d)
        if pos is None:
            unmatched += 1
            continue
        if pos == 0:
            continue
        signal_positions.append(pos - 1)  # T-1: the day BEFORE the event
    print(f"  {len(signal_positions)} of {len(pooled_dates)} pooled event dates matched to a T-1 trading day "
          f"({unmatched} unmatched -- non-trading-day event dates, expected for occasional holiday-adjacent releases)")

    signal_idx = pd.DatetimeIndex(sorted(set(trading_dates[p] for p in signal_positions)))
    side = pd.Series(1, index=signal_idx)  # long-only, per the pre-registration
    print(f"  {len(signal_idx)} distinct T-1 signal days (dedup for any same-T-1-day overlap)")

    pool = compute_bar_markouts(signal_idx, side, close, HORIZONS)
    print(f"  {len(pool)} markouts computed")

    close_arr = close.to_numpy()
    baseline_by_horizon = {label: float(np.mean(close_arr[h:] - close_arr[:-h])) for label, h in HORIZONS.items()}

    print("\n=== Pooled scheduled-announcement drift arm vs. unconditional baseline ===")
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
        hypothesis_id="H_P_pooled_scheduled_announcement_drift",
        description="Phase 5 Hypothesis P: pooled FOMC+CPI+NFP scheduled-announcement drift, long from "
                     "T-1 close through verified event dates (generalizes Hypothesis F per Savor & Wilson 2013)",
        parameters={"n_fomc": len(FOMC_DATES), "n_pooled_distinct": len(signal_idx),
                    "block_size": BLOCK_SIZE, "horizons": HORIZONS},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=len(pool),
        sharpe_ratio=None,
        return_series=ordered_values_for_horizon(pool, "1d"),
        return_series_horizon="1d",
    )
    print("\n1 trial logged to reports/variant_budget_log.jsonl.")

    print("\n=== Decision rule application (per PHASE5_HYPOTHESIS_P_PREREGISTRATION.md Section 5) ===")
    r1 = results["1d"]
    excess_1d = r1.point_estimate - baseline_by_horizon["1d"]
    cond1_2 = r1.significant_at_05 and r1.point_estimate > 0 and excess_1d >= MATERIALITY_POINTS
    later_excesses = {label: results[label].point_estimate - baseline_by_horizon[label] for label in ("2d", "3d", "5d")}
    dwarfing = {label: (val > excess_1d * 2) and (val >= MATERIALITY_POINTS) for label, val in later_excesses.items()}
    not_dwarfed = not any(dwarfing.values())
    print(f"  Horizon 1: significant={r1.significant_at_05} positive={r1.point_estimate>0} "
          f"excess={excess_1d:+.3f} (need >= {MATERIALITY_POINTS}) -> condition 1&2: {cond1_2}")
    print(f"  Later excesses (2d/3d/5d): {later_excesses}, dwarfing: {dwarfing} -> not dwarfed: {not_dwarfed}")
    supported = cond1_2 and not_dwarfed
    print(f"  H_P: {'SUPPORTED' if supported else 'NOT SUPPORTED (falsified at this specification)'}")


if __name__ == "__main__":
    main()
