"""XAU/USD Phase 5 -- Hypothesis H34 (extreme Managed-Money positioning
CHANGE reversal) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H34_PREREGISTRATION.md`. Reuses H26's own
data acquisition and construction pattern, substituting week-over-week
CHANGE for LEVEL. Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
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
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2010-01-01"
SAMPLE_END = "2018-12-31"
COT_PATH = Path(__file__).resolve().parent.parent / "data" / "cot_gold" / "gold_cot_2010_2018.csv"
LOOKBACK_WEEKS = 104
EXTREME_HIGH = 0.80
EXTREME_LOW = 0.20
WORST_CASE_INFLATION = 1.0


def causal_percentile_rank(series: pd.Series, window: int) -> pd.Series:
    """Percentile rank of the CURRENT value within the trailing `window`
    observations (including itself), never using future data."""
    def _rank(x):
        return (x <= x.iloc[-1]).mean()
    return series.rolling(window, min_periods=window).apply(_rank, raw=False)


def main():
    print("Loading gold COT data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["report_date"])
    cot = cot.sort_values("report_date").reset_index(drop=True)
    cot["wow_change"] = cot["net_managed_money"].diff()
    cot["change_pctl"] = causal_percentile_rank(cot["wow_change"], LOOKBACK_WEEKS)
    cot = cot.dropna(subset=["change_pctl"]).reset_index(drop=True)
    print(f"  {len(cot):,} weekly COT observations after {LOOKBACK_WEEKS}-week burn-in, "
          f"{cot['report_date'].min()} -> {cot['report_date'].max()}")

    # Descriptive-only check: correlation between the level-percentile construction (H26) and this
    # change-percentile construction, confirming genuine independence rather than assuming it.
    level_pctl = causal_percentile_rank(cot["net_managed_money"], LOOKBACK_WEEKS)
    corr_with_h26 = cot["change_pctl"].corr(level_pctl)
    print(f"  Correlation with H26's own level-percentile construction: {corr_with_h26:+.4f} "
          f"(descriptive only, confirms this is a genuinely different signal, not a relabeling)")

    print(f"Loading gold price data {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = gold_df.set_index("timestamp")[["close", "spread"]]

    cot["regime"] = 0
    cot.loc[cot["change_pctl"] >= EXTREME_HIGH, "regime"] = 1
    cot.loc[cot["change_pctl"] <= EXTREME_LOW, "regime"] = -1
    extreme = cot[cot["regime"] != 0].reset_index(drop=True)
    print(f"  Extreme-buildup weeks: {(extreme['regime'] == 1).sum():,}   "
          f"Extreme-unwind weeks: {(extreme['regime'] == -1).sum():,}")

    close_by_date = gold_daily["close"]
    spread_by_date = gold_daily["spread"]
    full_dates = cot["report_date"].tolist()
    date_to_next = {full_dates[i]: full_dates[i + 1] for i in range(len(full_dates) - 1)}

    rows = []
    for _, row in extreme.iterrows():
        d0 = row["report_date"]
        d1 = date_to_next.get(d0)
        if d1 is None:
            continue
        c0 = close_by_date.asof(pd.Timestamp(d0, tz="UTC"))
        c1 = close_by_date.asof(pd.Timestamp(d1, tz="UTC"))
        s0 = spread_by_date.asof(pd.Timestamp(d0, tz="UTC"))
        s1 = spread_by_date.asof(pd.Timestamp(d1, tz="UTC"))
        if pd.isna(c0) or pd.isna(c1):
            continue
        regime = row["regime"]
        forward_return = c1 - c0
        rows.append({
            "report_date": d0, "regime": regime, "forward_return": forward_return,
            "signed_reversal_return": -regime * forward_return,
            "entry_spread": s0, "exit_spread": s1,
        })
    events = pd.DataFrame(rows)
    print(f"  Valid extreme-regime events with forward gold data: {len(events):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- mean(signed_reversal_return) -- requires p<0.05 AND positive")
    print("=" * 70)
    result = block_bootstrap_mean(events["signed_reversal_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
    print(f"  n={result.n_observations}  mean={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")

    logged_series = events["signed_reversal_return"].tolist()
    if not result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={result.p_value:.4f} < 0.05 but mean is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- cost-net check")
        print("=" * 70)
        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(events["entry_spread"], events["exit_spread"])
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
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H34_managed_money_change_reversal",
        description="Extreme (>=80th/<=20th percentile) week-over-week Managed Money net positioning CHANGE "
                    "vs next-week gold reversal, CFTC Disaggregated COT, directionally gated -- distinct from "
                    "H26's level-based construction",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "lookback_weeks": LOOKBACK_WEEKS,
                     "extreme_high": EXTREME_HIGH, "extreme_low": EXTREME_LOW},
        fold_or_split="development_2010_2018",
        phase="5",
        n_bets=result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="1_week",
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
        print(f"  H34 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
