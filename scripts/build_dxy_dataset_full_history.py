"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- full-history DXY
(ICE US Dollar Index, Yahoo ticker DX-Y.NYB) dataset.

Extends the MNQ track's own pre-existing 2020-2023 DXY dataset
(`data/dxy/dxy_daily_2020_2023.csv`, `scripts/build_dxy_dataset.py`, built
for the now-closed, MNQ-specific "DXY_EVIDENCE_GATHERING" Discovery-phase
check) to the FULL available history, so this real, directly TRADABLE
index (unlike DTWEXBGS, a Fed research index with no tradable form, or a
synthetic proxy built from 3 owned FX pairs, RESEARCH_RULES.md 0.11 data reuse of
the download METHOD only, never of the MNQ-specific finding, per 0.12) can
be tested against this track's own standard dev (2008-2021) / validation
(2022-2024) splits for Hypothesis AA's own edge-to-instrument translation.

Source: query1.finance.yahoo.com's public chart API (DX-Y.NYB), no
authentication required -- the identical source and method the MNQ track's
own script already used and verified.
    curl -sSL "https://query1.finance.yahoo.com/v8/finance/chart/DX-Y.NYB?period1=1167609600&period2=1787443200&interval=1d" \
      -A "Mozilla/5.0" -o data/dxy/dxy_raw_full_history.json

**Verified via boundary case before being trusted** (this project's
standing discipline): DXY's own well-documented historical extremes are
the ~70.698 March 2008 all-time low (post-Bretton-Woods) and the ~114.1
late-September 2022 multi-decade high (aggressive Fed tightening cycle) --
the fetched series' own min/max are checked against both.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAW_PATH = Path(__file__).resolve().parent.parent / "data" / "dxy" / "dxy_raw_full_history.json"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "dxy" / "dxy_daily_full_history.csv"


def main():
    with open(RAW_PATH, encoding="utf-8") as f:
        raw = json.load(f)

    result = raw["chart"]["result"][0]
    timestamps = result["timestamp"]
    closes = result["indicators"]["quote"][0]["close"]

    # BUG FIX 2026-08-30: this line previously converted to America/Chicago before normalizing.
    # Yahoo's own raw bar timestamps represent midnight NEW YORK time (verified directly against
    # the raw JSON: e.g. 2007-01-02 05:00:00 UTC = 2007-01-02 00:00:00 in America/New_York exactly,
    # both winter and summer). Chicago is always exactly 1 hour behind New York year-round (both
    # observe the same US DST transition dates), so converting to Chicago before truncating to
    # midnight always rounds every single date down to the PREVIOUS calendar day -- a uniform,
    # 100%-of-rows, one-day-EARLY mislabeling bug, confirmed and disclosed in
    # `reports/DXY_DATE_MISLABELING_BUG_CORRECTION_2026-08-30.md`. Fixed to America/New_York, the
    # timezone the raw data is actually anchored to.
    df = pd.DataFrame({
        "date": pd.to_datetime(timestamps, unit="s", utc=True).tz_convert("America/New_York").normalize(),
        "dxy_close": closes,
    })
    df = df.dropna(subset=["dxy_close"]).sort_values("date").reset_index(drop=True)
    df = df.drop_duplicates(subset=["date"], keep="last")

    # Boundary-case verification against DXY's own well-documented historical extremes.
    min_val, max_val = df["dxy_close"].min(), df["dxy_close"].max()
    assert 68.0 <= min_val <= 74.0, f"Boundary-case check FAILED: min {min_val} outside expected ~70.7 range"
    assert 112.0 <= max_val <= 116.0, f"Boundary-case check FAILED: max {max_val} outside expected ~114.1 range"
    print(f"Boundary-case check passed: DXY range {min_val:.2f}-{max_val:.2f} matches documented "
          "2008 all-time low (~70.7) / 2022 high (~114.1)")

    df.to_csv(OUT_PATH, index=False)
    print(f"{len(df)} daily DXY observations written to {OUT_PATH}")
    print(f"Date range: {df['date'].min().date()} to {df['date'].max().date()}")


if __name__ == "__main__":
    main()
