"""XAU/USD Phase 5 -- Hypothesis H39 (NYSE cash-open pre/post return
relationship) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H39_PREREGISTRATION.md`. Nothing here may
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
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
WORST_CASE_INFLATION = 1.0


def _pivot_clock_time(df: pd.DataFrame, hm_target: int) -> pd.DataFrame:
    sub = df[df["hm"] == hm_target][["date", "open", "spread"]].drop_duplicates("date")
    return sub.set_index("date")


def main():
    print(f"Loading XAU/USD {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["ny_time"] = to_session_time(df, "America/New_York")
    df["date"] = df["ny_time"].dt.date
    df["hm"] = df["ny_time"].dt.hour * 100 + df["ny_time"].dt.minute
    print(f"  {len(df):,} minute bars loaded")

    t0900 = _pivot_clock_time(df, 900)
    t0930 = _pivot_clock_time(df, 930)
    t1000 = _pivot_clock_time(df, 1000)

    events = t0900[["open", "spread"]].join(
        t0930[["open", "spread"]], how="inner", lsuffix="_0900", rsuffix="_0930"
    )
    events = events.join(t1000[["open", "spread"]].rename(
        columns={"open": "open_1000", "spread": "spread_1000"}), how="inner")
    events = events.dropna(subset=["open_0900", "open_0930", "open_1000"])

    events["pre_open_ret"] = events["open_0930"] - events["open_0900"]
    events["post_open_ret"] = events["open_1000"] - events["open_0930"]
    print(f"  Valid NY trading days with 09:00/09:30/10:00 ET bars: {len(events):,}")

    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(pre_open_ret, post_open_ret) -- two-sided, sign not presupposed")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        events["pre_open_ret"].tolist(), events["post_open_ret"].tolist(),
        block_size=3, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}")
    if corr_result.point_estimate > 0:
        print("  Sign: POSITIVE -> supports CONTINUATION")
    else:
        print("  Sign: NEGATIVE -> supports REVERSION")

    decision = "FALSIFIED"
    reason = f"Gate 1 p={corr_result.p_value:.4f} >= 0.05"
    logged_series = events["post_open_ret"].tolist()

    if corr_result.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule")
        print("=" * 70)
        corr_sign = np.sign(corr_result.point_estimate)
        trade_side = corr_sign * np.sign(events["pre_open_ret"])
        signed_return = trade_side * events["post_open_ret"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=3, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(events["spread_0930"], events["spread_1000"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_cost}")

        logged_series = signed_return.tolist()
        if gate2_result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H39_nyse_open_relationship",
        description="Correlation between pre-NYSE-open (09:00-09:30 ET) and post-open (09:30-10:00 ET) gold "
                    "returns, sign not presupposed -- cross-asset mechanical-flow mechanism, first test of the "
                    "NYSE cash-equity open as its own pivot on this track",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END,
                     "pre_window": "09:00-09:30 ET", "post_window": "09:30-10:00 ET"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="30_min",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
