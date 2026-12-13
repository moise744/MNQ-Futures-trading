"""Discovery-phase evidence-gathering: CFTC COT TRADER-CONCENTRATION ratios
-- columns present in the already-owned `data/cot/mnq_cot_2020_2025.csv`
(87 columns total) that this project has never used. Every prior COT check
this session used NET POSITIONING (Leveraged Money, Retail, Asset Manager --
all null). Concentration is a structurally different measurement: what
share of total open interest the LARGEST few traders hold on each side,
independent of the market's overall directional lean.

Columns used: `Conc_Net_LE_4_TDR_Long_All` / `..._Short_All` (net
concentration -- spread positions excluded -- among the 4 largest traders
on each side). Zero new data-acquisition cost.

Mechanism (RESEARCH_RULES.md 0.6, independently developed -- "crowded trade" is
common trading-desk language, not a structural loser as stated): a market
where a handful of large traders hold a large share of one side's open
interest is structurally fragile -- if any of those few large positions
needs to unwind (margin call, risk-limit breach, redemption), there may not
be enough comparably-sized counterparties to absorb it without a
disproportionate price move, unlike a market where the same net exposure is
spread across many small traders. This predicts TWO distinct, separately
tested effects: (1) elevated concentration should precede higher REALIZED
VOLATILITY (a fragility/instability claim, not a directional one), and (2)
extreme concentration on one side should precede a below-average return on
that side (a crowded-trade-unwind/contrarian claim). Named loser: the
concentrated large traders themselves, forced to unwind into a market that
cannot absorb their size without moving price against them -- and other
participants who sized their own risk assuming normal liquidity depth,
unaware the visible open interest was concentrated in few hands.

Genuinely distinct from every prior COT check this session (all used net
positioning direction, not concentration) and from Hypothesis M (single-
session price-based capitulation, not a multi-week positioning-structure
measure).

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
    print("Loading MNQ COT trader-concentration data...")
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)
    print(f"  {len(cot)} weekly COT observations")
    print(f"  Conc_Net_LE_4_TDR_Long_All: mean={cot['Conc_Net_LE_4_TDR_Long_All'].mean():.1f}%, "
          f"range=[{cot['Conc_Net_LE_4_TDR_Long_All'].min():.1f}, {cot['Conc_Net_LE_4_TDR_Long_All'].max():.1f}]")
    print(f"  Conc_Net_LE_4_TDR_Short_All: mean={cot['Conc_Net_LE_4_TDR_Short_All'].mean():.1f}%, "
          f"range=[{cot['Conc_Net_LE_4_TDR_Short_All'].min():.1f}, {cot['Conc_Net_LE_4_TDR_Short_All'].max():.1f}]")

    print("\nLoading MNQ 1-minute continuous front-month OHLCV (2020-2025)...")
    ohlcv = load_continuous_front_month(start=date(2020, 1, 1), end=date(2025, 12, 31))
    close_daily = ohlcv["close"].resample("1D").last().dropna()
    # Weekly realized vol proxy: std of daily log returns over the following week.
    daily_log_ret = np.log(close_daily).diff()

    rows = []
    for report_date in cot["Report_Date_as_YYYY-MM-DD"]:
        ts = pd.Timestamp(report_date, tz="UTC")
        eligible = close_daily.index[close_daily.index <= ts]
        if not len(eligible):
            rows.append((np.nan, np.nan))
            continue
        anchor = eligible[-1]
        this_close = close_daily.loc[anchor]
        fwd_week = daily_log_ret[(daily_log_ret.index > anchor) & (daily_log_ret.index <= anchor + pd.Timedelta(days=7))]
        fwd_vol = float(fwd_week.std()) if len(fwd_week) >= 3 else np.nan
        next_eligible = close_daily.index[(close_daily.index > anchor) & (close_daily.index <= anchor + pd.Timedelta(days=8))]
        fwd_ret = float(close_daily.loc[next_eligible[-1]] - this_close) if len(next_eligible) else np.nan
        rows.append((fwd_vol, fwd_ret))
    cot["fwd_week_vol"], cot["next_week_return"] = zip(*rows)
    cot = cot.dropna(subset=["fwd_week_vol", "next_week_return"]).reset_index(drop=True)
    print(f"  {len(cot)} observations with valid forward vol/return")

    print("\n=== Check 1 (fragility claim): does concentration predict ELEVATED forward realized "
          "volatility? ===")
    for side in ["Long", "Short"]:
        col = f"Conc_Net_LE_4_TDR_{side}_All"
        r, p = stats.pearsonr(cot[col], cot["fwd_week_vol"])
        print(f"  {side}-side concentration vs. forward weekly realized vol: r={r:+.4f}, p={p:.4f}")

    print("\n=== Check 2 (crowded-trade-unwind claim): does HIGH concentration on one side predict "
          "a BELOW-average return on that side (contrarian unwind)? ===")
    for side, expected_sign in [("Long", -1), ("Short", 1)]:
        col = f"Conc_Net_LE_4_TDR_{side}_All"
        r, p = stats.pearsonr(cot[col], cot["next_week_return"])
        direction = "consistent with unwind claim" if np.sign(r) == expected_sign else "inconsistent with unwind claim"
        print(f"  {side}-side concentration vs. next-week return: r={r:+.4f}, p={p:.4f} ({direction})")

    print("\n=== Check 3: extreme-concentration weeks (top decile) -- both claims, more direct test ===")
    for side, expected_sign in [("Long", -1), ("Short", 1)]:
        col = f"Conc_Net_LE_4_TDR_{side}_All"
        threshold = cot[col].quantile(0.90)
        extreme = cot[cot[col] >= threshold]
        overall_vol = cot["fwd_week_vol"].mean()
        overall_ret = cot["next_week_return"].mean()
        t_vol, p_vol = stats.ttest_1samp(extreme["fwd_week_vol"], overall_vol)
        t_ret, p_ret = stats.ttest_1samp(extreme["next_week_return"], overall_ret)
        print(f"  {side}-side, top decile (n={len(extreme)}, threshold>={threshold:.1f}%):")
        print(f"    fwd vol: {extreme['fwd_week_vol'].mean():.5f} vs overall {overall_vol:.5f} "
              f"(t={t_vol:.2f}, p={p_vol:.4f})")
        print(f"    next-week return: {extreme['next_week_return'].mean():+.2f}pts vs overall "
              f"{overall_ret:+.2f}pts (t={t_ret:.2f}, p={p_ret:.4f})")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
