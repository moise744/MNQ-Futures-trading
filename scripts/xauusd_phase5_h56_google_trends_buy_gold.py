"""XAU/USD Phase 5 -- Hypothesis H56: "buy gold" Google search interest
and gold's own forward weekly return -- a genuinely two-sided test (sign
not presupposed), the first use of search-attention data on this track.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H56_PREREGISTRATION.md`. Dev and
validation blocks are fetched as two SEPARATE native single-request calls
(each independently confirmed to return native weekly resolution for its
own date span) -- never chunked or stitched together, matching the MNQ
track's own already-established Hypothesis NNN convention exactly, which
avoids Google Trends' well-known relative-rescaling pitfall. Nothing here
may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from pytrends.request import TrendReq

from engine.features.significance import block_bootstrap_correlation
from engine.xauusd_corpus import load_range, resample

QUERY = "buy gold"
# DEV_START corrected from 2004-01-01 to 2014-01-01 BEFORE any correlation result was seen: a direct
# technical check found the originally-intended 15-year single-request window (2004-2018) collapses to
# MONTHLY Google Trends resolution (caught by fetch_trends's own resolution-verifying assertion), while
# a 5-year window returns native WEEKLY resolution -- see the pre-registration's own disclosed note.
DEV_START = date(2014, 1, 1)
DEV_END = date(2018, 12, 31)
VALID_START = date(2019, 1, 1)
VALID_END = date(2022, 12, 31)
BLOCK_SIZE = 1


def fetch_trends(start: date, end: date) -> pd.DataFrame:
    pytrends = TrendReq(hl="en-US", tz=360, timeout=(10, 25))
    pytrends.build_payload([QUERY], timeframe=f"{start} {end}", geo="US")
    df = pytrends.interest_over_time()
    if "isPartial" in df.columns:
        df = df[~df["isPartial"]]
    freq_days = (df.index[1] - df.index[0]).days
    assert freq_days == 7, f"Expected native weekly resolution, got {freq_days}-day spacing -- do not proceed"
    out = df[[QUERY]].reset_index()
    out.columns = ["week_start", "search_interest"]
    return out


def build_daily_ohlc(start: str, end: str) -> pd.DataFrame:
    m1 = load_range(start, end)
    daily = resample(m1, "1D")
    daily["date"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.normalize()
    return daily[["date", "open", "close"]].reset_index(drop=True)


def build_dataset(trends: pd.DataFrame, daily: pd.DataFrame, start: date, end: date) -> pd.DataFrame:
    """Pairs each Trends week's own search_interest (week starting Sunday
    S) with gold's own return over the FOLLOWING calendar week (Monday's
    first trading day's open -> Friday's last trading day's close of week
    S+7) -- never the same week as S itself."""
    t = trends[(trends["week_start"] >= pd.Timestamp(start)) & (trends["week_start"] <= pd.Timestamp(end))].reset_index(drop=True)
    d = daily.set_index("date")

    rows = []
    for _, row in t.iterrows():
        sunday = row["week_start"]
        next_monday = sunday + pd.Timedelta(days=8)  # Sunday + 8 days = Monday of the FOLLOWING week
        week_dates = d.index[(d.index >= next_monday) & (d.index < next_monday + pd.Timedelta(days=5))]
        if len(week_dates) == 0:
            continue
        entry_date, exit_date = week_dates.min(), week_dates.max()
        if exit_date <= entry_date:
            continue
        entry_price = d.loc[entry_date, "open"]
        exit_price = d.loc[exit_date, "close"]
        rows.append({"week_start": sunday, "entry_date": entry_date, "exit_date": exit_date,
                      "search_interest": row["search_interest"], "gold_return": exit_price - entry_price})
    return pd.DataFrame(rows).sort_values("week_start").reset_index(drop=True)


def run_gate(dataset: pd.DataFrame, label: str, required_sign: float | None = None):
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
    if required_sign is None:
        gate_pass = result.significant_at_05
        print(f"  Gate (two-sided, |r| significant, p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    else:
        gate_pass = result.significant_at_05 and (result.point_estimate * required_sign > 0)
        print(f"  Gate (same sign as dev AND p<0.05): {'PASS' if gate_pass else 'FAIL'}")
    return {"gate_pass": gate_pass, "r": result.point_estimate, "p": result.p_value, "n": len(dataset)}


def _self_test():
    """Boundary-case check: search_interest for week S must pair ONLY
    with the return of week S+1 (the Monday 8 days later through that
    week's own Friday), never week S's own return -- verified BEFORE any
    real data is touched."""
    trends = pd.DataFrame({
        "week_start": pd.to_datetime(["2020-01-05", "2020-01-12"]),  # both Sundays
        "search_interest": [10, 90],
    })
    # Three distinct trading weeks, each with a distinct, easily-distinguished return, so a bug that
    # pairs a search reading with the WRONG (contemporaneous, rather than following) week is caught
    # immediately by a mismatched number rather than a coincidentally-correct one:
    #   Jan 6-10  (contemporaneous week for search=10): return = 5   -- must NEVER appear as row0's own
    #   Jan 13-17 (correct target for search=10):        return = 50  -- must be row0's own gold_return
    #   Jan 20-24 (correct target for search=90):         return = 90  -- must be row1's own gold_return
    daily = pd.DataFrame({
        "date": pd.to_datetime(["2020-01-06", "2020-01-07", "2020-01-08", "2020-01-09", "2020-01-10",
                                  "2020-01-13", "2020-01-14", "2020-01-15", "2020-01-16", "2020-01-17",
                                  "2020-01-20", "2020-01-21", "2020-01-22", "2020-01-23", "2020-01-24"]),
        "open":  [100, 101, 102, 103, 104, 200, 201, 202, 203, 204, 300, 301, 302, 303, 304],
        "close": [101, 102, 103, 104, 105, 201, 202, 203, 204, 250, 301, 302, 303, 304, 390],
    })
    ds = build_dataset(trends, daily, date(2020, 1, 1), date(2020, 1, 31))
    assert len(ds) == 2, len(ds)
    row0 = ds[ds["week_start"] == pd.Timestamp("2020-01-05")].iloc[0]
    assert row0["search_interest"] == 10
    assert row0["gold_return"] == 50, row0["gold_return"]  # 250-200, from week Jan13-17, NOT Jan6-10's own 5
    row1 = ds[ds["week_start"] == pd.Timestamp("2020-01-12")].iloc[0]
    assert row1["search_interest"] == 90
    assert row1["gold_return"] == 90, row1["gold_return"]  # 390-300, from week Jan20-24
    print("Self-test passed: search_interest for week S correctly paired ONLY with week (S+1)'s own return, "
          "never week S's own contemporaneous return.")


def main():
    _self_test()

    print(f"\nFetching Google Trends '{QUERY}' (dev block) {DEV_START} -> {DEV_END}...")
    dev_trends = fetch_trends(DEV_START, DEV_END)
    print(f"  {len(dev_trends)} weekly readings")

    print(f"\nLoading gold daily OHLC {DEV_START} -> {VALID_END}...")
    daily = build_daily_ohlc(str(DEV_START), str(VALID_END))

    dev_dataset = build_dataset(dev_trends, daily, DEV_START, DEV_END)
    dev_result = run_gate(dev_dataset, f"GATE 1 -- DEV BLOCK ({DEV_START} to {DEV_END})")
    gate1_pass = dev_result is not None and dev_result["gate_pass"]
    print(f"\nGate 1 (dev, two-sided): {'PASS' if gate1_pass else 'FAIL'}")

    valid_result = None
    gate2_pass = False
    if gate1_pass:
        dev_sign = 1.0 if dev_result["r"] > 0 else -1.0
        print(f"\nGate 1 passed (observed sign: {'positive' if dev_sign > 0 else 'negative'}) -- "
              f"proceeding to Gate 2 (validation block, genuinely blind)")
        print(f"\nFetching Google Trends '{QUERY}' (validation block) {VALID_START} -> {VALID_END}...")
        valid_trends = fetch_trends(VALID_START, VALID_END)
        valid_dataset = build_dataset(valid_trends, daily, VALID_START, VALID_END)
        valid_result = run_gate(valid_dataset, "GATE 2 -- VALIDATION BLOCK", required_sign=dev_sign)
        gate2_pass = valid_result is not None and valid_result["gate_pass"]
        print(f"\nGate 2 (validation): {'PASS' if gate2_pass else 'FAIL'}")
    else:
        print("\nGate 1 FAILED -- per pre-registration, validation block is not touched.")

    decision = "SUPPORTED" if (gate1_pass and gate2_pass) else "NOT SUPPORTED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")

    logged_series = (dev_dataset["gold_return"].tolist() if not gate1_pass else
                      dev_dataset["gold_return"].tolist())
    n_bets = len(dev_dataset) if not gate1_pass else len(dev_dataset) + (
        len(valid_result) if isinstance(valid_result, list) else 0)

    from engine.xauusd_variant_budget import log_trial
    log_trial(
        hypothesis_id="H56_google_trends_buy_gold_xauusd",
        description="Google Trends 'buy gold' weekly search interest vs. gold's own forward weekly return "
                    "-- a genuinely two-sided test (sign not presupposed) between a contrarian retail-extreme "
                    "mechanism and a genuine leading-demand mechanism, the first use of search-attention "
                    "data on this track.",
        parameters={"query": QUERY, "dev_end": str(DEV_END), "gate1_passed": gate1_pass,
                    "gate2_passed": gate2_pass},
        fold_or_split="dev_2004_2018_then_validation_2019_2022_weekly",
        phase="5",
        n_bets=n_bets,
        sharpe_ratio=None,
        return_series=logged_series if logged_series else [0.0, 0.0, 0.0],
        return_series_horizon="1_week_sequential",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
