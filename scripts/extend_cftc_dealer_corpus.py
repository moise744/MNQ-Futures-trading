"""Extend the already-built CFTC TFF corpus with Dealer/Intermediary
positioning columns -- the THIRD and final major CFTC TFF trader
classification for this track, completing the trio alongside Leveraged
Money (already tested: Hypotheses G/H/V + cross-pair D/U/P, contrarian
extremity/tail/flow constructions) and Asset Manager (already tested:
Hypothesis II + cross-pair replications, continuation constructions).

Dealer/Intermediary positioning (bank/dealer market-makers -- the
counterparty side that mechanically absorbs client order flow, hence
CFTC's own official description as largely a byproduct of client-facing
business rather than a discretionary directional view) is a behaviorally
distinct third participant class from both Leveraged Money (hedge
funds/CTAs, momentum-chasing/squeeze-prone) and Asset Manager (real-money
institutions, structural longer-horizon holders). No new download needed
-- the raw yearly TFF files already saved at data/cftc_cot/raw/ already
contain Dealer_Positions_Long_All / Dealer_Positions_Short_All columns,
confirmed present via direct inspection before writing this script.

Output: one new CSV per currency at
data/cftc_cot/<symbol>_tff_weekly_dealer.csv (a separate file from the
existing <symbol>_tff_weekly.csv and <symbol>_tff_weekly_assetmgr.csv, so
neither already-closed family's own data dependency is touched), columns:
report_date, dealer_long, dealer_short, net_dealer_position (long - short),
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
        d_long_i = idx["Dealer_Positions_Long_All"]
        d_short_i = idx["Dealer_Positions_Short_All"]
        for row in reader:
            if len(row) <= max(code_i, date_i, oi_i, d_long_i, d_short_i):
                continue
            code = row[code_i].strip().strip('"')
            if code != contract_code:
                continue
            rows.append({
                "report_date": row[date_i].strip().strip('"'),
                "open_interest": row[oi_i].strip(),
                "dealer_long": row[d_long_i].strip(),
                "dealer_short": row[d_short_i].strip(),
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

        out_path = OUT_DIR / f"{symbol}_tff_weekly_dealer.csv"
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["report_date", "open_interest",
                                                     "dealer_long", "dealer_short",
                                                     "net_dealer_position"])
            writer.writeheader()
            for r in deduped:
                net = int(r["dealer_long"]) - int(r["dealer_short"])
                writer.writerow({**r, "net_dealer_position": net})

        print(f"{symbol} (code {code}): {len(deduped)} weekly rows, "
              f"{deduped[0]['report_date']} .. {deduped[-1]['report_date']} -> {out_path}")


if __name__ == "__main__":
    main()
