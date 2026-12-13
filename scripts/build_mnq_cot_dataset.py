"""Builds `data/cot/mnq_cot_2020_2025.csv` from CFTC's raw historical Traders in Financial
Futures (Futures Only) yearly zip archives (`data/cot/fut_fin_txt_YYYY.zip`).

Source: https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalCompressed/index.htm
Freely downloadable, no access restriction found (unlike the still-blocked BLS/FRED/DOL domains
for the unrelated Category 6 CPI/NFP candidate). Raw zips are the source of truth and are kept in
data/cot/ alongside this script's derived output, per this project's convention for data/ohlcv-1m
and data/mbo (keep raw source files, derive everything else reproducibly).

Downloaded once (2026-08-06) for years 2020-2025 via:
    for y in 2020 2021 2022 2023 2024 2025; do
      curl -sSL -o fut_fin_txt_${y}.zip https://www.cftc.gov/files/dea/history/fut_fin_txt_${y}.zip
    done
Re-run this script any time to rebuild the combined CSV from those zips (e.g. after downloading a
newer year's file) -- it does not re-download anything itself, per RESEARCH_RULES.md 0.11's separation of
one-time data acquisition from reproducible derived-data construction.
"""
from __future__ import annotations

import zipfile
from io import BytesIO
from pathlib import Path

import pandas as pd

COT_DIR = Path(__file__).resolve().parent.parent / "data" / "cot"
MARKET_NAME = "MICRO E-MINI NASDAQ-100 INDEX - CHICAGO MERCANTILE EXCHANGE"
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]


def main():
    frames = []
    for year in YEARS:
        zip_path = COT_DIR / f"fut_fin_txt_{year}.zip"
        if not zip_path.exists():
            print(f"  SKIP {year}: {zip_path} not found")
            continue
        with zipfile.ZipFile(zip_path) as zf:
            txt_name = next(n for n in zf.namelist() if n.lower().endswith(".txt"))
            with zf.open(txt_name) as f:
                df = pd.read_csv(BytesIO(f.read()))
        year_rows = df[df["Market_and_Exchange_Names"] == MARKET_NAME].copy()
        print(f"  {year}: {len(year_rows)} weekly rows for MNQ")
        frames.append(year_rows)

    combined = pd.concat(frames).sort_values("Report_Date_as_YYYY-MM-DD").reset_index(drop=True)
    out_path = COT_DIR / "mnq_cot_2020_2025.csv"
    combined.to_csv(out_path, index=False)
    print(f"\n{len(combined)} total weekly observations written to {out_path}")
    print(f"Date range: {combined['Report_Date_as_YYYY-MM-DD'].min()} to "
          f"{combined['Report_Date_as_YYYY-MM-DD'].max()}")


if __name__ == "__main__":
    main()
