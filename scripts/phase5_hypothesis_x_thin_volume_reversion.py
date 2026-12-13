"""Phase 5 -- Hypothesis X (thin-volume large-move reversion, Amihud
illiquidity) test on MNQ. Implements EXACTLY the frozen pre-registration in
`reports/PHASE5_HYPOTHESIS_X_PREREGISTRATION.md`. Reuses XAU/USD Hypothesis
H29's own construction, adapted for MNQ's own (non-caveated, consolidated
exchange) volume data. Nothing here may be adjusted based on the result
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
from engine.features.significance import block_bootstrap_mean
from engine.variant_budget import log_trial

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2023, 12, 31)
LOOKBACK_DAYS = 252
LARGE_MOVE_PCTL = 0.75
THIN_VOLUME_PCTL = 0.25
HEAVY_VOLUME_PCTL = 0.75
MATERIALITY_FLOOR = 2.0


def causal_percentile_rank(series: pd.Series, window: int) -> pd.Series:
    """Percentile rank of the CURRENT value within the trailing `window`
    observations (including itself), never using future data."""
    def _rank(x):
        return (x <= x.iloc[-1]).mean()
    return series.rolling(window, min_periods=window).apply(_rank, raw=False)


def main():
    print(f"Loading MNQ continuous front-month {SAMPLE_START} -> {SAMPLE_END}...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    daily = minute.resample("1D").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    ).dropna()
    print(f"  {len(daily):,} daily bars")

    daily["daily_return"] = daily["close"].diff()
    daily["abs_return_pct"] = causal_percentile_rank(daily["daily_return"].abs(), LOOKBACK_DAYS)
    daily["volume_pct"] = causal_percentile_rank(daily["volume"], LOOKBACK_DAYS)
    daily["next_return"] = daily["daily_return"].shift(-1)
    daily = daily.dropna(subset=["abs_return_pct", "volume_pct", "next_return"]).reset_index(drop=True)

    group_a = daily[(daily["abs_return_pct"] >= LARGE_MOVE_PCTL) & (daily["volume_pct"] <= THIN_VOLUME_PCTL)].copy()
    group_b = daily[(daily["abs_return_pct"] >= LARGE_MOVE_PCTL) & (daily["volume_pct"] >= HEAVY_VOLUME_PCTL)].copy()

    group_a["signed_edge_return"] = -np.sign(group_a["daily_return"]) * group_a["next_return"]
    group_b["signed_edge_return"] = -np.sign(group_b["daily_return"]) * group_b["next_return"]

    print(f"  Group A (thin-volume large move): {len(group_a):,} events")
    print(f"  Group B (heavy-volume large move, descriptive comparison only): {len(group_b):,} events")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY, Group A) -- mean(signed_edge_return) -- requires p<0.05 AND positive")
    print("=" * 70)
    result = block_bootstrap_mean(group_a["signed_edge_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
    print(f"  n={result.n_observations}  mean={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")

    logged_series = group_a["signed_edge_return"].tolist()
    if not result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={result.p_value:.4f} < 0.05 but mean is NOT positive"
    else:
        print("\n" + "=" * 70)
        print(f"GATE 2 -- materiality floor check ({MATERIALITY_FLOOR}pt)")
        print("=" * 70)
        print(f"  mean {result.point_estimate:.4f} vs floor {MATERIALITY_FLOOR}")
        if result.point_estimate > MATERIALITY_FLOOR:
            decision, reason = "SUPPORTED", f"p={result.p_value:.4f}, mean {result.point_estimate:.4f} exceeds the {MATERIALITY_FLOOR}pt floor"
        else:
            decision, reason = "NOT SUPPORTED", f"p={result.p_value:.4f}, mean {result.point_estimate:.4f} does not exceed the {MATERIALITY_FLOOR}pt floor"

    print("\n" + "=" * 70)
    print("DESCRIPTIVE ONLY -- Group B (heavy-volume large move), NOT a gated test")
    print("=" * 70)
    if len(group_b) >= 3:
        b_result = block_bootstrap_mean(group_b["signed_edge_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={b_result.n_observations}  mean={b_result.point_estimate:+.4f}  "
              f"CI=[{b_result.ci_low:+.4f}, {b_result.ci_high:+.4f}]  p={b_result.p_value:.4f}")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    trial = log_trial(
        hypothesis_id="H_X_thin_volume_reversion",
        description="Amihud-style thin-volume large-move reversion (trailing 252d causal percentile ranks), "
                    "2020-2023, directionally gated -- MNQ analog of XAU/USD Hypothesis H29 with non-caveated "
                    "consolidated exchange volume",
        parameters={"sample_start": str(SAMPLE_START), "sample_end": str(SAMPLE_END), "lookback_days": LOOKBACK_DAYS,
                     "large_move_pctl": LARGE_MOVE_PCTL, "thin_volume_pctl": THIN_VOLUME_PCTL,
                     "materiality_floor": MATERIALITY_FLOOR},
        fold_or_split="2020-2023 development block",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_day",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
