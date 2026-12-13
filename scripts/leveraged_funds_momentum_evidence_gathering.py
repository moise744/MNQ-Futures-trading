"""Discovery-phase evidence-gathering for a Leveraged-Funds ("smart money"/CTA) positioning-
momentum candidate -- reuses the already-owned, already-verified full weekly CFTC COT history
for MNQ (`data/cot/mnq_cot_2020_2025.csv`, built for the retail/non-reportable contrarian-flow
candidate) but looks at a DIFFERENT population/column (Leveraged Funds -- CFTC's classification
for hedge funds, CTAs, and other leveraged speculators, many of which are systematic trend-
followers by design) and a DIFFERENT directional hypothesis (momentum/continuation, not
contrarian fade).

Mechanism under test: leveraged funds' own positioning changes reflect systematic trend-
following flow; if this flow itself exerts additional price pressure (a form of herding/
crowding among similar systematic strategies), then a week where leveraged funds add
significantly to a directional position should be followed by continued drift in that same
direction the following week, as the flow persists and/or as slower participants react to the
same trend signal with a lag.

NOT a pre-registered hypothesis test. Same two-stage precedent as the other COT-based and VIX
checks this session. No decision rule is applied. Not logged against the variant budget.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month

COT_PATH = "data/cot/mnq_cot_2020_2025.csv"


def main():
    print("Loading MNQ COT Leveraged Funds data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)
    cot["lev_net"] = cot["Lev_Money_Positions_Long_All"] - cot["Lev_Money_Positions_Short_All"]
    cot["lev_net_pct_oi"] = cot["lev_net"] / cot["Open_Interest_All"]
    print(f"  {len(cot)} weekly COT observations, {cot['Report_Date_as_YYYY-MM-DD'].min().date()} "
          f"to {cot['Report_Date_as_YYYY-MM-DD'].max().date()}")

    print("\nLoading MNQ 1-minute continuous front-month OHLCV (2020-2025)...")
    ohlcv = load_continuous_front_month(start=date(2020, 1, 1), end=date(2025, 12, 31))
    close = ohlcv["close"]

    close_daily = close.resample("1D").last().dropna()
    tuesday_closes = []
    for report_date in cot["Report_Date_as_YYYY-MM-DD"]:
        ts = pd.Timestamp(report_date, tz="UTC")
        eligible = close_daily.index[close_daily.index <= ts]
        tuesday_closes.append(close_daily.loc[eligible[-1]] if len(eligible) else np.nan)
    cot["close"] = tuesday_closes
    cot = cot.dropna(subset=["close"]).reset_index(drop=True)
    print(f"  {len(cot)} observations after mapping to nearest prior MNQ close")

    cot["weekly_return"] = cot["close"].diff()
    cot["lev_net_pct_oi_change"] = cot["lev_net_pct_oi"].diff()
    cot["next_week_return"] = cot["close"].shift(-1) - cot["close"]

    print("\n=== Check 1: does leveraged-fund positioning change correlate with the SAME week's "
          "own price return (are they trend-followers who add to strength, by construction)? ===")
    d = cot.dropna(subset=["weekly_return", "lev_net_pct_oi_change"])
    r, p = stats.pearsonr(d["weekly_return"], d["lev_net_pct_oi_change"])
    print(f"  n={len(d)}, Pearson r={r:+.4f}, p={p:.4f} "
          f"({'POSITIVE, consistent with trend-following/momentum-chasing' if r > 0 else 'NEGATIVE'})")

    print("\n=== Check 2: does this week's leveraged-fund positioning CHANGE predict the "
          "FOLLOWING week's return (the actual candidate mechanism -- flow persistence/herding)? ===")
    d2 = cot.dropna(subset=["lev_net_pct_oi_change", "next_week_return"])
    r2, p2 = stats.pearsonr(d2["lev_net_pct_oi_change"], d2["next_week_return"])
    print(f"  n={len(d2)}, Pearson r={r2:+.4f}, p={p2:.4f}")

    print("\n=== Check 3: conditioning on high-conviction weeks (top quartile of |positioning change|) ===")
    d3 = d2.copy()
    d3["abs_change"] = d3["lev_net_pct_oi_change"].abs()
    threshold = d3["abs_change"].quantile(0.75)
    high_conviction = d3[d3["abs_change"] >= threshold]
    print(f"  n={len(high_conviction)} weeks in top quartile of |positioning change|")
    same_dir = np.sign(high_conviction["next_week_return"]) == np.sign(high_conviction["lev_net_pct_oi_change"])
    print(f"  Next week continues SAME direction as the positioning change: {same_dir.mean():.1%} of the time "
          f"(50% = coin flip)")
    mean_next = high_conviction["next_week_return"].mean()
    if len(high_conviction) > 1:
        t, pt = stats.ttest_1samp(high_conviction["next_week_return"], 0)
        print(f"  Mean next-week return following high-conviction weeks: {mean_next:+.2f} pts "
              f"(t={t:.3f}, p={pt:.4f})")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
