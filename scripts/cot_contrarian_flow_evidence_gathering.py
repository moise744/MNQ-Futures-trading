"""Discovery-phase evidence-gathering for the retail/non-reportable contrarian-flow candidate
(`reports/MNQ_MECHANISM_DISCOVERY_DEEP_WEB_SWEEP_2026-08-06.md` Section 5).

NOT a pre-registered hypothesis test. Matches this project's own established two-stage precedent
for Hypothesis M (`CAPITULATION_CANDIDATE_COT_EVIDENCE_AND_STATUS.md` gathered evidence and
explicitly deferred pre-registration to a distinct next step) -- this script does the same:
establish whether CFTC's own documented retail-contrarian-flow finding is visible on MNQ's own
COT data, and whether a simple lead-lag relationship exists, BEFORE committing to a fixed signal
definition and decision rule. No decision rule is applied here; nothing here is logged against the
variant budget (RESEARCH_RULES.md 0.5 -- this is design-stage evidence-gathering, exactly like
`CAPITULATION_THRESHOLD_POWER_ANALYSIS.md`, not a trial).

Data: CFTC Traders in Financial Futures (Futures Only), MICRO E-MINI NASDAQ-100 INDEX, weekly,
2020-08-04 through 2025-12-30 (268 observations) -- freely downloaded from
cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/, not previously owned in full
(only 2 snapshots existed before this session). MNQ 1-minute continuous front-month OHLCV,
already owned and audited.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month

COT_PATH = "data/cot/mnq_cot_2020_2025.csv"


def main():
    print("Loading MNQ COT non-reportable data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)
    cot["nonrept_net"] = cot["NonRept_Positions_Long_All"] - cot["NonRept_Positions_Short_All"]
    cot["nonrept_net_pct_oi"] = cot["nonrept_net"] / cot["Open_Interest_All"]
    print(f"  {len(cot)} weekly COT observations, {cot['Report_Date_as_YYYY-MM-DD'].min().date()} "
          f"to {cot['Report_Date_as_YYYY-MM-DD'].max().date()}")

    print("\nLoading MNQ 1-minute continuous front-month OHLCV (2020-2025)...")
    ohlcv = load_continuous_front_month(start=date(2020, 1, 1), end=date(2025, 12, 31))
    close = ohlcv["close"]
    print(f"  {len(close):,} bars")

    # COT report_date is the Tuesday the positions are as-of. Use the LAST close at or before
    # each Tuesday 21:00 UTC (CME pit-adjacent cutoff is not material here; end-of-Tuesday close
    # is a reasonable, disclosed approximation of "the price level positions were held against").
    print("\nMapping each COT Tuesday to the nearest prior MNQ close...")
    close_daily = close.resample("1D").last().dropna()
    tuesday_closes = []
    for report_date in cot["Report_Date_as_YYYY-MM-DD"]:
        ts = pd.Timestamp(report_date, tz="UTC")
        eligible = close_daily.index[close_daily.index <= ts]
        if len(eligible) == 0:
            tuesday_closes.append(np.nan)
        else:
            tuesday_closes.append(close_daily.loc[eligible[-1]])
    cot["close"] = tuesday_closes
    cot = cot.dropna(subset=["close"]).reset_index(drop=True)
    print(f"  {len(cot)} observations after mapping (rows with no prior close dropped)")

    cot["weekly_return"] = cot["close"].diff()
    cot["nonrept_net_pct_oi_change"] = cot["nonrept_net_pct_oi"].diff()

    print("\n=== Check 1: does MNQ's own non-reportable flow replicate CFTC's documented "
          "contrarian pattern? ===")
    print("(CFTC's own finding: retail buys declines, sells rallies -- i.e. non-reportable net "
          "position CHANGE should correlate NEGATIVELY with the SAME week's price return)")
    d = cot.dropna(subset=["weekly_return", "nonrept_net_pct_oi_change"])
    r, p = stats.pearsonr(d["weekly_return"], d["nonrept_net_pct_oi_change"])
    print(f"  n={len(d)}, Pearson r={r:+.4f}, p={p:.4f} "
          f"({'NEGATIVE, consistent with contrarian flow' if r < 0 else 'POSITIVE, inconsistent with contrarian flow'})")

    print("\n=== Check 2: does non-reportable contrarian positioning predict the FOLLOWING week's "
          "return (the actual candidate mechanism -- absorption-then-release)? ===")
    d2 = cot.copy()
    d2["next_week_return"] = d2["close"].shift(-1) - d2["close"]
    d2 = d2.dropna(subset=["nonrept_net_pct_oi_change", "next_week_return", "weekly_return"])
    r2, p2 = stats.pearsonr(d2["nonrept_net_pct_oi_change"], d2["next_week_return"])
    print(f"  n={len(d2)}, corr(this week's non-reportable change, NEXT week's return): "
          f"r={r2:+.4f}, p={p2:.4f}")

    print("\n=== Check 3: conditioning on THIS week's return direction -- does contrarian flow "
          "MAGNITUDE (relative to the move) predict next week's continuation specifically? ===")
    d3 = d2.copy()
    d3["contrarian_intensity"] = -d3["nonrept_net_pct_oi_change"] * np.sign(d3["weekly_return"])
    top_quartile = d3["contrarian_intensity"].quantile(0.75)
    high_contrarian = d3[d3["contrarian_intensity"] >= top_quartile]
    print(f"  n={len(high_contrarian)} weeks in top quartile of contrarian intensity")
    same_dir_next = np.sign(high_contrarian["next_week_return"]) == np.sign(high_contrarian["weekly_return"])
    print(f"  Of these, next week continues the SAME direction as this week: "
          f"{same_dir_next.mean():.1%} of the time (50% = coin flip)")
    mean_next = high_contrarian["next_week_return"].mean()
    print(f"  Mean next-week return following high-contrarian-intensity weeks: {mean_next:+.2f} pts")
    if len(high_contrarian) > 1:
        t, pt = stats.ttest_1samp(high_contrarian["next_week_return"], 0)
        print(f"  One-sample t-test vs 0: t={t:.3f}, p={pt:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
