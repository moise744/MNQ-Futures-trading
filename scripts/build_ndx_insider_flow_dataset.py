"""MNQ Discovery-phase evidence-gathering: aggregate net insider buying
(SEC Form 4 non-derivative open-market transactions, TRANS_CODE P/S only)
across a set of large, long-tenured Nasdaq-100 constituents, from SEC's
own official quarterly bulk "Insider Transactions Data Sets"
(https://www.sec.gov/data-research/sec-markets-data/insider-transactions-data-sets),
a genuine primary source (RESEARCH_RULES.md 0.15), 2020Q1-2024Q4.

Disclosed limitation, stated up front (RESEARCH_RULES.md 0.6/0.7): the constituent
list below is a fixed, current-knowledge approximation of ~40 large,
long-tenured NDX-100 members (chosen specifically to minimize survivorship/
point-in-time bias by favoring names known to have been continuously in the
index throughout 2020-2024), not a point-in-time-accurate historical
membership list for every date. This is a real, accepted simplification,
not silently glossed over.
"""
from __future__ import annotations

import zipfile
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "sec_insider"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "sec_insider" / "ndx_insider_flow_daily.csv"

# ~40 large, long-tenured NDX-100 constituents (continuously present 2020-2024), a disclosed approximation.
NDX_TICKERS = {
    "AAPL", "MSFT", "AMZN", "GOOGL", "GOOG", "META", "NVDA", "TSLA", "AVGO", "COST",
    "ADBE", "NFLX", "CSCO", "PEP", "CMCSA", "TXN", "QCOM", "AMGN", "INTC", "INTU",
    "AMD", "HON", "SBUX", "GILD", "MU", "BKNG", "ISRG", "MDLZ", "ADP", "VRTX",
    "REGN", "ADI", "LRCX", "PYPL", "MAR", "CSX", "KLAC", "ORLY", "MNST", "FTNT",
    "PAYX", "ROST", "EXC", "XEL", "IDXX", "BIIB", "MCHP", "KHC", "CTAS", "EA",
}

QUARTERS = [(y, q) for y in range(2020, 2025) for q in range(1, 5)]


def parse_quarter(year: int, quarter: int) -> pd.DataFrame:
    zpath = RAW_DIR / f"{year}q{quarter}_form345.zip"
    if not zpath.exists():
        print(f"  MISSING: {zpath}, skipping")
        return pd.DataFrame()
    z = zipfile.ZipFile(zpath)

    sub = pd.read_csv(z.open("SUBMISSION.tsv"), sep="\t", encoding="latin-1",
                       usecols=["ACCESSION_NUMBER", "ISSUERTRADINGSYMBOL"], dtype=str)
    sub = sub[sub["ISSUERTRADINGSYMBOL"].isin(NDX_TICKERS)]
    if sub.empty:
        return pd.DataFrame()

    trans = pd.read_csv(
        z.open("NONDERIV_TRANS.tsv"), sep="\t", encoding="latin-1",
        usecols=["ACCESSION_NUMBER", "TRANS_DATE", "TRANS_CODE", "TRANS_SHARES",
                 "TRANS_PRICEPERSHARE", "TRANS_ACQUIRED_DISP_CD"],
        dtype=str,
    )
    # Open-market purchases (P, acquired) and sales (S, disposed) only -- excludes
    # grants/awards/gifts/option-exercises, which are not genuine open-market
    # "smart money" signals in the same sense.
    trans = trans[trans["TRANS_CODE"].isin(["P", "S"])]
    trans = trans.merge(sub, on="ACCESSION_NUMBER", how="inner")
    if trans.empty:
        return pd.DataFrame()

    trans["TRANS_DATE"] = pd.to_datetime(trans["TRANS_DATE"], format="%d-%b-%Y", errors="coerce")
    trans["TRANS_SHARES"] = pd.to_numeric(trans["TRANS_SHARES"], errors="coerce")
    trans["TRANS_PRICEPERSHARE"] = pd.to_numeric(trans["TRANS_PRICEPERSHARE"], errors="coerce")
    trans = trans.dropna(subset=["TRANS_DATE", "TRANS_SHARES", "TRANS_PRICEPERSHARE"])
    trans["dollar_value"] = trans["TRANS_SHARES"] * trans["TRANS_PRICEPERSHARE"]
    trans["signed_value"] = trans.apply(
        lambda r: r["dollar_value"] if r["TRANS_CODE"] == "P" else -r["dollar_value"], axis=1
    )
    return trans[["TRANS_DATE", "ISSUERTRADINGSYMBOL", "TRANS_CODE", "dollar_value", "signed_value"]]


def main():
    all_frames = []
    for y, q in QUARTERS:
        print(f"Parsing {y}Q{q} ...")
        df = parse_quarter(y, q)
        if not df.empty:
            print(f"  {len(df)} qualifying NDX-constituent open-market transactions")
            all_frames.append(df)

    full = pd.concat(all_frames, ignore_index=True)
    print(f"\nTotal qualifying transactions: {len(full)}")

    daily = full.groupby("TRANS_DATE").agg(
        net_signed_value=("signed_value", "sum"),
        buy_value=("dollar_value", lambda s: full.loc[s.index][full.loc[s.index, "TRANS_CODE"] == "P"]["dollar_value"].sum()),
        n_transactions=("signed_value", "count"),
    ).reset_index().rename(columns={"TRANS_DATE": "date"})
    daily = daily.sort_values("date").reset_index(drop=True)

    # Boundary-case check: the well-documented March-April 2020 COVID-crash insider-BUYING
    # spike (widely reported at the time -- corporate insiders stepping in to buy their own
    # depressed stock) should show up as an unusually strong net-positive stretch.
    covid_window = daily[(daily["date"] >= "2020-03-01") & (daily["date"] <= "2020-04-30")]
    covid_mean = covid_window["net_signed_value"].mean()
    overall_mean = daily["net_signed_value"].mean()
    print(f"\nBoundary check: COVID-window (Mar-Apr 2020) mean net insider flow = {covid_mean:,.0f}, "
          f"overall mean = {overall_mean:,.0f}")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    daily.to_csv(OUT_PATH, index=False)
    print(f"\nSaved {len(daily)} daily observations to {OUT_PATH}")
    print(f"Date range: {daily['date'].min()} to {daily['date'].max()}")


if __name__ == "__main__":
    main()
