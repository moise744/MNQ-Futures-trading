"""Finishing the one genuinely unresolved thread from the "unique edge" search
(`reports/COT_CONCENTRATION_EVIDENCE_GATHERING.md`): does short-side trader
concentration carry INDEPENDENT information about forward volatility, once
Leveraged Money's own short-side position size is properly controlled for --
not via a single-predictor residualization (the earlier, cruder check), but
a real joint (multiple) regression with both predictors entered together,
so each coefficient's own significance reflects its contribution net of the
other, and their interaction is checked explicitly rather than assumed away.

Owner directed continued hunting after a direct recommendation to pause --
this is that continued search done honestly: finishing an already-flagged
open question with owned data, not a fresh unmotivated guess or a re-tuned
Pine Script parameter search.

Not a pre-registered hypothesis test. Discovery-phase (RESEARCH_RULES.md 0.20). No
decision rule; not logged against the variant budget.
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from engine.corpus import load_continuous_front_month

COT_PATH = "data/cot/mnq_cot_2020_2025.csv"


def build_panel() -> pd.DataFrame:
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

    cot["conc_short"] = cot["Conc_Net_LE_4_TDR_Short_All"]
    cot["lev_short_pct_oi"] = cot["Lev_Money_Positions_Short_All"] / cot["Open_Interest_All"]
    cot = cot.dropna(subset=["fwd_week_vol", "conc_short", "lev_short_pct_oi"]).reset_index(drop=True)
    return cot


def main():
    print("Building panel...")
    cot = build_panel()
    print(f"  {len(cot)} usable weekly observations")

    # Standardize predictors so coefficients are directly comparable in magnitude.
    conc_z = (cot["conc_short"] - cot["conc_short"].mean()) / cot["conc_short"].std()
    lev_z = (cot["lev_short_pct_oi"] - cot["lev_short_pct_oi"].mean()) / cot["lev_short_pct_oi"].std()
    y = cot["fwd_week_vol"].to_numpy()

    print("\n=== Step 1: each predictor alone (for reference, matches earlier single-predictor checks) ===")
    for name, x in [("concentration (short)", conc_z), ("lev money short %OI (level)", lev_z)]:
        r, p = stats.pearsonr(x, y)
        print(f"  {name}: r={r:+.4f}, p={p:.4f}")

    print("\n=== Step 2: JOINT regression -- both predictors together, forward volatility as target ===")
    X = sm.add_constant(pd.DataFrame({"conc_short_z": conc_z, "lev_short_pct_oi_z": lev_z}))
    model = sm.OLS(y, X).fit()
    print(model.summary())

    print("\n=== Step 3: interaction term -- does concentration's effect depend on how large the "
          "aggregate short position already is? ===")
    interaction = conc_z * lev_z
    X2 = sm.add_constant(pd.DataFrame({
        "conc_short_z": conc_z, "lev_short_pct_oi_z": lev_z, "interaction": interaction,
    }))
    model2 = sm.OLS(y, X2).fit()
    print(model2.summary())

    print("\n=== Step 4: honest interpretation ===")
    conc_coef = model.params["conc_short_z"]
    conc_p = model.pvalues["conc_short_z"]
    lev_coef = model.params["lev_short_pct_oi_z"]
    lev_p = model.pvalues["lev_short_pct_oi_z"]
    print(f"  Concentration's OWN coefficient, controlling for level: {conc_coef:+.6f} (p={conc_p:.4f})")
    print(f"  Level's OWN coefficient, controlling for concentration: {lev_coef:+.6f} (p={lev_p:.4f})")
    if conc_p < 0.05 and lev_p >= 0.05:
        print("  -> Concentration carries INDEPENDENT information; level does not, once concentration is known.")
    elif lev_p < 0.05 and conc_p >= 0.05:
        print("  -> Level carries the real information; concentration was likely just a proxy for it (this was "
              "the concern flagged in the original report).")
    elif conc_p < 0.05 and lev_p < 0.05:
        print("  -> BOTH carry independent information -- a genuinely richer, two-factor signal, worth developing.")
    else:
        print("  -> NEITHER is significant once entered jointly -- the earlier single-predictor significance was "
              "likely a collinearity/confounding artifact, not two real, separable effects.")

    print("\nDiscovery-phase, not a pre-registered trial. No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
