"""XAU/USD Phase 5 -- Hypothesis H11 (FOMC announcement-window drift) test.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H11_PREREGISTRATION.md`. Nothing here may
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
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
FOMC_DATES_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fomc_meeting_dates.csv"
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["ny_time"] = to_session_time(df, "America/New_York")
    df["ny_date"] = df["ny_time"].dt.date
    df["ny_hour_min"] = df["ny_time"].dt.hour + df["ny_time"].dt.minute / 60

    fomc_dates = set(pd.read_csv(FOMC_DATES_PATH)["fomc_statement_date"].astype("datetime64[ns]").dt.date)
    print(f"  {len(fomc_dates)} FOMC dates loaded")

    # Window: [13:00, 16:00) NY local time
    in_window = (df["ny_hour_min"] >= 13.0) & (df["ny_hour_min"] < 16.0)
    windowed = df[in_window].copy()
    print(f"  {len(windowed):,} bars fall in the 13:00-16:00 ET window across the sample")

    grouped = windowed.groupby("ny_date").agg(
        window_open=("close", "first"), window_close=("close", "last"),
        entry_spread=("spread", "first"), exit_spread=("spread", "last"),
        weekday=("ny_time", lambda s: s.iloc[0].day_name()),
    )
    grouped["window_return"] = grouped["window_close"] - grouped["window_open"]
    grouped = grouped[grouped["weekday"].isin(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])]
    grouped["is_fomc"] = grouped.index.isin(fomc_dates)

    fomc_returns = grouped.loc[grouped["is_fomc"], "window_return"]
    non_fomc_returns = grouped.loc[~grouped["is_fomc"], "window_return"]
    print(f"  FOMC-day windows found in the corpus: {len(fomc_returns):,} (of {len(fomc_dates)} calendar dates)")
    print(f"  Non-FOMC weekday windows: {len(non_fomc_returns):,}")

    print("\n" + "=" * 70)
    print("GATE 1 -- difference(FOMC window return, non-FOMC window return) -- two-sided")
    print("=" * 70)
    diff_result = block_bootstrap_difference(
        fomc_returns.tolist(), non_fomc_returns.tolist(),
        block_size_a=3, block_size_b=5, n_bootstrap=2000, seed=0,
    )
    print(f"  diff={diff_result.point_estimate:+.4f}  CI=[{diff_result.ci_low:+.4f}, {diff_result.ci_high:+.4f}]  "
          f"p={diff_result.p_value:.4f}  significant={diff_result.significant_at_05}")
    print(f"  mean FOMC-window return={fomc_returns.mean():+.4f}  mean non-FOMC-window return={non_fomc_returns.mean():+.4f}")

    decision = "FALSIFIED"
    reason = f"Gate 1 p={diff_result.p_value:.4f} >= 0.05"

    if diff_result.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule on FOMC days")
        print("=" * 70)
        direction = np.sign(diff_result.point_estimate)
        signed_fomc = direction * fomc_returns
        gate2_result = block_bootstrap_mean(signed_fomc.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        fomc_rows = grouped.loc[grouped["is_fomc"]]
        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(fomc_rows["entry_spread"], fomc_rows["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_worst_case_cost:.4f} points")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_worst_case_cost}")

        if gate2_result.point_estimate > mean_worst_case_cost:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
            reason = f"Gate 1 p={diff_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} exceeds cost {mean_worst_case_cost:.4f}"
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = f"Gate 1 p={diff_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_worst_case_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H11_fomc_window_drift",
        description="FOMC-day 13:00-16:00 ET window return vs matched non-FOMC-weekday window return",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "window_et": "13:00-16:00"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=diff_result.n_observations,
        sharpe_ratio=None,
        return_series=fomc_returns.tolist(),
        return_series_horizon="fomc_window",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
