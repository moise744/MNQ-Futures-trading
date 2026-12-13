"""Extend the already-built CFTC TFF corpus with Asset Manager (real-money/
institutional) positioning columns -- a genuinely new, distinct trader
classification from the Leveraged Money data already extracted and tested
(Hypotheses G/H/V and their cross-pair replications D/U/P, all contrarian
extremity/tail/flow constructions). Asset Manager positioning (pension
funds, insurance companies, mutual funds -- structural, longer-horizon
"real money") is a behaviorally distinct participant class from Leveraged
Money (hedge funds/CTAs, more associated with short-term momentum-chasing
and squeeze dynamics) -- no new download needed, the raw yearly TFF files
already saved at data/cftc_cot/raw/ already contain
Asset_Mgr_Positions_Long_All / Asset_Mgr_Positions_Short_All columns,
confirmed present via direct inspection before writing this script.

Output: one new CSV per currency at
data/cftc_cot/<symbol>_tff_weekly_assetmgr.csv (a separate file from the
existing <symbol>_tff_weekly.csv, so the already-closed Leveraged-Money
hypotheses' own data dependency is untouched), columns: report_date,
asset_mgr_long, asset_mgr_short, net_asset_mgr_position (long - short),
open_interest.
"""
from __future__ import annotations

import csv
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "cftc_cot" / "raw"
OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "cftc_cot"

CONTRACTS = {
    "usdjpy": "097741",  # Japanese Yen
    "eurusd": "099741",  # Euro FX
    "gbpusd": "096742",  # British Pound Sterling
}


def parse_year_file(path: Path, contract_code: str) -> list[dict]:
    rows = []
    with open(path, encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        idx = {name.strip('"'): i for i, name in enumerate(header)}
        code_i = idx["CFTC_Contract_Market_Code"]
        date_i = idx["Report_Date_as_YYYY-MM-DD"] if "Report_Date_as_YYYY-MM-DD" in idx \
            else idx["Report_Date_as_MM_DD_YYYY"]
        oi_i = idx["Open_Interest_All"]
        am_long_i = idx["Asset_Mgr_Positions_Long_All"]
        am_short_i = idx["Asset_Mgr_Positions_Short_All"]
        for row in reader:
            if len(row) <= max(code_i, date_i, oi_i, am_long_i, am_short_i):
                continue
            code = row[code_i].strip().strip('"')
            if code != contract_code:
                continue
            rows.append({
                "report_date": row[date_i].strip().strip('"'),
                "open_interest": row[oi_i].strip(),
                "asset_mgr_long": row[am_long_i].strip(),
                "asset_mgr_short": row[am_short_i].strip(),
            })
    return rows


def main():
    OUT_DIR.mkdir(exist_ok=True)
    year_dirs = sorted(RAW_DIR.glob("extracted_fut_fin_*"))
    print(f"Found {len(year_dirs)} yearly extracted directories")

    for symbol, code in CONTRACTS.items():
        all_rows = []
        for yd in year_dirs:
            txt_files = list(yd.glob("*.txt"))
            if not txt_files:
                print(f"  WARNING: no .txt file in {yd}")
                continue
            rows = parse_year_file(txt_files[0], code)
            all_rows.extend(rows)

        all_rows.sort(key=lambda r: r["report_date"])
        seen = set()
        deduped = []
        for r in all_rows:
            if r["report_date"] in seen:
                continue
            seen.add(r["report_date"])
            deduped.append(r)

        out_path = OUT_DIR / f"{symbol}_tff_weekly_assetmgr.csv"
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["report_date", "open_interest",
                                                     "asset_mgr_long", "asset_mgr_short",
                                                     "net_asset_mgr_position"])
            writer.writeheader()
            for r in deduped:
                net = int(r["asset_mgr_long"]) - int(r["asset_mgr_short"])
                writer.writerow({**r, "net_asset_mgr_position": net})

        print(f"{symbol} (code {code}): {len(deduped)} weekly rows, "
              f"{deduped[0]['report_date']} .. {deduped[-1]['report_date']} -> {out_path}")


if __name__ == "__main__":
    main()
