"""XAU/USD Phase 5 -- Hypothesis H19 (JPY carry-unwind proxy vs gold) test.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H19_PREREGISTRATION.md`. Nothing here may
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

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
USDJPY_DIR = Path(__file__).resolve().parent.parent / "xauusd-dukascopy-downloader" / "data" / "processed"
WORST_CASE_INFLATION = 1.0


def load_usdjpy_range(start: str, end: str) -> pd.DataFrame:
    start_ts = pd.Timestamp(start, tz="UTC")
    end_ts = pd.Timestamp(end, tz="UTC") + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
    frames = []
    for year in range(start_ts.year, end_ts.year + 1):
        path = USDJPY_DIR / f"usdjpy_m1_{year}.parquet"
        if not path.exists():
            raise FileNotFoundError(f"Expected compiled USDJPY file not found: {path}")
        frames.append(pd.read_parquet(path))
    df = pd.concat(frames, ignore_index=True)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df = df.sort_values("timestamp").reset_index(drop=True)
    return df[(df["timestamp"] >= start_ts) & (df["timestamp"] <= end_ts)].reset_index(drop=True)


def main():
    print(f"Loading gold and USDJPY {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    jpy_df = load_usdjpy_range(SAMPLE_START, SAMPLE_END)
    print(f"  gold: {len(gold_df):,} bars   usdjpy: {len(jpy_df):,} bars")

    gold_d = resample(gold_df, "D")[["timestamp", "close", "spread"]].rename(columns={"close": "gold_close"})
    jpy_d = (
        jpy_df.set_index("timestamp")["close"]
        .resample("D", label="left", closed="left").last()
        .dropna().rename("jpy_close").reset_index()
    )

    merged = pd.merge(gold_d, jpy_d, on="timestamp", how="inner").sort_values("timestamp").reset_index(drop=True)
    print(f"  Merged daily rows: {len(merged):,}")

    merged["usdjpy_change"] = merged["jpy_close"].diff()
    merged["gold_return"] = merged["gold_close"].diff()
    merged["entry_spread"] = merged["spread"]
    merged["exit_spread"] = merged["spread"].shift(-1)
    valid = merged.dropna(subset=["usdjpy_change", "gold_return"]).reset_index(drop=True)
    print(f"  Valid pairs: {len(valid):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- correlation(usdjpy_change, gold_return) -- requires p<0.05 AND negative")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        valid["usdjpy_change"].tolist(), valid["gold_return"].tolist(),
        block_size=5, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")

    gate1_pass = corr_result.significant_at_05 and corr_result.point_estimate < 0
    if not corr_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={corr_result.p_value:.4f} >= 0.05"
    elif corr_result.point_estimate >= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={corr_result.p_value:.4f} < 0.05 but r={corr_result.point_estimate:+.4f} is NOT negative"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule")
        print("=" * 70)
        trade_side = -np.sign(valid["usdjpy_change"])
        signed_return = trade_side * valid["gold_return"]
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

    log_trial(
        hypothesis_id="XAU_H19_jpy_carry_unwind_proxy",
        description="Contemporaneous correlation between daily USDJPY change and gold return (carry-unwind proxy), directionally gated",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "proxy": "USDJPY"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=valid["gold_return"].tolist(),
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
