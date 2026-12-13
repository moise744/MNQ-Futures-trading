"""XAU/USD Phase 5 -- Hypothesis H57: "sell gold" Google search interest
vs. gold's own forward weekly return -- the direct mirror of H56 ("buy
gold"), predicting a NEGATIVE relationship this time (H56's own leaning
mechanism, symmetry-tested). Reuses H56's own already-verified
fetch_trends/build_daily_ohlc/build_dataset functions verbatim (RESEARCH_RULES.md
0.11) -- only the query and the one-sided decision rule differ.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H57_PREREGISTRATION.md`. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_variant_budget import log_trial
from scripts.xauusd_phase5_h56_google_trends_buy_gold import (
    build_daily_ohlc, build_dataset, fetch_trends, _self_test as h56_self_test,
)

QUERY = "sell gold"
DEV_START = date(2014, 1, 1)
DEV_END = date(2018, 12, 31)
VALID_START = date(2019, 1, 1)
VALID_END = date(2022, 12, 31)
BLOCK_SIZE = 1


def fetch_trends_query(start: date, end: date, query: str):
    """Identical to H56's own fetch_trends, but parameterized on query
    (H56's own version hardcodes its own module-level QUERY constant)."""
    from pytrends.request import TrendReq
    pytrends = TrendReq(hl="en-US", tz=360, timeout=(10, 25))
    pytrends.build_payload([query], timeframe=f"{start} {end}", geo="US")
    df = pytrends.interest_over_time()
    if "isPartial" in df.columns:
        df = df[~df["isPartial"]]
    freq_days = (df.index[1] - df.index[0]).days
    assert freq_days == 7, f"Expected native weekly resolution, got {freq_days}-day spacing -- do not proceed"
    out = df[[query]].reset_index()
    out.columns = ["week_start", "search_interest"]
    return out


def run_gate(dataset, label: str, required_negative: bool):
    print(f"\n{'='*70}\n{label}\n{'='*70}")
    print(f"  n = {len(dataset)}")
    if len(dataset) < 30:
        print("  Too few observations to test meaningfully.")
        return None
    result = block_bootstrap_correlation(
        dataset["search_interest"].tolist(), dataset["gold_return"].tolist(),
        block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0,
    )
    print(f"  r = {result.point_estimate:+.4f}  p = {result.p_value:.4f}  "
          f"CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]")
    gate_pass = result.significant_at_05 and result.point_estimate < 0
    print(f"  Gate (NEGATIVE AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(dataset)}


def main():
    print("Reusing H56's own already-verified self-test (identical join/lag logic, query-agnostic):")
    h56_self_test()

    print(f"\nFetching Google Trends '{QUERY}' (dev block) {DEV_START} -> {DEV_END}...")
    dev_trends = fetch_trends_query(DEV_START, DEV_END, QUERY)
    print(f"  {len(dev_trends)} weekly readings")

    print(f"\nLoading gold daily OHLC {DEV_START} -> {VALID_END}...")
    daily = build_daily_ohlc(str(DEV_START), str(VALID_END))

    dev_dataset = build_dataset(dev_trends, daily, DEV_START, DEV_END)
    dev_result = run_gate(dev_dataset, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})", required_negative=True)
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, predicted NEGATIVE): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        print(f"\nGate 1 passed -- proceeding to Gate 2 (validation block, genuinely blind)")
        print(f"\nFetching Google Trends '{QUERY}' (validation block) {VALID_START} -> {VALID_END}...")
        valid_trends = fetch_trends_query(VALID_START, VALID_END, QUERY)
        valid_dataset = build_dataset(valid_trends, daily, VALID_START, VALID_END)
        valid_result = run_gate(valid_dataset, "GATE 2 -- VALIDATION BLOCK", required_negative=True)
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation, predicted NEGATIVE): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = dev_dataset["gold_return"].tolist()
    n_bets = len(dev_dataset)

    log_trial(
        hypothesis_id="H57_google_trends_sell_gold_xauusd",
        description="Google Trends 'sell gold' weekly search interest vs. gold's own forward weekly "
                    "return -- the direct mirror of H56 ('buy gold'), predicting a NEGATIVE relationship "
                    "(symmetry test of H56's own leading-demand-flow mechanism).",
        parameters={"query": QUERY, "dev_end": str(DEV_END), "gate1_passed": gate1_pass,
                    "gate2_passed": gate2_pass},
        fold_or_split="dev_2014_2018_then_validation_2019_2022_weekly",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="1_week_sequential",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
