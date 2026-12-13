"""XAU/USD Phase 5 -- Hypothesis H10 (day-of-week effect, with a built-in
confound check) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H10_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
BONFERRONI_THRESHOLD = 0.01  # 0.05 / 5
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    daily = resample(df, "D")[["timestamp", "close", "spread"]].reset_index(drop=True)
    print(f"  {len(daily):,} daily bars")

    # BUG CAUGHT AND FIXED (2026-08-10, before any decision was drawn): the shared
    # `xauusd_sessions.day_of_week` helper converts each timestamp to America/New_York local time
    # before taking the day name -- correct for genuinely intraday/session-level use, but WRONG here,
    # where `timestamp` is already a UTC-daily-resampled bar (label="left" -> UTC midnight). Converting
    # UTC midnight to NY time shifts it to the PREVIOUS NY calendar day, systematically relabeling every
    # Friday bar as Thursday and leaving the "Friday" bucket empty -- caught immediately via the resulting
    # crash (empty sample) and the visibly inflated Thursday mean, before any result was trusted (this
    # project's own "verify via boundary case" discipline, applied live). Fixed by using the daily bar's
    # own UTC calendar date directly -- a stated, disclosed convention (UTC trading day, not NY trading
    # day), not a silently different definition from what the pre-registration described.
    daily["dow"] = daily["timestamp"].dt.day_name()
    daily["daily_return"] = daily["close"].diff()
    daily["entry_spread"] = daily["spread"]
    daily["exit_spread"] = daily["spread"].shift(-1)
    valid = daily.dropna(subset=["daily_return"]).reset_index(drop=True)
    print("\nDay-of-week bar counts:")
    print(valid["dow"].value_counts().reindex(WEEKDAYS).to_string())

    print("\n" + "=" * 70)
    print(f"GATE 1 -- five weekday tests, Bonferroni threshold p < {BONFERRONI_THRESHOLD}")
    print("=" * 70)
    results = {}
    for day in WEEKDAYS:
        on_day = valid.loc[valid["dow"] == day, "daily_return"]
        other = valid.loc[valid["dow"] != day, "daily_return"]
        res = block_bootstrap_difference(on_day.tolist(), other.tolist(), block_size_a=3, block_size_b=3,
                                          n_bootstrap=2000, seed=0)
        results[day] = res
        clears = res.p_value < BONFERRONI_THRESHOLD
        print(f"  {day:10s}: n={len(on_day):4d}  mean={on_day.mean():+.4f}  diff_vs_rest={res.point_estimate:+.4f}  "
              f"p={res.p_value:.4f}  clears_bonferroni={clears}")

    days_clearing = [d for d in WEEKDAYS if results[d].p_value < BONFERRONI_THRESHOLD]
    print(f"\nDays clearing Bonferroni threshold: {days_clearing if days_clearing else '(none)'}")

    decision, reason = None, None
    if len(days_clearing) == 0:
        decision = "FALSIFIED"
        reason = f"0 of 5 weekdays clear p<{BONFERRONI_THRESHOLD} -- no day-of-week effect detected"
    elif len(days_clearing) > 1:
        decision = "FALSIFIED (confound flagged)"
        reason = (f"{len(days_clearing)} of 5 weekdays clear p<{BONFERRONI_THRESHOLD} ({days_clearing}) -- "
                  f"pattern consistent with a generic, non-day-specific effect, exactly the confound pattern "
                  f"this pre-registration was built to catch (per the MNQ-track OpEx precedent). No day proceeds to Gate 2.")
    else:
        day = days_clearing[0]
        print(f"\n" + "=" * 70)
        print(f"GATE 2 -- single isolated day clearing Bonferroni correction: {day}")
        print("=" * 70)
        on_day = valid[valid["dow"] == day]
        gate2_result = block_bootstrap_mean(on_day["daily_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  "
              f"CI=[{gate2_result.ci_low:+.4f}, {gate2_result.ci_high:+.4f}]")

        day_cost = on_day.dropna(subset=["exit_spread"])
        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(day_cost["entry_spread"], day_cost["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_worst_case_cost:.4f} points")
        signed_return = abs(gate2_result.point_estimate) if gate2_result.point_estimate > 0 else -abs(gate2_result.point_estimate)
        exceeds = abs(gate2_result.point_estimate) > mean_worst_case_cost and gate2_result.point_estimate > 0
        print(f"  Exceeds cost? {exceeds}")

        if exceeds:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
        reason = f"{day} isolated, mean={gate2_result.point_estimate:.4f}, cost={mean_worst_case_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H10_day_of_week",
        description="Five-weekday return-difference test with Bonferroni correction and built-in confound check",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "bonferroni_threshold": BONFERRONI_THRESHOLD},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=len(valid),
        sharpe_ratio=None,
        return_series=valid["daily_return"].tolist(),
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
