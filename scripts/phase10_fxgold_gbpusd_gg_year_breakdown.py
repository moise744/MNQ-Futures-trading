"""FX & XAU/USD track, GBP/USD Phase 10 -- year-by-year breakdown
diagnostic on Hypothesis GG's own DTWEXAFEGS-momentum result, which showed
a genuinely ambiguous shape: a correctly-signed near-miss in development
(2008-2021, p=0.0790) and a wrong-signed near-miss in validation
(2022-2024, p=0.0667) -- two individually-marginal results pointing
opposite directions.

Diagnostic, NOT logged against the variant budget -- matches this
project's own established practice (e.g.
`scripts/phase10_fxgold_usdjpy_ad_cpcv_validation_block.py`,
MNQ-track year-breakdown diagnostics on Hypotheses EEEE/HHHH/etc.) of
running a budget-free Phase 10 robustness/characterization check on an
already-closed result rather than spending a fresh trial. Purpose: does
the dev/validation sign flip reflect a genuine year-by-year regime change
(e.g. a clean pre/post-2022 split), or is the relationship just noisy
throughout, with the dev/validation split arbitrarily landing on opposite
sides of a a true near-zero relationship?
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

from engine.fx_corpus import load_range, resample

SYMBOL = "gbpusd"
DTWEXAFEGS_PATH = "data/external_macro/fred_dtwexafegs.csv"
FULL_START, FULL_END = "2008-01-01", "2024-12-31"


def build_panel(start: str, end: str) -> pd.DataFrame:
    dxy = pd.read_csv(DTWEXAFEGS_PATH)
    dxy["date_only"] = pd.to_datetime(dxy["observation_date"]).dt.date
    dxy = dxy.sort_values("date_only").reset_index(drop=True)
    dxy["DTWEXAFEGS"] = pd.to_numeric(dxy["DTWEXAFEGS"], errors="coerce")
    dxy = dxy.dropna(subset=["DTWEXAFEGS"]).reset_index(drop=True)
    log_dxy = np.log(dxy["DTWEXAFEGS"].to_numpy())
    dxy["dtwexafegs_mom"] = np.r_[[np.nan], log_dxy[1:] - log_dxy[:-1]]
    dxy = dxy.dropna(subset=["dtwexafegs_mom"])

    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None).dt.date
    daily = daily.sort_values("date_only").reset_index(drop=True).dropna(subset=["close"])
    log_close = np.log(daily["close"].to_numpy())
    daily["fwd_ret"] = np.r_[log_close[1:] - log_close[:-1], [np.nan]]

    panel = dxy[["date_only", "dtwexafegs_mom"]].merge(
        daily[["date_only", "fwd_ret"]], on="date_only", how="inner"
    )
    panel["year"] = pd.to_datetime(panel["date_only"]).map(lambda d: d.year)
    return panel.dropna(subset=["dtwexafegs_mom", "fwd_ret"]).reset_index(drop=True)


def main():
    print("Loading full 2008-2024 GBP/USD + DTWEXAFEGS panel for year-by-year breakdown...")
    panel = build_panel(FULL_START, FULL_END)
    print(f"Total n={len(panel)}\n")

    print(f"{'Year':<6}{'n':>6}{'r':>10}{'p':>10}  sign")
    print("-" * 45)
    rows = []
    for year, grp in panel.groupby("year"):
        if len(grp) < 20:
            continue
        r, p = stats.pearsonr(grp["dtwexafegs_mom"], grp["fwd_ret"])
        sign = "neg (predicted)" if r < 0 else "pos (wrong)"
        rows.append({"year": year, "n": len(grp), "r": r, "p": p})
        flag = " *" if p < 0.10 else ""
        print(f"{year:<6}{len(grp):>6}{r:>+10.4f}{p:>10.4f}  {sign}{flag}")

    df = pd.DataFrame(rows)
    print("\n" + "=" * 45)
    print("SUMMARY")
    print("=" * 45)
    neg_years = df[df["r"] < 0]
    pos_years = df[df["r"] >= 0]
    print(f"Years with negative (predicted-direction) r: {len(neg_years)}/{len(df)} "
          f"-> {list(neg_years['year'])}")
    print(f"Years with positive (wrong-direction) r:      {len(pos_years)}/{len(df)} "
          f"-> {list(pos_years['year'])}")
    print(f"\nDev block (2008-2021) own years' mean r:  {df[df['year']<=2021]['r'].mean():+.4f}")
    print(f"Validation block (2022-2024) own years' mean r: {df[df['year']>=2022]['r'].mean():+.4f}")
    print("\nNo single year individually clears p<0.05 in isolation (expected -- yearly n is much")
    print("smaller than the pooled dev/validation blocks); this diagnostic instead checks whether")
    print("sign flips cluster into a clean regime break or scatter unsystematically year to year.")


if __name__ == "__main__":
    main()
