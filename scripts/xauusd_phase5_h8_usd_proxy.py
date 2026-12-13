"""XAU/USD Phase 5 -- Hypothesis H8 (lagged USD-strength proxy vs. gold
return) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H8_PREREGISTRATION.md`, including the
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
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
EURUSD_DIR = Path(__file__).resolve().parent.parent / "xauusd-dukascopy-downloader" / "data" / "processed"
WORST_CASE_INFLATION = 1.0


def load_eurusd_range(start: str, end: str) -> pd.DataFrame:
    start_ts = pd.Timestamp(start, tz="UTC")
    end_ts = pd.Timestamp(end, tz="UTC") + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
    frames = []
    for year in range(start_ts.year, end_ts.year + 1):
        path = EURUSD_DIR / f"eurusd_m1_{year}.parquet"
        if not path.exists():
            raise FileNotFoundError(f"Expected compiled EURUSD file not found: {path}")
        frames.append(pd.read_parquet(path))
    df = pd.concat(frames, ignore_index=True)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df = df.sort_values("timestamp").reset_index(drop=True)
    return df[(df["timestamp"] >= start_ts) & (df["timestamp"] <= end_ts)].reset_index(drop=True)


def main():
    print(f"Loading gold and EURUSD {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    eur_df = load_eurusd_range(SAMPLE_START, SAMPLE_END)
    print(f"  gold: {len(gold_df):,} bars   eurusd: {len(eur_df):,} bars")

    gold_d = resample(gold_df, "D")[["timestamp", "close", "spread"]].rename(columns={"close": "gold_close"})
    # EURUSD was downloaded bid-only (no spread column, used only as a signal input, not a traded leg) --
    # resample directly rather than via engine.xauusd_corpus.resample, which assumes the spread/volume schema.
    eur_d = (
        eur_df.set_index("timestamp")["close"]
        .resample("D", label="left", closed="left").last()
        .dropna().rename("eur_close").reset_index()
    )

    merged = pd.merge(gold_d, eur_d, on="timestamp", how="inner").sort_values("timestamp").reset_index(drop=True)
    print(f"  Merged daily rows: {len(merged):,}")

    merged["usd_proxy_change"] = -(np.log(merged["eur_close"]) - np.log(merged["eur_close"].shift(1)))
    merged["holding_return"] = merged["gold_close"].shift(-1) - merged["gold_close"]
    merged["entry_spread"] = merged["spread"]
    merged["exit_spread"] = merged["spread"].shift(-1)

    valid = merged.dropna(subset=["usd_proxy_change", "holding_return"]).reset_index(drop=True)
    print(f"  Valid pairs: {len(valid):,}  Range: {valid['timestamp'].min()} -> {valid['timestamp'].max()}")

    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(usd_proxy_change[t], gold_holding_return[t]) -- requires p<0.05 AND negative sign")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        valid["usd_proxy_change"].tolist(), valid["holding_return"].tolist(),
        block_size=5, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")

    gate1_pass = corr_result.significant_at_05 and corr_result.point_estimate < 0
    if not corr_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={corr_result.p_value:.4f} >= 0.05"
    elif corr_result.point_estimate >= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={corr_result.p_value:.4f} < 0.05 but r={corr_result.point_estimate:+.4f} is POSITIVE, opposite the predicted direction"
    else:
        decision, reason = None, None

    if gate1_pass:
        print("  Gate 1 PASSES.")
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule: trade_side = -sign(usd_proxy_change)")
        print("=" * 70)
        trade_side = -np.sign(valid["usd_proxy_change"])
        signed_return = trade_side * valid["holding_return"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=5, n_bootstrap=2000, seed=0)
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
            reason = f"Gate 1 r={corr_result.point_estimate:+.4f} p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} exceeds cost {mean_worst_case_cost:.4f}"
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = f"Gate 1 r={corr_result.point_estimate:+.4f} p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_worst_case_cost:.4f}"
    else:
        print(f"  Gate 1 FAILS: {reason}")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H8_usd_proxy_lagged",
        description="Lagged EURUSD-based USD-strength proxy vs next-day gold return, directionally gated (negative predicted)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "proxy": "EURUSD (single-pair)"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=valid["holding_return"].tolist(),
        return_series_horizon="1_day",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
