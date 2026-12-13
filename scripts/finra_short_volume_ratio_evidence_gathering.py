"""MNQ Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free):
does aggregate daily short-sale-volume RATIO (short volume / total volume)
across NDX-100 constituents predict forward MNQ returns?

New primary source, never before used on this project: FINRA's own
Consolidated NMS Daily Short Sale Volume Files
(https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data/
daily-short-sale-volume-files) -- free, no key, no registration, a
predictable per-date URL
(https://cdn.finra.org/equity/regsho/daily/CNMSshvol{YYYYMMDD}.txt),
pipe-delimited, coverage from 2018-08-01 onward -- comfortably spans MNQ's
own 2020-2024 dev+validation window. Verified accessible and well-formed
via a direct single-day fetch before building this script.

Mechanism (RESEARCH_RULES.md 0.6): short sellers are, on average, informed traders
(Diether, Lee & Werner 2009, "Short-Sale Strategies and Return
Predictability", Review of Financial Studies -- a real, peer-reviewed,
independently-citable academic source, not a retail/practitioner claim).
An elevated aggregate short-sale-volume ratio across large NDX-100
constituents reflects genuine bearish informed positioning, predicting
LOWER subsequent returns -- the mirror-opposite direction and predictor
type from the already-SUPPORTED Hypothesis TTTTTT (SEC Form 4 insider
BUYING, predicting HIGHER subsequent returns), reusing TTTTTT's own
identical NDX-100 constituent list (RESEARCH_RULES.md 0.11) and aggregation
philosophy for direct comparability, but drawing on a structurally
different data source (realized daily trading activity, not periodic
regulatory disclosure) and a different, independently-citable mechanism.

Genuinely distinct from CFTC COT (futures positioning, not equity trading
activity) and from every options-implied predictor already tested (VIX/
VXN/GEX/SKEW). Full-text search of reports/ and scripts/ confirms no
prior MNQ or FX-track hypothesis has used FINRA short-sale-volume data.

Pilot scope: 2022 only (the year this project has repeatedly found to be
a genuine MNQ volatility/regime outlier, and a natural first check given
download cost) -- a free Discovery-phase check to gauge whether a genuine
signal exists before committing to the full multi-year download and a
formal trial. Deliberately mirrors TTTTTT's own 20-day rolling-window,
10-day-forward-return convention for direct comparability.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from datetime import date

import numpy as np
import pandas as pd
import requests
from scipy import stats

from engine.corpus import load_continuous_front_month
from scripts.build_ndx_insider_flow_dataset import NDX_TICKERS

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "finra_short_volume" / "raw"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "finra_short_volume" / "ndx_short_vol_ratio_pilot_2022.csv"
RAW_DIR.mkdir(parents=True, exist_ok=True)

BASE_URL = "https://cdn.finra.org/equity/regsho/daily/CNMSshvol{date}.txt"


def download_day(date_str: str) -> Path | None:
    fpath = RAW_DIR / f"{date_str}.txt"
    if fpath.exists() and fpath.stat().st_size > 0:
        return fpath
    url = BASE_URL.format(date=date_str)
    try:
        resp = requests.get(url, timeout=15)
        if resp.status_code != 200 or len(resp.content) < 100:
            return None
        fpath.write_bytes(resp.content)
        return fpath
    except requests.RequestException:
        return None


def parse_day(fpath: Path) -> float | None:
    """Aggregate short-volume ratio across NDX_TICKERS for one day's file."""
    df = pd.read_csv(fpath, sep="|", dtype=str, on_bad_lines="skip")
    if df.empty or "Symbol" not in df.columns:
        return None
    sub = df[df["Symbol"].isin(NDX_TICKERS)].copy()
    if sub.empty:
        return None
    sub["ShortVolume"] = pd.to_numeric(sub["ShortVolume"], errors="coerce")
    sub["TotalVolume"] = pd.to_numeric(sub["TotalVolume"], errors="coerce")
    sub = sub.dropna(subset=["ShortVolume", "TotalVolume"])
    total_short = sub["ShortVolume"].sum()
    total_vol = sub["TotalVolume"].sum()
    if total_vol <= 0:
        return None
    return float(total_short / total_vol)


def build_pilot_dataset(year: int) -> pd.DataFrame:
    if OUT_PATH.exists():
        print(f"Reusing cached pilot dataset: {OUT_PATH}")
        return pd.read_csv(OUT_PATH, parse_dates=["date"])

    dates = pd.bdate_range(f"{year}-01-01", f"{year}-12-31")
    rows = []
    print(f"Downloading FINRA daily short-volume files for {year} ({len(dates)} business days)...")
    for i, d in enumerate(dates):
        date_str = d.strftime("%Y%m%d")
        fpath = download_day(date_str)
        if fpath is None:
            continue
        ratio = parse_day(fpath)
        if ratio is not None:
            rows.append({"date": d, "short_vol_ratio": ratio})
        if (i + 1) % 50 == 0:
            print(f"  ... {i + 1}/{len(dates)} days processed")
        time.sleep(0.05)

    out = pd.DataFrame(rows)
    out.to_csv(OUT_PATH, index=False)
    print(f"Saved {len(out)} days -> {OUT_PATH}")
    return out


def build_mnq_daily_close(year: int) -> pd.Series:
    ohlcv = load_continuous_front_month(start=date(year, 1, 1), end=date(year + 1, 1, 15))
    daily_close = ohlcv["close"].resample("1D").last().dropna()
    daily_close.index = pd.to_datetime(daily_close.index.date)
    daily_close = daily_close[~daily_close.index.duplicated(keep="last")]
    return daily_close


def main():
    print("=" * 78)
    print("FINRA daily short-sale-volume ratio (NDX-100 aggregate) -- 2022 pilot")
    print("=" * 78)

    sv = build_pilot_dataset(2022)
    print(f"\nShort-vol-ratio pilot dataset: n={len(sv)} days, "
          f"mean={sv['short_vol_ratio'].mean():.4f}, std={sv['short_vol_ratio'].std():.4f}")

    print("\nBuilding MNQ daily close series for 2022 (+padding into 2023 for the 10-day-forward window)...")
    daily_close = build_mnq_daily_close(2022)
    print(f"MNQ daily close series: n={len(daily_close)} days")

    sv = sv.sort_values("date").reset_index(drop=True)
    sv["sv_20d_sum"] = sv["short_vol_ratio"].rolling(20).sum()
    sv["date"] = pd.to_datetime(sv["date"])

    close_dates = daily_close.index
    rows = []
    for _, r_row in sv.dropna(subset=["sv_20d_sum"]).iterrows():
        d = r_row["date"]
        pos = close_dates.searchsorted(d)
        if pos >= len(close_dates) or close_dates[pos] != d:
            continue  # signal date must itself be a real trading day with a known close
        j = pos + 10
        if j >= len(close_dates):
            continue
        fwd_ret = (daily_close.iloc[j] - daily_close.iloc[pos]) / daily_close.iloc[pos]
        rows.append({"date": d, "sv_20d_sum": r_row["sv_20d_sum"],
                     "short_vol_ratio": r_row["short_vol_ratio"], "fwd_10d_ret": float(fwd_ret)})

    panel = pd.DataFrame(rows)
    print(f"\nMerged panel: n={len(panel)} days")

    if len(panel) < 30:
        print("Too few observations for a meaningful pilot check.")
        return

    r, p = stats.pearsonr(panel["sv_20d_sum"], panel["fwd_10d_ret"])
    print(f"\n20-day rolling short-vol-ratio sum vs. forward 10-trading-day MNQ return:")
    print(f"  n={len(panel)}  r={r:+.4f}  p={p:.4f}")
    print(f"  Predicted sign: NEGATIVE (informed short-selling pressure). "
          f"{'Correctly signed' if r < 0 else 'WRONG-signed'}.")

    # Also check the raw, unlagged ratio (no 20-day smoothing) for comparison.
    r2, p2 = stats.pearsonr(panel["short_vol_ratio"], panel["fwd_10d_ret"])
    print(f"\nRaw (unsmoothed) daily ratio vs. forward 10-trading-day MNQ return:")
    print(f"  n={len(panel)}  r={r2:+.4f}  p={p2:.4f}")

    print("\n(Pilot only -- 2022 alone. If encouraging, expand to full 2020-2024 "
          "before any formal pre-registration, per this project's own established "
          "Discovery-phase-then-formalize convention.)")


if __name__ == "__main__":
    main()
