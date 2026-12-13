"""XAU/USD Phase 5 -- Hypothesis H15 (FOMC initial-reaction continuation
vs. reversal) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H15_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
FOMC_DATES_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fomc_meeting_dates.csv"
WORST_CASE_INFLATION = 1.0


def price_at(df_by_date_time: pd.DataFrame, date, hour_min: float) -> float | None:
    day = df_by_date_time[df_by_date_time["ny_date"] == date]
    at_or_after = day[day["ny_hour_min"] >= hour_min]
    if at_or_after.empty:
        return None
    return at_or_after.iloc[0]


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["ny_time"] = to_session_time(df, "America/New_York")
    df["ny_date"] = df["ny_time"].dt.date
    df["ny_hour_min"] = df["ny_time"].dt.hour + df["ny_time"].dt.minute / 60

    fomc_dates = sorted(pd.read_csv(FOMC_DATES_PATH)["fomc_statement_date"].astype("datetime64[ns]").dt.date)
    print(f"  {len(fomc_dates)} FOMC dates loaded")

    rows = []
    for d in fomc_dates:
        p_1400 = price_at(df, d, 14.0)
        p_1415 = price_at(df, d, 14.25)
        p_1500 = price_at(df, d, 15.0)
        if p_1400 is None or p_1415 is None or p_1500 is None:
            continue
        rows.append({
            "date": d,
            "initial_move": p_1415["close"] - p_1400["close"],
            "continuation_move": p_1500["close"] - p_1415["close"],
            "entry_spread": p_1415["spread"],
            "exit_spread": p_1500["spread"],
        })
    events = pd.DataFrame(rows)
    print(f"  Valid FOMC events with all three timestamps present: {len(events):,} (of {len(fomc_dates)})")

    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(initial_move, continuation_move) -- two-sided, sign not presupposed")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        events["initial_move"].tolist(), events["continuation_move"].tolist(),
        block_size=3, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")
    if corr_result.point_estimate > 0:
        print("  Sign: POSITIVE -> supports CONTINUATION")
    else:
        print("  Sign: NEGATIVE -> supports REVERSAL")

    decision = "FALSIFIED"
    reason = f"Gate 1 p={corr_result.p_value:.4f} >= 0.05"

    if corr_result.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule")
        print("=" * 70)
        corr_sign = np.sign(corr_result.point_estimate)
        trade_side = corr_sign * np.sign(events["initial_move"])
        signed_return = trade_side * events["continuation_move"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(events["entry_spread"], events["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_worst_case_cost:.4f}")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_worst_case_cost}")

        if gate2_result.point_estimate > mean_worst_case_cost:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
            reason = f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} exceeds cost {mean_worst_case_cost:.4f}"
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_worst_case_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason} (n={len(events)} -- a structural ceiling, disclosed in advance)")

    log_trial(
        hypothesis_id="XAU_H15_fomc_initial_reaction_continuation",
        description="Correlation between FOMC initial reaction (14:00-14:15 ET) and continuation (14:15-15:00 ET) moves",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "initial_window": "14:00-14:15 ET", "continuation_window": "14:15-15:00 ET"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=events["continuation_move"].tolist(),
        return_series_horizon="fomc_continuation",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
