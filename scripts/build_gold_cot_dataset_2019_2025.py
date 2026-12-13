"""Extends `data/cot_gold/gold_cot_2010_2018.csv` (built by the original,
frozen `build_gold_cot_dataset.py`, archived pre-v18 program) with fresh
2019-2025 coverage, needed for a genuinely NEW test of gold COT positioning
under the CURRENT program's own methodology (two-gate dev/validation split,
CPCV, replication) -- not a reopening of the archived H26/H34 XAU/USD-macro
ledger (65/65, frozen), which used this same 2010-2018-era data under a
different program's own methodology (Part II Sec II.13: starting research
under a new program, or with genuinely extended data, is never a reopening).

Source: https://www.cftc.gov/files/dea/history/fut_disagg_txt_<year>.zip
(identical acquisition method as the original script). Downloaded fresh
this session for 2019-2025.

Output: `data/cot_gold/gold_cot_2019_2025.csv`, same schema as the original
2010-2018 file, so the two can be concatenated directly.
"""
from __future__ import annotations

import zipfile
from io import BytesIO
from pathlib import Path

import pandas as pd

COT_DIR = Path(__file__).resolve().parent.parent / "data" / "cot_gold"
MARKET_NAME = "GOLD - COMMODITY EXCHANGE INC."
YEARS = list(range(2019, 2026))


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
    keep_cols = ["report_date", "M_Money_Positions_Long_All", "M_Money_Positions_Short_All",
                 "Open_Interest_All"]
    out = combined[keep_cols].copy()
    out["net_managed_money"] = out["M_Money_Positions_Long_All"] - out["M_Money_Positions_Short_All"]

    out_path = COT_DIR / "gold_cot_2019_2025.csv"
    out.to_csv(out_path, index=False)
    print(f"\n{len(out)} total weekly observations written to {out_path}")
    print(f"Date range: {out['report_date'].min()} to {out['report_date'].max()}")


if __name__ == "__main__":
    main()
