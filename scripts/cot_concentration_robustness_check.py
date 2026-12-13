"""Robustness follow-up to `scripts/cot_concentration_evidence_gathering.py`'s
short-side-concentration-predicts-volatility finding (the most promising
result of this session's "find a unique edge" push): (1) is it stable
across regimes (2020 vs. 2021-2023, the same caution this session applied
to VIX/SKEW after both showed instability), and (2) does it replicate at
the 8-largest-trader concentration definition, not just the 4-largest?

Still Discovery-phase evidence-gathering. No decision rule. Not logged
against the variant budget.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month

COT_PATH = "data/cot/mnq_cot_2020_2025.csv"


def build_cot_with_forward_stats() -> pd.DataFrame:
    cot = pd.read_csv(COT_PATH, parse_dates=["Report_Date_as_YYYY-MM-DD"])
    cot = cot.sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)

    ohlcv = load_continuous_front_month(start=date(2020, 1, 1), end=date(2025, 12, 31))
    close_daily = ohlcv["close"].resample("1D").last().dropna()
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
    cot["year"] = cot["Report_Date_as_YYYY-MM-DD"].dt.year
    return cot


def main():
    print("Rebuilding COT + forward-vol/return panel...")
    cot = build_cot_with_forward_stats()
    print(f"  {len(cot)} usable weekly observations")

    print("\n=== Robustness check 1: regime stability of SHORT-side 4-trader concentration -> "
          "forward volatility, by year ===")
    for yr in [2020, 2021, 2022, 2023, 2024, 2025]:
        sub = cot[cot["year"] == yr]
        if len(sub) < 15:
            print(f"  {yr}: n={len(sub)}, too few observations, skipped")
            continue
        r, p = stats.pearsonr(sub["Conc_Net_LE_4_TDR_Short_All"], sub["fwd_week_vol"])
        print(f"  {yr}: n={len(sub)}, r={r:+.4f}, p={p:.4f}")

    print("\n=== Robustness check 2: does the effect replicate at the 8-largest-trader definition? ===")
    for side in ["Long", "Short"]:
        col = f"Conc_Net_LE_8_TDR_{side}_All"
        r, p = stats.pearsonr(cot[col], cot["fwd_week_vol"])
        print(f"  {side}-side (8-trader) concentration vs. forward weekly realized vol: r={r:+.4f}, p={p:.4f}")

    print("\n=== Robustness check 3: full-sample multivariate check -- does short-side 4-trader "
          "concentration still matter once controlling for the overall OI-weighted level of "
          "Leveraged Money's own short positioning (a simpler, already-tested explanation)? ===")
    cot["lev_short_pct_oi"] = cot["Lev_Money_Positions_Short_All"] / cot["Open_Interest_All"]
    partial_r_num = stats.pearsonr(cot["Conc_Net_LE_4_TDR_Short_All"], cot["fwd_week_vol"])[0]
    # Simple partial correlation via residualization.
    from numpy.polynomial import polynomial as P
    def residualize(y, x):
        b = np.polyfit(x, y, 1)
        return y - np.polyval(b, x)
    resid_conc = residualize(cot["Conc_Net_LE_4_TDR_Short_All"].to_numpy(), cot["lev_short_pct_oi"].to_numpy())
    resid_vol = residualize(cot["fwd_week_vol"].to_numpy(), cot["lev_short_pct_oi"].to_numpy())
    partial_r, partial_p = stats.pearsonr(resid_conc, resid_vol)
    print(f"  Raw correlation (no control): r={partial_r_num:+.4f}")
    print(f"  Partial correlation controlling for Lev-Money short %OI level: r={partial_r:+.4f}, p={partial_p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
