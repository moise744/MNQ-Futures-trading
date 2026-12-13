"""XAU/USD track, Phase 5 (Hypothesis H59) -- US Economic Policy Uncertainty
(EPU) Index, monthly, from its own official public source
(policyuncertainty.com, Baker/Bloom/Davis), no API key required.

A genuine data-access finding disclosed alongside this download (RESEARCH_RULES.md
0.18): the companion Geopolitical Risk (GPR) Index
(matteoiacoviello.com) was also checked and found BLOCKED -- the host
failed to connect on two separate attempts with different timeout
settings -- and is not pursued in this session.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import requests

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "epu_raw.xlsx"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "epu_monthly.csv"


def main():
    url = "https://www.policyuncertainty.com/media/US_Policy_Uncertainty_Data.xlsx"
    print(f"Fetching EPU index from {url} ...")
    resp = requests.get(url, timeout=30, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    RAW_PATH.write_bytes(resp.content)
    print(f"  Saved raw file to {RAW_PATH}")

    xl = pd.ExcelFile(RAW_PATH)
    df = xl.parse(xl.sheet_names[0])
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df["Month"] = pd.to_numeric(df["Month"], errors="coerce")
    df = df.dropna(subset=["Year", "Month", "News_Based_Policy_Uncert_Index"]).reset_index(drop=True)
    df["Year"] = df["Year"].astype(int)
    df["Month"] = df["Month"].astype(int)
    df = df.sort_values(["Year", "Month"]).reset_index(drop=True)
    df["date"] = pd.to_datetime(dict(year=df["Year"], month=df["Month"], day=1))

    # Boundary-case check: EPU's own well-documented spikes -- the 2008-2009 financial crisis and the
    # 2020 COVID onset should both show up as elevated readings well above the series' own long-run mean.
    mean_val = df["News_Based_Policy_Uncert_Index"].mean()
    crisis_2008 = df[(df["Year"] == 2008) & (df["Month"].isin([10, 11, 12]))]["News_Based_Policy_Uncert_Index"].mean()
    covid_2020 = df[(df["Year"] == 2020) & (df["Month"].isin([3, 4]))]["News_Based_Policy_Uncert_Index"].mean()
    assert crisis_2008 > mean_val, f"Boundary-case check FAILED: 2008 crisis reading {crisis_2008} not above mean {mean_val}"
    assert covid_2020 > mean_val, f"Boundary-case check FAILED: 2020 COVID reading {covid_2020} not above mean {mean_val}"
    print(f"Boundary-case check passed: both the 2008 financial crisis ({crisis_2008:.1f}) and 2020 COVID "
          f"onset ({covid_2020:.1f}) readings exceed the series' own long-run mean ({mean_val:.1f})")

    out = df[["date", "News_Based_Policy_Uncert_Index"]].rename(columns={"News_Based_Policy_Uncert_Index": "epu"})
    out.to_csv(OUT_PATH, index=False)
    print(f"{len(out)} monthly EPU observations written to {OUT_PATH}")
    print(f"Date range: {out['date'].min().date()} to {out['date'].max().date()}")


if __name__ == "__main__":
    main()
