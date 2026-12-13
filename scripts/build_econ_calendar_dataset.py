"""Extracts verified US CPI and Nonfarm Payrolls (NFP) release dates from the Kaggle
"Economic Calendar US 2015-2024" dataset (investing.com-sourced), unblocking the Category 6
pooled scheduled-announcement candidate that two prior dedicated sessions could not resolve
(BLS.gov, FRED/ALFRED, and DOL.gov are all domain-blocked for this environment's fetch tool --
see MNQ_EDGE_DISCOVERY_PHASE_SURVEY.md Category 6 for the full prior attempt log).

Source: https://www.kaggle.com/datasets/iscorod92/economic-calendar-us-2015-2024
Downloaded once (2026-08-06) via Kaggle's public, unauthenticated dataset-download API
(kaggle.com/api/v1/datasets/download/<owner>/<slug>), which redirects to a signed Google Cloud
Storage URL -- no login/API key was needed for this public dataset. Raw CSV kept at
data/econ_calendar/Economic_calendar_US.csv as the source of truth, per this project's
convention (data/ohlcv-1m, data/mbo, data/cot).

**Verified against two independent, hand-checkable ground-truth dates before being trusted**
(this project's standing "verify via boundary case" discipline):
  1. CPI (YoY) for January 2023 data: this file shows release date 2023-02-14, actual 6.4% --
     matches BLS's own archived-press-release URL naming convention (cpi_02142023.htm, found via
     web search in the same session) exactly.
  2. Nonfarm Payrolls for December 2023 data: this file shows release date 2024-01-05 (a Friday,
     consistent with NFP's standard "first Friday of the month" convention), actual 216K.

**One genuine data-quality gap found and disclosed, not silently patched**: the November 2022
CPI release (2022-12-13) is missing its "CPI (YoY)" row in this dataset, even though "Core CPI
(YoY)", "Core CPI (MoM)", and "CPI (MoM)" all have rows for that date -- an isolated scraping gap
in the source dataset, not a systematic problem (47/48 months present for CPI YoY in the
2020-2023 development block; NFP has full 48/48 coverage). Handled by using CPI (MoM) release
dates as the operational CPI event-date definition throughout (complete for all 48 months),
NOT by fabricating or estimating the missing YoY value from memory.

**Coverage limitation, disclosed**: this dataset's own coverage ends 2024-12-31 -- it does NOT
cover 2025, so it can supply dates for the 2020-2023 development block and the 2024 validation
block, but NOT the 2025 one-shot holdout. That gap does not block current work (2025 must not be
touched yet regardless, per RESEARCH_RULES.md 0.8), but is noted for whoever eventually runs the 2025
holdout evaluation.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

CSV_PATH = Path(__file__).resolve().parent.parent / "data" / "econ_calendar" / "Economic_calendar_US.csv"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "econ_calendar" / "cpi_nfp_dates_2020_2024.csv"


def main():
    df = pd.read_csv(CSV_PATH)
    df["date_parsed"] = pd.to_datetime(df["date"], format="%d/%m/%Y", errors="coerce")

    cpi = df[df["event"].astype(str).str.match(r"^CPI \(MoM\)", na=False)].copy()
    cpi["event_type"] = "CPI"
    nfp = df[df["event"].astype(str).str.match(r"^Nonfarm Payrolls", na=False)].copy()
    nfp["event_type"] = "NFP"

    combined = pd.concat([cpi, nfp])[["date_parsed", "event_type", "event", "actual"]]
    combined = combined.sort_values("date_parsed").drop_duplicates(subset=["date_parsed", "event_type"])
    combined = combined[(combined["date_parsed"] >= "2020-01-01") & (combined["date_parsed"] <= "2024-12-31")]

    dev = combined[combined["date_parsed"] <= "2023-12-31"]
    val = combined[combined["date_parsed"] > "2023-12-31"]
    print(f"CPI events: dev block (2020-2023) = {(dev['event_type']=='CPI').sum()}, "
          f"validation (2024) = {(val['event_type']=='CPI').sum()}")
    print(f"NFP events: dev block (2020-2023) = {(dev['event_type']=='NFP').sum()}, "
          f"validation (2024) = {(val['event_type']=='NFP').sum()}")

    combined.to_csv(OUT_PATH, index=False)
    print(f"\n{len(combined)} total events written to {OUT_PATH}")


if __name__ == "__main__":
    main()
