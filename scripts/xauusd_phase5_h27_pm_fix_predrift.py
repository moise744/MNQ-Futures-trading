"""XAU/USD Phase 5 -- Hypothesis H27 (LBMA PM Gold Fix pre-fix drift) test.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H27_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2004-01-01"
SAMPLE_END = "2015-03-19"  # day before the LBMA Gold Price electronic-auction reform
WORST_CASE_INFLATION = 1.0  # matches prior hypotheses' Gate 2 convention (e.g. H26)


def _pivot_clock_time(df: pd.DataFrame, hm_target: int) -> pd.DataFrame:
    """For each London calendar date, the OPEN price and spread of the one
    minute bar whose London-local wall-clock time equals `hm_target`
    (e.g. 1430 for 14:30). Duplicate-safe (keeps first occurrence)."""
    sub = df[df["hm"] == hm_target][["date", "open", "spread"]].drop_duplicates("date")
    return sub.set_index("date")


def main():
    print(f"Loading XAU/USD {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["london_time"] = to_session_time(df, "Europe/London")
    df["date"] = df["london_time"].dt.date
    df["hm"] = df["london_time"].dt.hour * 100 + df["london_time"].dt.minute
    print(f"  {len(df):,} minute bars loaded")

    t1430 = _pivot_clock_time(df, 1430)
    t1500 = _pivot_clock_time(df, 1500)
    t1530 = _pivot_clock_time(df, 1530)

    events = t1430[["open", "spread"]].join(
        t1500[["open", "spread"]], how="inner", lsuffix="_1430", rsuffix="_1500"
    )
    events = events.join(t1530[["open"]].rename(columns={"open": "open_1530"}), how="left")
    events = events.dropna(subset=["open_1430", "open_1500"])

    events["pre_fix_return"] = events["open_1500"] - events["open_1430"]
    events["signed_edge_return"] = -events["pre_fix_return"]
    events["post_fix_return"] = events["open_1530"] - events["open_1500"]

    print(f"  Valid London trading days with both 14:30 and 15:00 bars: {len(events):,}")
    print(f"  (of which also have a 15:30 bar for the descriptive post-fix check: "
          f"{events['open_1530'].notna().sum():,})")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- mean(signed_edge_return) -- requires p<0.05 AND positive")
    print("=" * 70)
    result = block_bootstrap_mean(
        events["signed_edge_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0
    )
    print(f"  n={result.n_observations}  mean={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")

    logged_series = events["signed_edge_return"].tolist()
    if not result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={result.p_value:.4f} < 0.05 but mean is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- cost-net check")
        print("=" * 70)
        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(events["spread_1430"], events["spread_1500"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {result.point_estimate > mean_cost}")
        if result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"p={result.p_value:.4f}, mean {result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={result.p_value:.4f}, mean {result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DESCRIPTIVE ONLY -- post-fix window (15:00 -> 15:30), NOT a gated test")
    print("=" * 70)
    post = events["post_fix_return"].dropna()
    if len(post) >= 3:
        post_result = block_bootstrap_mean(post.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={post_result.n_observations}  mean={post_result.point_estimate:+.4f}  "
              f"CI=[{post_result.ci_low:+.4f}, {post_result.ci_high:+.4f}]  p={post_result.p_value:.4f}")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H27_pm_fix_predrift",
        description="LBMA PM Gold Fix (15:00 London) pre-fix 30min drift, 2004-2015 pre-reform sample, directionally gated",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "window": "14:30-15:00 London"},
        fold_or_split="development_2004_2015pre_reform",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="30_min",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    if len(logged_series) >= 3 and np.std(logged_series) > 0:
        dsr = deflated_sharpe_ratio(logged_series, trial_sharpes, n_trials=n_trials)
        print(f"  H27 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
