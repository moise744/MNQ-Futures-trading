"""XAU/USD Phase 5 -- Hypothesis H24 (lagged crude oil -> gold, inflation-
hedge channel) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H24_PREREGISTRATION.md`. Nothing here may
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

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
OIL_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dcoilwtico.csv"
WORST_CASE_INFLATION = 1.0


def load_oil() -> pd.Series:
    d = pd.read_csv(OIL_PATH, parse_dates=["observation_date"])
    s = d.set_index("observation_date")["DCOILWTICO"].ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "close", "spread"]]
    print(f"  {len(gold_daily):,} gold daily bars")

    print("Loading WTI crude oil (FRED DCOILWTICO)...")
    oil = load_oil()
    oil_daily = oil.resample("D").last().dropna()
    print(f"  {len(oil_daily):,} oil daily observations, {oil_daily.index.min()} -> {oil_daily.index.max()}")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    oil_df = oil_daily.rename("oil_close").to_frame()
    oil_df["date"] = oil_df.index.normalize()
    merged = pd.merge(gold_daily, oil_df[["date", "oil_close"]], on="date", how="inner").sort_values("date").reset_index(drop=True)
    print(f"  Merged rows: {len(merged):,}")

    merged["oil_return"] = merged["oil_close"].diff()
    merged["oil_return_lag1"] = merged["oil_return"].shift(1)
    merged["gold_return"] = merged["close"].diff()
    merged["entry_spread"] = merged["spread"]
    merged["exit_spread"] = merged["spread"].shift(-1)
    valid = merged.dropna(subset=["oil_return_lag1", "gold_return"]).reset_index(drop=True)
    print(f"  Valid pairs: {len(valid):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- correlation(oil_return_lag1, gold_return) -- requires p<0.05 AND positive")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        valid["oil_return_lag1"].tolist(), valid["gold_return"].tolist(),
        block_size=5, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")

    gate1_pass = corr_result.significant_at_05 and corr_result.point_estimate > 0
    signed_return_series = None
    if not corr_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={corr_result.p_value:.4f} >= 0.05"
    elif corr_result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={corr_result.p_value:.4f} < 0.05 but r={corr_result.point_estimate:+.4f} is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule")
        print("=" * 70)
        trade_side = np.sign(valid["oil_return_lag1"])
        signed_return = trade_side * valid["gold_return"]
        signed_return_series = signed_return.tolist()
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=5, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        cost_valid = valid.dropna(subset=["exit_spread"])
        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(cost_valid["entry_spread"], cost_valid["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_cost}")

        if gate2_result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"p={corr_result.p_value:.4f}, mean {gate2_result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={corr_result.p_value:.4f}, mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    logged_series = signed_return_series if signed_return_series is not None else valid["gold_return"].tolist()
    log_trial(
        hypothesis_id="XAU_H24_lagged_oil_gold_inflation_hedge",
        description="Lagged WTI crude oil return vs next-day gold return (inflation-hedge channel), directionally gated, sourced from fresh WebSearch discovery",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "proxy": "DCOILWTICO"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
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
        print(f"  H24 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
