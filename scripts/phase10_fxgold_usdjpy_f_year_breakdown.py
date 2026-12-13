"""FX & XAU/USD track, USD/JPY Phase 10 -- year-by-year breakdown
diagnostic on Hypothesis F's own DTWEXBGS-momentum near-miss, completing
the 3-pair picture alongside the already-run EUR/USD+GBP/USD diagnostic
(`phase10_fxgold_eurusd_gbpusd_bb_cc_year_breakdown.py`, Hypotheses BB/CC).

Diagnostic, NOT logged against the variant budget. Hypothesis F's own
dev-block result was a genuine near-miss (r=+0.0453, p=0.0628, correctly
signed); its validation result was weak and non-significant (r=-0.0066,
p=0.8608) -- USD/JPY was the one pair that did NOT show the striking
validation-block reversal EUR/USD and GBP/USD both showed. This diagnostic
checks whether USD/JPY's own dev-block near-miss is, like the other two
pairs, substantially a 2020-alone artifact.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

SYMBOL = "usdjpy"
DTWEXBGS_PATH = "data/external_macro/fred_dtwexbgs.csv"
FULL_START, FULL_END = "2008-01-01", "2024-12-31"


def build_panel(start: str, end: str) -> pd.DataFrame:
    dxy = pd.read_csv(DTWEXBGS_PATH)
    dxy["date_only"] = pd.to_datetime(dxy["observation_date"]).dt.date
    dxy = dxy.sort_values("date_only").reset_index(drop=True)
    dxy["DTWEXBGS"] = pd.to_numeric(dxy["DTWEXBGS"], errors="coerce")
    dxy = dxy.dropna(subset=["DTWEXBGS"]).reset_index(drop=True)
    log_dxy = np.log(dxy["DTWEXBGS"].to_numpy())
    dxy["dxy_mom"] = np.r_[[np.nan], log_dxy[1:] - log_dxy[:-1]]
    dxy = dxy.dropna(subset=["dxy_mom"])

    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.date
    daily = daily.sort_values("date_only").reset_index(drop=True).dropna(subset=["close"])
    log_close = np.log(daily["close"].to_numpy())
    daily["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]

    panel = dxy[["date_only", "dxy_mom"]].merge(
        daily[["date_only", "fwd_ret"]], on="date_only", how="inner"
    )
    panel["year"] = pd.to_datetime(panel["date_only"]).map(lambda d: d.year)
    return panel.dropna(subset=["dxy_mom", "fwd_ret"]).reset_index(drop=True)


def main():
    print("Year-by-year breakdown: DTWEXBGS momentum vs forward USD/JPY return, full 2008-2024.")
    panel = build_panel(FULL_START, FULL_END)
    print(f"Total n={len(panel)}\n")

    print(f"{'Year':<6}{'n':>6}{'r':>10}{'p':>10}")
    print("-" * 32)
    rows = []
    for year, grp in panel.groupby("year"):
        if len(grp) < 20:
            continue
        r, p = stats.pearsonr(grp["dxy_mom"], grp["fwd_ret"])
        rows.append({"year": year, "n": len(grp), "r": r, "p": p})
        flag = " *" if p < 0.10 else ""
        print(f"{year:<6}{len(grp):>6}{r:>+10.4f}{p:>10.4f}{flag}")

    df = pd.DataFrame(rows)
    print("\n" + "=" * 32)
    print("SUMMARY")
    print("=" * 32)
    dev_years = df[df["year"] <= 2021]
    val_years = df[df["year"] >= 2022]
    print(f"Dev years (2008-2021) mean r: {dev_years['r'].mean():+.4f}, "
          f"positive-r years: {(dev_years['r']>0).sum()}/{len(dev_years)}")
    print(f"2020 alone: r={df[df['year']==2020]['r'].values[0]:+.4f}, "
          f"p={df[df['year']==2020]['p'].values[0]:.4f}")
    print(f"Validation years (2022-2024) individual r: "
          f"{dict(zip(val_years['year'], val_years['r'].round(4)))}")


if __name__ == "__main__":
    main()
