"""XAU/USD Phase 5 -- Hypothesis H33 (weekly return short-term reversal)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H33_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2003-05-05"
SAMPLE_END = "2018-12-31"
BLOCK_SIZE = 4
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading XAU/USD {SAMPLE_START} -> {SAMPLE_END}, resampling to weekly...")
    m1 = load_range(SAMPLE_START, SAMPLE_END)
    weekly = resample(m1, "1W")
    print(f"  {len(weekly):,} weekly bars")

    weekly["week_ret"] = weekly["close"].diff()
    weekly["lag1_ret"] = weekly["week_ret"].shift(1)
    weekly["next_spread"] = weekly["spread"]
    weekly["prev_spread"] = weekly["spread"].shift(1)
    events = weekly.dropna(subset=["week_ret", "lag1_ret"]).reset_index(drop=True)
    print(f"  Valid weekly observations (lag+current pair): {len(events):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- correlation(lag1_ret, week_ret) -- requires p<0.05 AND NEGATIVE (reversal)")
    print("=" * 70)
    result = block_bootstrap_correlation(
        events["lag1_ret"].tolist(), events["week_ret"].tolist(),
        block_size=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"  n={result.n_observations}  r={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")

    significant = result.p_value < 0.05
    correctly_signed = result.point_estimate < 0
    events["signed_edge_return"] = -np.sign(events["lag1_ret"]) * events["week_ret"]
    logged_series = events["signed_edge_return"].tolist()

    if not significant:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif not correctly_signed:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={result.p_value:.4f} < 0.05 but r is NOT negative"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- cost-net check")
        print("=" * 70)
        best_case = np.array([
            round_trip_spread_cost_points(e, x) if pd.notna(e) and pd.notna(x) else np.nan
            for e, x in zip(events["prev_spread"], events["next_spread"])
        ])
        best_case = best_case[~np.isnan(best_case)]
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        mean_edge = events["signed_edge_return"].mean()
        print(f"  mean signed edge return = {mean_edge:.4f}")
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {mean_edge > mean_cost}")
        if mean_edge > mean_cost:
            decision, reason = "CATEGORY C", f"p={result.p_value:.4f}, mean {mean_edge:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={result.p_value:.4f}, mean {mean_edge:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H33_weekly_short_term_reversal",
        description="Weekly return short-term reversal (lag-1-week correlation), full 2003-2018 development "
                    "block, directionally gated for reversal per the classic short-horizon literature",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "block_size": BLOCK_SIZE,
                     "resample_rule": "1W"},
        fold_or_split="development_2003_2018",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_week",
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
        print(f"  H33 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
