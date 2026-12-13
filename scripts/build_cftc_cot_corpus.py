"""Build a clean, filtered CFTC Traders in Financial Futures (TFF) corpus
for USD/JPY, EUR/USD, and GBP/USD currency futures -- a new primary-source
data asset for the FX & XAU/USD track's own COT-positioning candidate
(Kathy Lien seeds #58/#62, "extreme COT speculative positioning as a
precursor to a squeeze/reversal").

Source: CFTC's own public TFF report (https://www.cftc.gov/files/dea/
history/fut_fin_txt_<year>.zip), a primary source per RESEARCH_RULES.md 0.15's own
explicit primary-source list. Downloaded 2010-2026 (the TFF report's own
Asset-Manager/Leveraged-Money breakdown format does not exist before 2010 --
2009 returns HTTP 404, confirmed via direct request; a genuine, disclosed
data-availability limit, not a download failure).

Contract codes (CFTC_Contract_Market_Code): Japanese Yen 097741, Euro FX
099741, British Pound Sterling 096742 -- all CME-listed, all confirmed
present in the raw files.

Output: one clean CSV per currency at data/cftc_cot/<symbol>_tff_weekly.csv,
columns: report_date (the Tuesday as-of date), lev_money_long, lev_money_short,
net_lev_position (long - short), open_interest.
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
    """Note: the 2010-2012 files' own header labels this column
    'Report_Date_as_MM_DD_YYYY', but the actual data in that column is
    already YYYY-MM-DD in every year checked (2010, 2011, 2012, 2013+) --
    a genuine, disclosed CFTC file-labeling inconsistency, not acted on by
    reformatting (the data itself needs no conversion, only the stale
    header name is wrong)."""
    rows = []
    with open(path, encoding="utf-8", errors="replace", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        idx = {name.strip('"'): i for i, name in enumerate(header)}
        code_i = idx["CFTC_Contract_Market_Code"]
        date_i = idx["Report_Date_as_YYYY-MM-DD"] if "Report_Date_as_YYYY-MM-DD" in idx \
            else idx["Report_Date_as_MM_DD_YYYY"]
        oi_i = idx["Open_Interest_All"]
        lev_long_i = idx["Lev_Money_Positions_Long_All"]
        lev_short_i = idx["Lev_Money_Positions_Short_All"]
        for row in reader:
            if len(row) <= max(code_i, date_i, oi_i, lev_long_i, lev_short_i):
                continue
            code = row[code_i].strip().strip('"')
            if code != contract_code:
                continue
            rows.append({
                "report_date": row[date_i].strip().strip('"'),
                "open_interest": row[oi_i].strip(),
                "lev_money_long": row[lev_long_i].strip(),
                "lev_money_short": row[lev_short_i].strip(),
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
        # de-dupe by report_date (shouldn't happen, but check)
        seen = set()
        deduped = []
        for r in all_rows:
            if r["report_date"] in seen:
                continue
            seen.add(r["report_date"])
            deduped.append(r)

        out_path = OUT_DIR / f"{symbol}_tff_weekly.csv"
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["report_date", "open_interest",
                                                     "lev_money_long", "lev_money_short",
                                                     "net_lev_position"])
            writer.writeheader()
            for r in deduped:
                net = int(r["lev_money_long"]) - int(r["lev_money_short"])
                writer.writerow({**r, "net_lev_position": net})

        print(f"{symbol} (code {code}): {len(deduped)} weekly rows, "
              f"{deduped[0]['report_date']} .. {deduped[-1]['report_date']} -> {out_path}")


if __name__ == "__main__":
    main()
