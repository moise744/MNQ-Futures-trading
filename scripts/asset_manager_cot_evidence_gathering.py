"""Discovery-phase evidence-gathering: CFTC COT "Asset Manager/Institutional"
positioning -- a participant category in the already-owned COT dataset
(`data/cot/mnq_cot_2020_2025.csv`) never yet used. This project has tested
Leveraged Money (momentum/CTA-style, null) and Non-Reportable (retail
contrarian, null) -- Asset Managers are a structurally different population:
real-money institutional (pension funds, mutual funds, insurers), typically
slower-moving and less systematically momentum-driven than leveraged funds.

Two framings tested together (both cheap, same data, zero acquisition
cost): (1) momentum/flow-persistence (same structure as the leveraged-funds
check) and (2) contrarian/positioning-extreme (same structure as the
retail-contrarian check) -- since asset managers' own behavioral character
is genuinely ambiguous a priori (real-money accounts are sometimes
described as slower trend-followers, sometimes as contrarian rebalancers
buying dips), both directions are checked honestly rather than assuming one.

NOT a pre-registered hypothesis test. No decision rule. Not logged against
the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month

COT_PATH = "data/cot/mnq_cot_2020_2025.csv"


def main():
    print("Loading MNQ COT Asset Manager data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)
    cot["am_net"] = cot["Asset_Mgr_Positions_Long_All"] - cot["Asset_Mgr_Positions_Short_All"]
    cot["am_net_pct_oi"] = cot["am_net"] / cot["Open_Interest_All"]
    print(f"  {len(cot)} weekly COT observations")

    print("\nLoading MNQ 1-minute continuous front-month OHLCV (2020-2025)...")
    ohlcv = load_continuous_front_month(start=date(2020, 1, 1), end=date(2025, 12, 31))
    close_daily = ohlcv["close"].resample("1D").last().dropna()

    tuesday_closes = []
    for report_date in cot["Report_Date_as_YYYY-MM-DD"]:
        ts = pd.Timestamp(report_date, tz="UTC")
        eligible = close_daily.index[close_daily.index <= ts]
        tuesday_closes.append(close_daily.loc[eligible[-1]] if len(eligible) else np.nan)
    cot["close"] = tuesday_closes
    cot = cot.dropna(subset=["close"]).reset_index(drop=True)
    print(f"  {len(cot)} observations after mapping to nearest prior MNQ close")

    cot["weekly_return"] = cot["close"].diff()
    cot["am_net_pct_oi_change"] = cot["am_net_pct_oi"].diff()
    cot["next_week_return"] = cot["close"].shift(-1) - cot["close"]

    print("\n=== Check 1: does Asset Manager positioning change correlate with the SAME week's "
          "own price return? ===")
    d = cot.dropna(subset=["weekly_return", "am_net_pct_oi_change"])
    r, p = stats.pearsonr(d["weekly_return"], d["am_net_pct_oi_change"])
    print(f"  n={len(d)}, r={r:+.4f}, p={p:.4f}")

    print("\n=== Check 2 (momentum framing): does this week's change predict NEXT week's return? ===")
    d2 = cot.dropna(subset=["am_net_pct_oi_change", "next_week_return"])
    r2, p2 = stats.pearsonr(d2["am_net_pct_oi_change"], d2["next_week_return"])
    print(f"  n={len(d2)}, r={r2:+.4f}, p={p2:.4f}")

    print("\n=== Check 3 (contrarian/level framing): does the RAW positioning LEVEL (not change) "
          "predict next week's return? ===")
    d3 = cot.dropna(subset=["am_net_pct_oi", "next_week_return"])
    r3, p3 = stats.pearsonr(d3["am_net_pct_oi"], d3["next_week_return"])
    print(f"  n={len(d3)}, r={r3:+.4f}, p={p3:.4f}")

    print("\n=== Check 4: high-conviction weeks (top quartile |positioning change|) -- momentum framing ===")
    d4 = d2.copy()
    d4["abs_change"] = d4["am_net_pct_oi_change"].abs()
    threshold = d4["abs_change"].quantile(0.75)
    high_conviction = d4[d4["abs_change"] >= threshold]
    same_dir = np.sign(high_conviction["next_week_return"]) == np.sign(high_conviction["am_net_pct_oi_change"])
    print(f"  n={len(high_conviction)}, continuation rate={same_dir.mean():.1%} (50%=coin flip)")
    mean_next = high_conviction["next_week_return"].mean()
    t, pt = stats.ttest_1samp(high_conviction["next_week_return"], 0)
    print(f"  mean next-week return={mean_next:+.2f}pts, p={pt:.4f}")

    print("\n=== Check 5: positioning EXTREMES (top/bottom decile of net %OI LEVEL) -- contrarian framing ===")
    d5 = d3.copy()
    hi = d5[d5["am_net_pct_oi"] >= d5["am_net_pct_oi"].quantile(0.90)]
    lo = d5[d5["am_net_pct_oi"] <= d5["am_net_pct_oi"].quantile(0.10)]
    print(f"  Extreme-long weeks (n={len(hi)}): mean next-week return={hi['next_week_return'].mean():+.2f}pts")
    print(f"  Extreme-short weeks (n={len(lo)}): mean next-week return={lo['next_week_return'].mean():+.2f}pts")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
