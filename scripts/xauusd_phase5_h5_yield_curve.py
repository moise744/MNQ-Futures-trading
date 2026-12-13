"""XAU/USD Phase 5 -- Hypothesis H5 (yield-curve-slope change vs. gold
return) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H5_PREREGISTRATION.md`. Nothing here may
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
MACRO_DIR = Path(__file__).resolve().parent.parent / "data" / "external_macro"
WORST_CASE_INFLATION = 1.0


def load_yield_curve_slope() -> pd.Series:
    d10 = pd.read_csv(MACRO_DIR / "fred_dgs10.csv", parse_dates=["observation_date"])
    d2 = pd.read_csv(MACRO_DIR / "fred_dgs2.csv", parse_dates=["observation_date"])
    merged = pd.merge(d10, d2, on="observation_date", how="outer").sort_values("observation_date")
    merged = merged.set_index("observation_date")[["DGS10", "DGS2"]].ffill()
    slope = (merged["DGS10"] - merged["DGS2"]).dropna()
    slope.index = slope.index.tz_localize("UTC")
    return slope


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_monthly = resample(gold_df, "M")[["timestamp", "close", "spread"]]
    print(f"  {len(gold_monthly):,} gold month-end bars")

    print("Loading yield curve slope (FRED DGS10 - DGS2)...")
    slope = load_yield_curve_slope()
    slope_monthly = slope.resample("M").last()
    print(f"  {len(slope_monthly):,} slope month-end observations, "
          f"{slope_monthly.index.min()} -> {slope_monthly.index.max()}")

    # --- Align gold and slope by (year, month) ---
    gold_monthly["ym"] = gold_monthly["timestamp"].dt.to_period("M")
    slope_df = slope_monthly.rename("slope").to_frame()
    slope_df["ym"] = slope_df.index.to_period("M")
    merged = pd.merge(gold_monthly, slope_df[["ym", "slope"]], on="ym", how="inner").sort_values("ym").reset_index(drop=True)
    print(f"  Merged (gold, slope) monthly rows: {len(merged):,}")

    merged["curve_change"] = merged["slope"].diff()
    merged["holding_return"] = merged["close"].shift(-1) - merged["close"]
    merged["entry_spread"] = merged["spread"]
    merged["exit_spread"] = merged["spread"].shift(-1)

    valid = merged.dropna(subset=["curve_change", "holding_return"]).reset_index(drop=True)
    print(f"  Valid (curve_change, holding_return) pairs: {len(valid):,}")
    print(f"  Range: {valid['timestamp'].min()} -> {valid['timestamp'].max()}")

    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(curve_change, gold_holding_return)")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        valid["curve_change"].tolist(), valid["holding_return"].tolist(),
        block_size=3, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}  "
          f"significant={corr_result.significant_at_05}")
    if corr_result.point_estimate > 0:
        print("  Sign: POSITIVE -> supports mechanism (b) steepening-as-reflation")
    else:
        print("  Sign: NEGATIVE -> supports mechanism (a) flattening-as-hedge-demand")

    decision = "FALSIFIED"
    reason = f"Gate 1 p={corr_result.p_value:.4f} >= 0.05"

    if corr_result.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule")
        print("=" * 70)
        corr_sign = np.sign(corr_result.point_estimate)
        trade_side = corr_sign * np.sign(valid["curve_change"])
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
        hypothesis_id="XAU_H5_yield_curve_slope_change",
        description="Correlation between monthly 10Y-2Y yield curve slope change and next-month gold return",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "curve": "DGS10-DGS2"},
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
