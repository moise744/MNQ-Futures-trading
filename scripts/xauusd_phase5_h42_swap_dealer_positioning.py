"""XAU/USD Phase 5 -- Hypothesis H42 (extreme Swap-Dealer positioning vs
forward gold returns) test. Implements EXACTLY the frozen pre-registration
in `reports/XAUUSD_PHASE5_HYPOTHESIS_H42_PREREGISTRATION.md`. Reuses
H26/H41's own exact percentile/lag/target-return construction. Nothing
here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2010-01-01"
SAMPLE_END = "2018-12-31"
COT_PATH = Path(__file__).resolve().parent.parent / "data" / "cot_gold" / "gold_cot_swapdealer_2010_2018.csv"
LOOKBACK_WEEKS = 104
EXTREME_HIGH = 0.80
EXTREME_LOW = 0.20


def causal_percentile_rank(series: pd.Series, window: int) -> pd.Series:
    def _rank(x):
        return (x <= x.iloc[-1]).mean()
    return series.rolling(window, min_periods=window).apply(_rank, raw=False)


def run_group(events: pd.DataFrame, label: str):
    print(f"\n{'=' * 70}\n{label} -- n={len(events)}\n{'=' * 70}")
    if len(events) < 5:
        print("  too few events, skipping")
        return None
    result = block_bootstrap_mean(events["forward_return"].tolist(), block_size=3, n_bootstrap=2000, seed=0)
    print(f"  mean={result.point_estimate:+.4f}  CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  "
          f"p={result.p_value:.4f}  significant={result.significant_at_05}")
    return result


def main():
    print("Loading gold Swap-Dealer COT data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["report_date"])
    cot = cot.sort_values("report_date").reset_index(drop=True)
    cot["percentile_rank"] = causal_percentile_rank(cot["net_swap_dealer"], LOOKBACK_WEEKS)
    cot = cot.dropna(subset=["percentile_rank"]).reset_index(drop=True)
    print(f"  {len(cot):,} weekly COT observations after {LOOKBACK_WEEKS}-week burn-in")

    print(f"Loading gold price data {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = gold_df.set_index("timestamp")[["close"]]

    cot["regime"] = 0
    cot.loc[cot["percentile_rank"] >= EXTREME_HIGH, "regime"] = 1
    cot.loc[cot["percentile_rank"] <= EXTREME_LOW, "regime"] = -1
    extreme = cot[cot["regime"] != 0].reset_index(drop=True)
    print(f"  Extreme-net-long-swap-dealer weeks: {(extreme['regime'] == 1).sum():,}   "
          f"Extreme-net-short-swap-dealer weeks: {(extreme['regime'] == -1).sum():,}")

    close_by_date = gold_daily["close"]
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
        if pd.isna(c0) or pd.isna(c1):
            continue
        rows.append({"report_date": d0, "regime": row["regime"], "forward_return": c1 - c0})
    events = pd.DataFrame(rows)
    print(f"\nValid extreme-regime events with forward gold data: {len(events):,}")

    res_long = run_group(events[events["regime"] == 1], "GATE 1a -- extreme NET-LONG swap dealer (undirected)")
    res_short = run_group(events[events["regime"] == -1], "GATE 1b -- extreme NET-SHORT swap dealer (undirected)")

    def decide(res):
        if res is None:
            return "TOO FEW EVENTS"
        if not res.significant_at_05:
            return "NOT SUPPORTED"
        return f"SUPPORTED ({'positive' if res.point_estimate > 0 else 'negative'} forward return)"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly, undirected)")
    print("=" * 70)
    print(f"  Extreme net-long swap dealer:  {decide(res_long)}")
    print(f"  Extreme net-short swap dealer: {decide(res_short)}")

    primary_series = events[events["regime"] == 1]["forward_return"].tolist()
    trial = log_trial(
        hypothesis_id="XAU_H42_swap_dealer_positioning_extreme",
        description="Extreme (>=80th/<=20th percentile, 104wk lookback) Swap Dealer net positioning vs "
                    "next-week gold forward return, CFTC Disaggregated COT -- undirected, no sign presupposed, "
                    "third and final COT category tested for gold (Managed Money H26/H34, commercial H41)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "lookback_weeks": LOOKBACK_WEEKS,
                     "extreme_high": EXTREME_HIGH, "extreme_low": EXTREME_LOW},
        fold_or_split="development_2010_2018",
        phase="5",
        n_bets=len(events),
        sharpe_ratio=None,
        return_series=primary_series,
        return_series_horizon="1_week",
    )
    print(f"\nLogged as trial_id (raw) via tracker -- trial recorded")


if __name__ == "__main__":
    main()
