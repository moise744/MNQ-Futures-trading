"""XAU/USD Phase 5 -- Hypothesis H29 (thin-volume large-move reversion,
Amihud illiquidity) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H29_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).

Dukascopy `volume` is this feed's own indicative activity measure, not
consolidated market-wide volume (RESEARCH_RULES.md 0.3) -- used here only as a
relative (percentile-ranked, trailing-window) measure of THIS feed's own
activity, never treated as true consolidated demand.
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
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
LOOKBACK_DAYS = 252
LARGE_MOVE_PCTL = 0.75
THIN_VOLUME_PCTL = 0.25
HEAVY_VOLUME_PCTL = 0.75
WORST_CASE_INFLATION = 1.0


def causal_percentile_rank(series: pd.Series, window: int) -> pd.Series:
    """Percentile rank of the CURRENT value within the trailing `window`
    observations (including itself), never using future data. Same
    construction as H26's own helper."""
    def _rank(x):
        return (x <= x.iloc[-1]).mean()
    return series.rolling(window, min_periods=window).apply(_rank, raw=False)


def main():
    print(f"Loading XAU/USD {SAMPLE_START} -> {SAMPLE_END}...")
    m1 = load_range(SAMPLE_START, SAMPLE_END)
    daily = resample(m1, "1D")
    print(f"  {len(daily):,} daily bars")

    daily["daily_return"] = daily["close"].diff()
    daily["abs_return_pct"] = causal_percentile_rank(daily["daily_return"].abs(), LOOKBACK_DAYS)
    daily["volume_pct"] = causal_percentile_rank(daily["volume"], LOOKBACK_DAYS)
    daily["next_return"] = daily["daily_return"].shift(-1)
    daily["next_spread"] = daily["spread"].shift(-1)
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
        print("GATE 2 -- cost-net check")
        print("=" * 70)
        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(group_a["spread"], group_a["next_spread"])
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

    log_trial(
        hypothesis_id="XAU_H29_thin_volume_reversion",
        description="Amihud-style thin-volume large-move reversion (trailing 252d causal percentile ranks), 2008-2018, directionally gated",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "lookback_days": LOOKBACK_DAYS,
                     "large_move_pctl": LARGE_MOVE_PCTL, "thin_volume_pctl": THIN_VOLUME_PCTL},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_day",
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
        print(f"  H29 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
