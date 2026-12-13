"""Phase 5 -- Hypothesis Y (weekly return short-term reversal) test on MNQ.
Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_Y_PREREGISTRATION.md`. Reuses XAU/USD Hypothesis
H33's own construction. Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation
from engine.variant_budget import log_trial

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2023, 12, 31)
BLOCK_SIZE = 4
MATERIALITY_FLOOR = 2.0


def main():
    print(f"Loading MNQ continuous front-month {SAMPLE_START} -> {SAMPLE_END}, resampling to weekly...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    weekly = minute.resample("1W").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    print(f"  {len(weekly):,} weekly bars")

    weekly["week_ret"] = weekly["close"].diff()
    weekly["lag1_ret"] = weekly["week_ret"].shift(1)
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
        mean_edge = events["signed_edge_return"].mean()
        print("\n" + "=" * 70)
        print(f"GATE 2 -- materiality floor check ({MATERIALITY_FLOOR}pt)")
        print("=" * 70)
        print(f"  mean {mean_edge:.4f} vs floor {MATERIALITY_FLOOR}")
        if mean_edge > MATERIALITY_FLOOR:
            decision, reason = "SUPPORTED", f"p={result.p_value:.4f}, mean {mean_edge:.4f} exceeds the {MATERIALITY_FLOOR}pt floor"
        else:
            decision, reason = "NOT SUPPORTED", f"p={result.p_value:.4f}, mean {mean_edge:.4f} does not exceed the {MATERIALITY_FLOOR}pt floor"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    trial = log_trial(
        hypothesis_id="H_Y_weekly_short_term_reversal",
        description="Weekly return short-term reversal (lag-1-week correlation), full 2020-2023 development "
                    "block, directionally gated for reversal -- MNQ analog of XAU/USD Hypothesis H33",
        parameters={"sample_start": str(SAMPLE_START), "sample_end": str(SAMPLE_END), "block_size": BLOCK_SIZE,
                     "materiality_floor": MATERIALITY_FLOOR},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_week",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
