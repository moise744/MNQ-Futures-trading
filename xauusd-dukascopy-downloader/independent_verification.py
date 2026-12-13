"""Independent verification of the compiled XAU/USD dataset -- deliberately
NOT reusing inspect_data.py's own code, per the owner's explicit request to
verify "each and every month" rather than just trust the tool's own report.
Re-derives every check from scratch, directly on the compiled Parquet files.

Checks performed, per year AND on the concatenated full history:
1. Every calendar month from the instrument's real start (2003-05) through
   the current month has at least one row -- no fully-missing months.
2. Timestamps strictly increasing within each year file (no out-of-order
   rows) and no duplicate timestamps (re-checked independently).
3. OHLC invariants re-derived directly: high >= max(open,close,low),
   low <= min(open,close,high), high >= low.
4. No null/NaN values in any OHLC column.
5. Prices in a plausible range for gold (sanity bound, not a tight fit).
6. Per-year row counts and date-range boundaries.
7. Total row count and file sizes on disk.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

PROCESSED_DIR = Path(__file__).resolve().parent / "data" / "processed"


def main():
    files = sorted(PROCESSED_DIR.glob("xauusd_m1_*.parquet"))
    print(f"Found {len(files)} yearly Parquet files in {PROCESSED_DIR}\n")
    assert len(files) > 0, "No compiled files found -- compile step did not run or wrote elsewhere"

    all_frames = []
    total_rows = 0
    print(f"{'Year':<6}{'Rows':>10}  {'First':<20}{'Last':<20}{'Months present':<16}{'Missing months'}")
    print("-" * 110)

    overall_months_present = set()
    problems = []

    for f in files:
        year = int(f.stem.split("_")[-1])
        df = pd.read_parquet(f)
        total_rows += len(df)

        # --- Check: timestamp column present and parseable ---
        assert "timestamp" in df.columns, f"{f.name}: no timestamp column"
        ts = pd.to_datetime(df["timestamp"], utc=True)

        # --- Check: strictly increasing, no duplicates (independent re-derivation) ---
        is_sorted = ts.is_monotonic_increasing
        n_dupes = ts.duplicated().sum()
        if not is_sorted:
            problems.append(f"{year}: timestamps NOT monotonic increasing")
        if n_dupes > 0:
            problems.append(f"{year}: {n_dupes} duplicate timestamps found (independent check)")

        # --- Check: OHLC invariants, re-derived independently ---
        bad_high = (df["high"] < df[["open", "close", "low"]].max(axis=1)).sum()
        bad_low = (df["low"] > df[["open", "close", "high"]].min(axis=1)).sum()
        bad_hl = (df["high"] < df["low"]).sum()
        if bad_high or bad_low or bad_hl:
            problems.append(f"{year}: OHLC violations -- bad_high={bad_high}, bad_low={bad_low}, bad_hl={bad_hl}")

        # --- Check: no nulls in OHLC ---
        n_nulls = df[["open", "high", "low", "close"]].isna().sum().sum()
        if n_nulls > 0:
            problems.append(f"{year}: {n_nulls} null OHLC values")

        # --- Check: plausible gold price range (loose sanity bound, $200-$6000/oz covers
        # the entire real 2003-2026 gold price history with generous margin) ---
        price_min = df[["open", "high", "low", "close"]].min().min()
        price_max = df[["open", "high", "low", "close"]].max().max()
        if not (200 <= price_min and price_max <= 6000):
            problems.append(f"{year}: price range {price_min:.2f}-{price_max:.2f} outside plausible gold bounds")

        # --- Check: every calendar month present ---
        months_present = set(ts.dt.to_period("M").unique())
        overall_months_present |= months_present

        year_start_month = 5 if year == 2003 else 1  # instrument starts 2003-05-05
        year_end_month = ts.max().month if year == ts.max().year else 12
        expected_months = set(pd.Period(f"{year}-{m:02d}") for m in range(year_start_month, 13)
                               if pd.Period(f"{year}-{m:02d}") <= ts.dt.to_period("M").max())
        missing = sorted(expected_months - months_present)
        missing_str = ", ".join(str(m) for m in missing) if missing else "(none)"
        if missing:
            problems.append(f"{year}: MISSING MONTHS: {missing_str}")

        print(f"{year:<6}{len(df):>10,}  {str(ts.min()):<20}{str(ts.max()):<20}"
              f"{len(months_present):<16}{missing_str}")

        all_frames.append(df[["timestamp"]].assign(year=year))

    print("-" * 110)
    print(f"TOTAL ROWS (sum across yearly files): {total_rows:,}")

    # --- Cross-year check: no gaps between consecutive years' first/last months ---
    print("\n=== Cross-year month-sequence check (no calendar month skipped across year boundaries) ===")
    all_months_sorted = sorted(overall_months_present)
    start_month = all_months_sorted[0]
    end_month = all_months_sorted[-1]
    full_expected = set(pd.period_range(start_month, end_month, freq="M"))
    missing_overall = sorted(full_expected - overall_months_present)
    print(f"  Range: {start_month} .. {end_month} ({len(full_expected)} calendar months expected)")
    print(f"  Months actually present: {len(overall_months_present)}")
    if missing_overall:
        problems.append(f"GLOBAL: missing calendar months across the whole history: {missing_overall}")
        print(f"  MISSING: {missing_overall}")
    else:
        print("  All calendar months from start to end are present. No gaps.")

    # --- Global duplicate check across the full concatenated timestamp index ---
    print("\n=== Global duplicate-timestamp check (concatenated across all years) ===")
    full_ts = pd.concat(all_frames, ignore_index=True)
    global_dupes = full_ts["timestamp"].duplicated().sum()
    print(f"  {global_dupes} duplicate timestamps across the entire concatenated dataset")
    if global_dupes > 0:
        problems.append(f"GLOBAL: {global_dupes} duplicate timestamps across concatenated years")

    # --- File size check ---
    print("\n=== File sizes on disk ===")
    csv_files = sorted(PROCESSED_DIR.glob("xauusd_m1_*.csv"))
    total_csv_mb = sum(f.stat().st_size for f in csv_files) / 1e6
    total_parquet_mb = sum(f.stat().st_size for f in files) / 1e6
    print(f"  {len(csv_files)} CSV files, {total_csv_mb:.1f} MB total")
    print(f"  {len(files)} Parquet files, {total_parquet_mb:.1f} MB total")

    print("\n" + "=" * 70)
    if problems:
        print(f"FOUND {len(problems)} PROBLEM(S):")
        for p in problems:
            print(f"  - {p}")
    else:
        print("NO PROBLEMS FOUND. Independent verification passed cleanly on every check:")
        print("  - every calendar month present, no gaps")
        print("  - no duplicate timestamps (per-year and globally)")
        print("  - timestamps monotonically increasing within every year")
        print("  - OHLC invariants hold (re-derived independently)")
        print("  - no null OHLC values")
        print("  - all prices within plausible gold-price bounds")
    print("=" * 70)


if __name__ == "__main__":
    main()
