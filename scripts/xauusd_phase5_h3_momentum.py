"""XAU/USD Phase 5 -- Hypothesis H3 (12-month/1-month time-series momentum)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H3_PREREGISTRATION.md`. Nothing here may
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
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2003-05-05"
SAMPLE_END = "2018-12-31"
LOOKBACK_MONTHS = 12
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END} (full development block, not liquidity-restricted -- see pre-registration Section 5)...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    print(f"  {len(df):,} bars loaded")

    monthly = resample(df, "M")
    print(f"  Resampled to {len(monthly):,} month-end bars")

    monthly["lookback_return"] = monthly["close"] - monthly["close"].shift(LOOKBACK_MONTHS)
    monthly["holding_return"] = monthly["close"].shift(-1) - monthly["close"]
    monthly["entry_spread"] = monthly["spread"]
    monthly["exit_spread"] = monthly["spread"].shift(-1)

    valid = monthly.dropna(subset=["lookback_return", "holding_return"]).reset_index(drop=True)
    print(f"  Valid (lookback, holding) pairs after {LOOKBACK_MONTHS}-month burn-in and 1-month lead-out: {len(valid):,}")
    print(f"  Range: {valid['timestamp'].min()} -> {valid['timestamp'].max()}")

    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(lookback_return, holding_return)")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        valid["lookback_return"].tolist(), valid["holding_return"].tolist(),
        block_size=3, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}  "
          f"significant={corr_result.significant_at_05}")
    if corr_result.point_estimate > 0:
        print("  Sign: POSITIVE -> momentum/continuation (the literature's own expected sign)")
    else:
        print("  Sign: NEGATIVE -> mean-reversion (would be an unexpected finding for TSM)")

    decision = "FALSIFIED"
    reason = f"Gate 1 p={corr_result.p_value:.4f} >= 0.05"

    if corr_result.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule")
        print("=" * 70)
        corr_sign = np.sign(corr_result.point_estimate)
        trade_side = corr_sign * np.sign(valid["lookback_return"])
        signed_return = trade_side * valid["holding_return"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  "
              f"CI=[{gate2_result.ci_low:+.4f}, {gate2_result.ci_high:+.4f}]  p={gate2_result.p_value:.4f}")

        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(valid["entry_spread"], valid["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_worst_case_cost:.4f} points")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_worst_case_cost}")

        if gate2_result.point_estimate > mean_worst_case_cost:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
            reason = (f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} "
                      f"exceeds cost {mean_worst_case_cost:.4f}")
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = (f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} "
                      f"does not exceed cost {mean_worst_case_cost:.4f}")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H3_12m1m_time_series_momentum",
        description="12-month lookback / 1-month holding time-series momentum, literature's canonical convention",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "lookback_months": LOOKBACK_MONTHS},
        fold_or_split="development_2003_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=valid["holding_return"].tolist(),
        return_series_horizon="1_month",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
