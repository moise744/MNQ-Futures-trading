"""XAU/USD Phase 6 -- H27 regime-conditioning follow-up (London-session-
range-conditioned PM fix pre-drift). Implements EXACTLY the frozen
pre-registration in
`reports/XAUUSD_PHASE6_HYPOTHESIS_H27_LONDON_RANGE_CONDITIONING.md`.
Reuses H27's own sample and pre-fix-drift construction exactly. Nothing
here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2004-01-01"
SAMPLE_END = "2015-03-19"
H27_WORST_CASE_COST = 1.8689  # from reports/XAUUSD_PHASE5_HYPOTHESIS_H27_RESULTS.md, not recomputed


def _pivot_clock_time(df: pd.DataFrame, hm_target: int) -> pd.DataFrame:
    sub = df[df["hm"] == hm_target][["date", "open"]].drop_duplicates("date")
    return sub.set_index("date")


def main():
    print(f"Loading XAU/USD {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["london_time"] = to_session_time(df, "Europe/London")
    df["date"] = df["london_time"].dt.date
    df["hm"] = df["london_time"].dt.hour * 100 + df["london_time"].dt.minute
    print(f"  {len(df):,} minute bars loaded")

    t1430 = _pivot_clock_time(df, 1430)
    t1500 = _pivot_clock_time(df, 1500)

    events = t1430.join(t1500, how="inner", lsuffix="_1430", rsuffix="_1500")
    events = events.dropna(subset=["open_1430", "open_1500"])
    events["pre_fix_return"] = events["open_1500"] - events["open_1430"]
    events["signed_edge_return"] = -events["pre_fix_return"]
    print(f"  Valid London trading days with both 14:30 and 15:00 bars: {len(events):,}")

    # London-session range up to (not including) the pre-fix window: 03:00-14:30 London time.
    london_window = df[(df["hm"] >= 300) & (df["hm"] < 1430)]
    range_by_date = london_window.groupby("date").agg(day_high=("high", "max"), day_low=("low", "min"))
    range_by_date["london_range"] = range_by_date["day_high"] - range_by_date["day_low"]

    events = events.join(range_by_date[["london_range"]], how="inner")
    events = events.dropna(subset=["london_range"])
    print(f"  Valid events with a computed London-session range: {len(events):,}")

    median_range = events["london_range"].median()
    print(f"  Median London-session range (03:00-14:30 London): {median_range:.2f} pts")
    above = events[events["london_range"] > median_range]
    below = events[events["london_range"] <= median_range]
    print(f"  Above-median-range days: {len(above):,}   Below-median-range days: {len(below):,}")

    print("\n" + "=" * 70)
    print("Pooled H27 result (reproduced for reference, not recomputed as a new decision)")
    print("=" * 70)
    pooled = block_bootstrap_mean(events["signed_edge_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
    print(f"  n={pooled.n_observations}  mean={pooled.point_estimate:+.4f}  p={pooled.p_value:.4f}")

    print("\n" + "=" * 70)
    print("REGIME SPLIT (Phase 6, diagnostic) -- above-median vs below-median London range")
    print("=" * 70)
    res_above = block_bootstrap_mean(above["signed_edge_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
    res_below = block_bootstrap_mean(below["signed_edge_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
    print(f"  ABOVE-median range: n={res_above.n_observations}  mean={res_above.point_estimate:+.4f}  "
          f"CI=[{res_above.ci_low:+.4f},{res_above.ci_high:+.4f}]  p={res_above.p_value:.4f}")
    print(f"  BELOW-median range: n={res_below.n_observations}  mean={res_below.point_estimate:+.4f}  "
          f"CI=[{res_below.ci_low:+.4f},{res_below.ci_high:+.4f}]  p={res_below.p_value:.4f}")

    print("\n" + "=" * 70)
    print(f"DECISION (frozen rule): does ABOVE-median group clear H27's own {H27_WORST_CASE_COST}pt worst-case cost?")
    print("=" * 70)
    above_significant = res_above.p_value < 0.05
    above_clears_cost = res_above.point_estimate > H27_WORST_CASE_COST
    if above_significant and above_clears_cost:
        finding = "GENUINE ECONOMICALLY MEANINGFUL CONCENTRATION (still requires its own full re-validation before any Category C claim)"
    elif above_significant:
        finding = "CONCENTRATES (significant, larger than pooled) BUT STILL SHORT OF COST"
    else:
        finding = "NO MEANINGFUL CONCENTRATION FOUND (above-median group not even individually significant)"
    print(f"  {finding}")
    print(f"  Above-median mean {res_above.point_estimate:.4f} vs pooled mean {pooled.point_estimate:.4f} "
          f"vs cost {H27_WORST_CASE_COST}")

    log_trial(
        hypothesis_id="XAU_H35_h27_london_range_conditioning",
        description="H27 (PM fix pre-drift) conditioned on London-session range (03:00-14:30 ET), median "
                    "split -- Phase 6 regime-discovery follow-up, analogous to H14's conditioning of H2",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "conditioning_window": "03:00-14:30 London",
                     "split": "median"},
        fold_or_split="development_2004_2015pre_reform",
        phase="6",
        n_bets=len(events),
        sharpe_ratio=None,
        return_series=above["signed_edge_return"].tolist(),
        return_series_horizon="30_min",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    logged_series = above["signed_edge_return"].tolist()
    if len(logged_series) >= 3 and np.std(logged_series) > 0:
        dsr = deflated_sharpe_ratio(logged_series, trial_sharpes, n_trials=n_trials)
        print(f"  H35 (above-median group) Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
