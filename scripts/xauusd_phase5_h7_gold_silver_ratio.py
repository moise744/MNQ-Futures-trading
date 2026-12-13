"""XAU/USD Phase 5 -- Hypothesis H7 (gold/silver ratio mean-reversion)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H7_PREREGISTRATION.md`, including the
H4-derived sign-gate. Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.xauusd_corpus import load_range, resample

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
BASELINE_MONTHS = 24
SILVER_DIR = Path(__file__).resolve().parent.parent / "xauusd-dukascopy-downloader" / "data" / "processed"


def load_silver_range(start: str, end: str) -> pd.DataFrame:
    start_ts = pd.Timestamp(start, tz="UTC")
    end_ts = pd.Timestamp(end, tz="UTC") + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
    years = range(start_ts.year, end_ts.year + 1)
    frames = []
    for year in years:
        path = SILVER_DIR / f"xagusd_m1_{year}.parquet"
        if not path.exists():
            raise FileNotFoundError(f"Expected compiled XAGUSD file not found: {path}")
        frames.append(pd.read_parquet(path))
    df = pd.concat(frames, ignore_index=True)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df = df.sort_values("timestamp").reset_index(drop=True)
    return df[(df["timestamp"] >= start_ts) & (df["timestamp"] <= end_ts)].reset_index(drop=True)


def main():
    print(f"Loading gold and silver {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    silver_df = load_silver_range(SAMPLE_START, SAMPLE_END)
    print(f"  gold: {len(gold_df):,} bars   silver: {len(silver_df):,} bars")

    gold_m = resample(gold_df, "M")[["timestamp", "close", "spread"]].rename(
        columns={"close": "gold_close", "spread": "gold_spread"})
    silver_m = resample(silver_df, "M")[["timestamp", "close", "spread"]].rename(
        columns={"close": "silver_close", "spread": "silver_spread"})

    merged = pd.merge(gold_m, silver_m, on="timestamp", how="inner").sort_values("timestamp").reset_index(drop=True)
    print(f"  Merged monthly rows: {len(merged):,}")

    merged["log_ratio"] = np.log(merged["gold_close"]) - np.log(merged["silver_close"])
    merged["baseline"] = merged["log_ratio"].shift(1).rolling(BASELINE_MONTHS, min_periods=BASELINE_MONTHS).mean()
    merged["deviation"] = merged["log_ratio"] - merged["baseline"]
    merged["log_ratio_change"] = merged["log_ratio"].shift(-1) - merged["log_ratio"]

    valid = merged.dropna(subset=["deviation", "log_ratio_change"]).reset_index(drop=True)
    print(f"  Valid pairs after {BASELINE_MONTHS}-month baseline burn-in: {len(valid):,}")
    print(f"  Range: {valid['timestamp'].min()} -> {valid['timestamp'].max()}")

    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(deviation, log_ratio_change) -- requires p<0.05 AND negative sign")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        valid["deviation"].tolist(), valid["log_ratio_change"].tolist(),
        block_size=3, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")

    gate1_pass = corr_result.significant_at_05 and corr_result.point_estimate < 0
    if not corr_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={corr_result.p_value:.4f} >= 0.05"
    elif corr_result.point_estimate >= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={corr_result.p_value:.4f} < 0.05 but r={corr_result.point_estimate:+.4f} is POSITIVE, opposite the predicted reversion direction"
    else:
        decision, reason = None, None

    if gate1_pass:
        print("  Gate 1 PASSES.")
        print("\n" + "=" * 70)
        print("GATE 2 -- implied pairs-trade return vs. two-legged cost")
        print("=" * 70)
        trade_side = -np.sign(valid["deviation"])
        realized = trade_side * valid["log_ratio_change"]
        gate2_result = block_bootstrap_mean(realized.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.6f}  "
              f"CI=[{gate2_result.ci_low:+.6f}, {gate2_result.ci_high:+.6f}]  p={gate2_result.p_value:.4f}")

        gold_spread_pct = valid["gold_spread"] / valid["gold_close"]
        silver_spread_pct = valid["silver_spread"] / valid["silver_close"]
        cost_pct = 2 * (gold_spread_pct + silver_spread_pct)  # round-trip, two legs
        mean_cost = float(cost_pct.mean())
        print(f"  mean two-legged round-trip cost = {mean_cost:.6f} (relative/fractional units)")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_cost}")

        if gate2_result.point_estimate > mean_cost:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
            reason = f"Gate 1 r={corr_result.point_estimate:+.4f} p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.6f} exceeds cost {mean_cost:.6f}"
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = f"Gate 1 r={corr_result.point_estimate:+.4f} p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.6f} does not exceed cost {mean_cost:.6f}"
    else:
        print(f"  Gate 1 FAILS: {reason}")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from engine.xauusd_variant_budget import log_trial
    log_trial(
        hypothesis_id="XAU_H7_gold_silver_ratio_reversion",
        description="Gold/silver log-ratio deviation-from-24m-baseline vs subsequent ratio change, directionally gated (negative predicted)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "baseline_months": BASELINE_MONTHS},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=valid["log_ratio_change"].tolist(),
        return_series_horizon="1_month",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
