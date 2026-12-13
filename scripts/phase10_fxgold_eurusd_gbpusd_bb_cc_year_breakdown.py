"""FX & XAU/USD track, EUR/USD + GBP/USD Phase 10 -- year-by-year
breakdown diagnostic on the DTWEXBGS (broad dollar index) momentum
family's own striking validation-block reversal (Hypotheses BB and CC),
where both pairs showed a significant, wrong-signed dxy_mom coefficient in
2022-2024 with near-identical magnitudes (+0.138 vs +0.140).

Diagnostic, NOT logged against the variant budget -- matches this
project's own established practice. Purpose: is the 2022-2024 reversal a
clean, stable multi-year regime (as GBP/USD's own DTWEXAFEGS diagnostic
found for its own validation block), or is it itself concentrated in one
particular year within 2022-2024, and does the same 2020-type single-year
artifact explain the pre-2022 (dev-block) picture here too?
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

DTWEXBGS_PATH = "data/external_macro/fred_dtwexbgs.csv"
FULL_START, FULL_END = "2008-01-01", "2024-12-31"


def build_panel(symbol: str, start: str, end: str) -> pd.DataFrame:
    dxy = pd.read_csv(DTWEXBGS_PATH)
    dxy["date_only"] = pd.to_datetime(dxy["observation_date"]).dt.date
    dxy = dxy.sort_values("date_only").reset_index(drop=True)
    dxy["DTWEXBGS"] = pd.to_numeric(dxy["DTWEXBGS"], errors="coerce")
    dxy = dxy.dropna(subset=["DTWEXBGS"]).reset_index(drop=True)
    log_dxy = np.log(dxy["DTWEXBGS"].to_numpy())
    dxy["dxy_mom"] = np.r_[[np.nan], log_dxy[1:] - log_dxy[:-1]]
    dxy = dxy.dropna(subset=["dxy_mom"])

    minute = load_range(symbol, start, end)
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


def year_breakdown(symbol: str, label: str):
    panel = build_panel(symbol, FULL_START, FULL_END)
    print(f"\n{'=' * 78}\n{label} -- {symbol.upper()} (n={len(panel)})\n{'=' * 78}")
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
    return pd.DataFrame(rows)


def main():
    print("Year-by-year breakdown of DTWEXBGS momentum vs forward return, EUR/USD and GBP/USD, full 2008-2024.")
    eur_df = year_breakdown("eurusd", "EUR/USD")
    gbp_df = year_breakdown("gbpusd", "GBP/USD")

    print(f"\n{'=' * 78}\nSUMMARY\n{'=' * 78}")
    for name, df in [("EUR/USD", eur_df), ("GBP/USD", gbp_df)]:
        val_years = df[df["year"] >= 2022]
        dev_years = df[df["year"] <= 2021]
        print(f"\n{name}:")
        print(f"  Dev years (2008-2021) mean r: {dev_years['r'].mean():+.4f}, "
              f"positive-r years: {(dev_years['r']>0).sum()}/{len(dev_years)}")
        print(f"  Validation years (2022-2024) individual r: "
              f"{dict(zip(val_years['year'], val_years['r'].round(4)))}")
        print(f"  Validation years all same sign as pooled reversal (+)? "
              f"{(val_years['r'] > 0).all()}")


if __name__ == "__main__":
    main()
