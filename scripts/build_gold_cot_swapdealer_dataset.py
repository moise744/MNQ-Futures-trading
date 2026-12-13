"""Extends the same proven COT-parsing logic to the Swap Dealer category,
from the SAME already-downloaded raw CFTC archives -- no new data
acquisition, per RESEARCH_RULES.md 0.18/0.11.
"""
from __future__ import annotations

import zipfile
from io import BytesIO
from pathlib import Path

import pandas as pd

COT_DIR = Path(__file__).resolve().parent.parent / "data" / "cot_gold"
MARKET_NAME = "GOLD - COMMODITY EXCHANGE INC."
YEARS = list(range(2010, 2019))


def main():
    frames = []
    for year in YEARS:
        zip_path = COT_DIR / f"fut_disagg_txt_{year}.zip"
        if not zip_path.exists():
            print(f"  SKIP {year}: {zip_path} not found")
            continue
        with zipfile.ZipFile(zip_path) as zf:
            txt_name = next(n for n in zf.namelist() if n.lower().endswith(".txt"))
            with zf.open(txt_name) as f:
                df = pd.read_csv(BytesIO(f.read()), low_memory=False)
        year_rows = df[df["Market_and_Exchange_Names"].str.strip() == MARKET_NAME].copy()
        print(f"  {year}: {len(year_rows)} weekly rows for gold")
        frames.append(year_rows)

    combined = pd.concat(frames).reset_index(drop=True)
    combined["report_date"] = pd.to_datetime(combined["As_of_Date_In_Form_YYMMDD"].astype(str), format="%y%m%d")
    combined = combined.sort_values("report_date").reset_index(drop=True)
    keep_cols = ["report_date", "Swap_Positions_Long_All", "Swap__Positions_Short_All",
                 "Open_Interest_All"]
    out = combined[keep_cols].copy()
    out["net_swap_dealer"] = out["Swap_Positions_Long_All"] - out["Swap__Positions_Short_All"]

    out_path = COT_DIR / "gold_cot_swapdealer_2010_2018.csv"
    out.to_csv(out_path, index=False)
    print(f"\nWrote {len(out)} weekly rows to {out_path}")
    print(out[["report_date", "net_swap_dealer"]].describe())


if __name__ == "__main__":
    main()
