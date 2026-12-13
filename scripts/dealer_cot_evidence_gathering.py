"""Discovery-phase evidence-gathering: CFTC COT "Dealer" positioning -- the
one participant category in the already-owned COT dataset never yet tested
this session (Leveraged Money, Retail/Non-Reportable, and Asset Manager have
all been checked individually; Dealer has not).

Mechanism, genuinely distinct from every other COT category tested: Dealers
(banks, swap dealers) in CFTC's Financial Futures classification are
structurally intermediaries, not directional speculators -- they primarily
use futures to hedge exposure arising from client-facilitation and OTC
derivatives books, including options. A plausible, specific story: when
clients demand a lot of downside protection (buying puts), the dealers who
sold that protection are short options exposure and must hedge by going
LONG the underlying futures; the reverse when clients sell protection or
buy calls. If so, Dealer futures positioning changes are an indirect,
ALREADY-OWNED proxy for aggregate options-market hedging flow -- the
closest thing this project has to the options-dealer-gamma mechanism it has
been genuinely data-blocked on (no owned options open-interest data).
Named loser: participants without visibility into aggregate options
positioning, who don't anticipate the resulting futures hedging flow before
it happens.

Both framings tested, same discipline as every other COT category this
session (momentum and contrarian, since dealer behavioral character is not
assumed in advance).

Not a pre-registered hypothesis test. No decision rule. Not logged against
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
    print("Loading MNQ COT Dealer data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)
    cot["dealer_net"] = cot["Dealer_Positions_Long_All"] - cot["Dealer_Positions_Short_All"]
    cot["dealer_net_pct_oi"] = cot["dealer_net"] / cot["Open_Interest_All"]
    print(f"  {len(cot)} weekly COT observations")
    print(f"  Dealer net %OI: mean={cot['dealer_net_pct_oi'].mean():+.4f}, "
          f"range=[{cot['dealer_net_pct_oi'].min():+.4f}, {cot['dealer_net_pct_oi'].max():+.4f}]")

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
    cot["dealer_net_pct_oi_change"] = cot["dealer_net_pct_oi"].diff()
    cot["next_week_return"] = cot["close"].shift(-1) - cot["close"]

    print("\n=== Check 1: does Dealer positioning change correlate with the SAME week's own "
          "price return (are dealers reactive/hedging, as the mechanism predicts, or proactive)? ===")
    d = cot.dropna(subset=["weekly_return", "dealer_net_pct_oi_change"])
    r, p = stats.pearsonr(d["weekly_return"], d["dealer_net_pct_oi_change"])
    print(f"  n={len(d)}, r={r:+.4f}, p={p:.4f}")

    print("\n=== Check 2 (momentum framing): does this week's Dealer positioning change predict "
          "NEXT week's return? ===")
    d2 = cot.dropna(subset=["dealer_net_pct_oi_change", "next_week_return"])
    r2, p2 = stats.pearsonr(d2["dealer_net_pct_oi_change"], d2["next_week_return"])
    print(f"  n={len(d2)}, r={r2:+.4f}, p={p2:.4f}")

    print("\n=== Check 3 (contrarian/level framing): does the RAW Dealer positioning LEVEL predict "
          "next week's return? ===")
    d3 = cot.dropna(subset=["dealer_net_pct_oi", "next_week_return"])
    r3, p3 = stats.pearsonr(d3["dealer_net_pct_oi"], d3["next_week_return"])
    print(f"  n={len(d3)}, r={r3:+.4f}, p={p3:.4f}")

    print("\n=== Check 4: high-conviction weeks (top quartile |Dealer positioning change|) -- "
          "momentum framing ===")
    d4 = d2.copy()
    d4["abs_change"] = d4["dealer_net_pct_oi_change"].abs()
    threshold = d4["abs_change"].quantile(0.75)
    high_conviction = d4[d4["abs_change"] >= threshold]
    same_dir = np.sign(high_conviction["next_week_return"]) == np.sign(high_conviction["dealer_net_pct_oi_change"])
    print(f"  n={len(high_conviction)}, continuation rate={same_dir.mean():.1%} (50%=coin flip)")
    mean_next = high_conviction["next_week_return"].mean()
    t, pt = stats.ttest_1samp(high_conviction["next_week_return"], 0)
    print(f"  mean next-week return={mean_next:+.2f}pts, p={pt:.4f}")

    print("\n=== Check 5: Dealer positioning EXTREMES (top/bottom decile of net %OI LEVEL) -- "
          "contrarian framing ===")
    d5 = d3.copy()
    hi = d5[d5["dealer_net_pct_oi"] >= d5["dealer_net_pct_oi"].quantile(0.90)]
    lo = d5[d5["dealer_net_pct_oi"] <= d5["dealer_net_pct_oi"].quantile(0.10)]
    print(f"  Extreme-long weeks (n={len(hi)}): mean next-week return={hi['next_week_return'].mean():+.2f}pts")
    print(f"  Extreme-short weeks (n={len(lo)}): mean next-week return={lo['next_week_return'].mean():+.2f}pts")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
