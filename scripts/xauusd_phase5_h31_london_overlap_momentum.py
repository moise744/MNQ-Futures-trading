"""XAU/USD Phase 5 -- Hypothesis H31 (London-session-to-NY-overlap momentum
continuation) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H31_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_correlation
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import load_all_trials, log_trial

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

    t0300 = _pivot_clock_time(df, 300)
    t0800 = _pivot_clock_time(df, 800)
    t1100 = _pivot_clock_time(df, 1100)

    events = t0300[["open", "spread"]].join(
        t0800[["open", "spread"]], how="inner", lsuffix="_0300", rsuffix="_0800"
    )
    events = events.join(t1100[["open", "spread"]].rename(
        columns={"open": "open_1100", "spread": "spread_1100"}), how="inner")
    events = events.dropna(subset=["open_0300", "open_0800", "open_1100"])

    events["london_ret"] = events["open_0800"] - events["open_0300"]
    events["overlap_ret"] = events["open_1100"] - events["open_0800"]

    print(f"  Valid NY trading days with 03:00/08:00/11:00 ET bars: {len(events):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- correlation(london_ret, overlap_ret) -- requires p<0.05 AND POSITIVE (continuation)")
    print("=" * 70)
    result = block_bootstrap_correlation(
        events["london_ret"].tolist(), events["overlap_ret"].tolist(),
        block_size=5, n_bootstrap=5000, seed=0,
    )
    print(f"  n={result.n_observations}  r={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")

    significant = result.p_value < 0.05
    correctly_signed = result.point_estimate > 0
    events["signed_edge_return"] = np.sign(events["london_ret"]) * events["overlap_ret"]
    logged_series = events["signed_edge_return"].tolist()

    if not significant:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif not correctly_signed:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={result.p_value:.4f} < 0.05 but r={result.point_estimate:+.4f} is NEGATIVE -- opposite this " \
            "claim's predicted continuation, though notably matching H2's own reversion direction instead"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- cost-net check")
        print("=" * 70)
        best_case = np.array([
            round_trip_spread_cost_points(e, x)
            for e, x in zip(events["spread_0800"], events["spread_1100"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        mean_edge = events["signed_edge_return"].mean()
        print(f"  mean signed edge return = {mean_edge:.4f}")
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {mean_edge > mean_cost}")
        if mean_edge > mean_cost:
            decision, reason = "CATEGORY C", f"p={result.p_value:.4f}, mean {mean_edge:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={result.p_value:.4f}, mean {mean_edge:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H31_london_overlap_momentum",
        description="London-session (03:00-08:00 ET) to NY-overlap (08:00-11:00 ET) momentum continuation, "
                    "correlation test, directionally gated for continuation (opposite of H2's reversion sign)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END,
                     "london_window": "03:00-08:00 ET", "overlap_window": "08:00-11:00 ET"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="overlap_window",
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
        print(f"  H31 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
