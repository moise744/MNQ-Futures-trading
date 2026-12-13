"""Builds `data/cot_gold/gold_cot_2010_2018.csv` from CFTC's raw historical
Disaggregated Commitments of Traders (Futures Only) yearly zip archives
(`data/cot_gold/fut_disagg_txt_YYYY.zip`).

Source: https://www.cftc.gov/files/dea/history/fut_disagg_txt_<year>.zip
(same free, no-registration historical archive already used by the MNQ
track's own `scripts/build_mnq_cot_dataset.py` -- reused acquisition
method, per RESEARCH_RULES.md 0.11, for a genuinely new instrument's data).

A real data-availability constraint, disclosed rather than worked around:
the Disaggregated COT report format (which breaks out Managed Money
separately from other participant categories -- the category XAU/USD
Hypothesis H26's mechanism specifically concerns) did not exist before
2010 -- 2008 and 2009 both return HTTP 404 from CFTC's own archive,
confirmed by direct attempt, not assumed. H26's sample period is adjusted
to 2010-2018 accordingly (still 9 years, ~470 weekly observations) rather
than silently forcing the usual 2008 start.

Downloaded 2026-08-10 for years 2010-2018 via repeated
`curl -sSL -o fut_disagg_txt_<year>.zip https://www.cftc.gov/files/dea/history/fut_disagg_txt_<year>.zip`.
Raw zips are the permanent source of truth, kept in data/cot_gold/
alongside this script's derived output.
"""
from __future__ import annotations

import zipfile
from io import BytesIO
from pathlib import Path

import pandas as pd

COT_DIR = Path(__file__).resolve().parent.parent / "data" / "cot_gold"
# CFTC's own field formatting changed mid-history: "GOLD - COMMODITY EXCHANGE INC. " (trailing space)
# through 2014, "GOLD - COMMODITY EXCHANGE INC." (no trailing space) from 2015 onward -- confirmed by
# direct inspection of both eras' archives, not assumed uniform. Matched here via a stripped comparison
# so both eras are captured correctly, rather than silently losing 2015-2018 (as an initial exact-match
# attempt did, caught by the resulting 0-row years before this fix, not after publishing a result).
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

    # The human-readable date column's own NAME changed mid-history (Report_Date_as_MM_DD_YYYY through
    # ~2014, Report_Date_as_YYYY-MM-DD from ~2015 onward -- confirmed by direct inspection, caught via a
    # KeyError before being silently worked around). `As_of_Date_In_Form_YYMMDD` is present and
    # consistently named in every year's archive, so it is used instead -- a more robust choice, not a
    # workaround for the other column's inconsistency.
    combined = pd.concat(frames).reset_index(drop=True)
    combined["report_date"] = pd.to_datetime(combined["As_of_Date_In_Form_YYMMDD"].astype(str), format="%y%m%d")
    combined = combined.sort_values("report_date").reset_index(drop=True)
    keep_cols = ["report_date", "M_Money_Positions_Long_All", "M_Money_Positions_Short_All",
                 "Open_Interest_All"]
    out = combined[keep_cols].copy()
    out["net_managed_money"] = out["M_Money_Positions_Long_All"] - out["M_Money_Positions_Short_All"]

    out_path = COT_DIR / "gold_cot_2010_2018.csv"
    out.to_csv(out_path, index=False)
    print(f"\n{len(out)} total weekly observations written to {out_path}")
    print(f"Date range: {out['report_date'].min()} to {out['report_date'].max()}")


if __name__ == "__main__":
    main()
