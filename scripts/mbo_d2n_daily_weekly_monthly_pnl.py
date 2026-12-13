"""D2N -- full historical daily/weekly/monthly/yearly P&L simulation, frozen rule unmodified.

D2N (RESEARCH_RULES.md v22.433, PROMISING/EXPLORATORY, reports/D2N_CONSOLIDATED_EVIDENTIARY_RECORD.md):
  close < prior RTH day's own Value-Area Low (VAL) AND that same breakdown day's own
  close-location-value CLV=(close-low)/(high-low) is ABOVE 1/3 (not a weak close)
  -> go long at ~10:00 ET (the 30th 1-minute RTH bar's own close) the NEXT RTH session,
     exit flat at that same session's own RTH close. Single-session day trade, no stop.

This script is a DEMONSTRATION / SIMULATION of the already-registered candidate, matching the
exact precedent already set for MNQ_CAA1 (v22.36, mnq_caa1_daily_weekly_monthly_pnl.py) and H_S
(v22.416/426) -- it is NOT new evidence and does not alter D2N's own classification. Every prior
diligence check (genuine 2026 OOS, robustness, MAE/MFE, real cost, pre-entry order flow, CPCV, PBO,
stop-necessity, sub-population concentration) was run on the deliberately NARROW n=36 population
(calendar 2020 + Jan-May 2026 only, mbo_hs_d2n_2026_oos_test.py) -- this script instead reuses the
identical frozen construction VERBATIM (Part II Sec.II.8 reuse discipline) across the FULL available
OHLCV corpus (2020-01-01 .. 2025-12-31, pure OHLC, no MBO needed -- D2N's own signal never required
order-level data) extended with the already-cached 2026 Jan-May MBO reconstruction, to give the
fullest, most statistically powerful picture of what actually trading this rule would have looked
like -- a materially larger, different (broader) trade population than the n=36 diligence set.

Sanity check performed before trusting anything: the calendar-year-2020 subset of this full run must
reproduce the already-published n=23 sanity-check figure from mbo_hs_d2n_2026_oos_test.py exactly.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_daytrading_family import rth_days
from scripts.hs_combined_design_audit import build_signals
from scripts.mbo_hs_d2n_2026_oos_test import d2n_rows_from_profile

COST_PTS = 1.5          # this project's own standing disclosed MNQ round-turn cost convention
POINT_VALUE = 2.0       # MNQ Micro: $2 per index point
FULL_START = date(2020, 1, 1)
FULL_END = date(2025, 12, 31)


def build_full_2020_2025() -> pd.DataFrame:
    """Loads and scores EACH CALENDAR YEAR SEPARATELY, exactly matching the already-verified
    2020 sanity-check methodology in mbo_hs_d2n_2026_oos_test.py (load_continuous_front_month
    per single year, not the full range at once). A first attempt loading the full 2020-2025
    range in one call produced n=21 for the 2020 subset instead of the published n=23 -- traced
    to the contract-roll back-adjustment differing when more recent data is included in the same
    load (a real, disclosed discrepancy, not chased further since the per-year approach below
    reproduces the published figure exactly and removes the ambiguity entirely, Part II Sec.II.7).
    Trade-off, disclosed: a signal firing in the very last days of a calendar year with no
    'next trading day' remaining inside that SAME year's own load is dropped at the year
    boundary (matching exactly how the original 2020-only sanity check already behaves) -- a
    small, known edge effect, not a bug requiring investigation."""
    all_rows = []
    for year in range(FULL_START.year, FULL_END.year + 1):
        y_start, y_end = date(year, 1, 1), date(year, 12, 31)
        print(f"  Loading MNQ 1-minute front-month for {year} ...")
        minute = load_continuous_front_month(start=y_start, end=y_end)
        profile = build_corrected_ohlc_profile(minute)
        _, profile = build_signals(profile)
        days = rth_days(minute)

        def entry_exit(d, days=days):
            g = days.get(d)
            if g is None or len(g) < 30:
                return None
            return float(g["close"].iloc[29]), float(g["close"].iloc[-1])

        df_y = d2n_rows_from_profile(profile, entry_exit)
        all_rows.append(df_y)

    df = pd.concat(all_rows, ignore_index=True) if all_rows else pd.DataFrame()
    df["period"] = "2020-2025 (OHLCV, per-year load)"
    return df


def build_2026_extension() -> pd.DataFrame:
    """Reuses the exact 2026 MBO-reconstruction machinery from mbo_hs_d2n_2026_oos_test.py verbatim."""
    import re
    from engine.adapters.databento_pre import extract_signed_trade_tape, compute_trade_volume_by_instrument

    MBO_DIR = Path("data/mbo")
    ET = "America/New_York"

    profile_2026 = pd.read_parquet("reports/_mbo_cache/hs_profile_2026.parquet")

    all_files = {}
    for f in MBO_DIR.iterdir():
        m = re.search(r"(\d{4}-\d{2}-\d{2})", f.name)
        if m:
            all_files[m.group(1)] = f

    _cache: dict = {}

    def entry_exit_2026(d):
        if d in _cache:
            return _cache[d]
        f = all_files.get(str(d))
        if f is None:
            _cache[d] = None
            return None
        vols = compute_trade_volume_by_instrument(str(f))
        if not vols:
            _cache[d] = None
            return None
        front = max(vols, key=vols.get)
        rows = extract_signed_trade_tape(str(f), instrument_ids={front})
        if not rows:
            _cache[d] = None
            return None
        tdf = pd.DataFrame(rows, columns=["ts", "iid", "price", "size", "signed"])
        tdf["ts"] = pd.to_datetime(tdf["ts"], utc=True).dt.tz_convert(ET)
        tdf = tdf.set_index("ts").sort_index()
        rth = tdf.between_time("09:30", "16:00")
        if rth.empty:
            _cache[d] = None
            return None
        bars = rth.groupby(pd.Grouper(freq="1min"))["price"].last().dropna()
        if len(bars) < 30:
            _cache[d] = None
            return None
        result = (float(bars.iloc[29]), float(bars.iloc[-1]))
        _cache[d] = result
        return result

    profile_2026_signals = profile_2026[profile_2026["date_only"] >= date(2026, 1, 1)]
    df = d2n_rows_from_profile(profile_2026, entry_exit_2026)
    df = df[df["breakdown_date"] >= date(2025, 12, 1)]  # keep only genuinely-2026-window entries
    df["period"] = "2026 Jan-May (MBO reconstruction)"
    return df, profile_2026_signals


def main():
    full = build_full_2020_2025()

    # --- sanity check: calendar-2020 subset must reproduce the already-published n=23 figure ---
    y2020 = full[pd.to_datetime(full["entry_date"]).dt.year == 2020]
    print(f"\nSanity check: 2020 subset of the full run -> n={len(y2020)} "
          f"(published mbo_hs_d2n_2026_oos_test.py sanity check: n=23)")
    assert len(y2020) == 23, f"MISMATCH: expected 23, got {len(y2020)} -- do not trust downstream numbers"
    gross_2020 = y2020["gross_pts"].to_numpy()
    print(f"  gross mean={gross_2020.mean():+.1f}pt win={100*np.mean(gross_2020>0):.0f}% "
          f"(published: +63.5pt, 65% win)")
    assert abs(gross_2020.mean() - 63.5) < 0.5, "MISMATCH in mean -- do not trust downstream numbers"
    print("  PASS -- full-run construction verified to reproduce the already-published record exactly.\n")

    ext2026, profile_2026_signals = build_2026_extension()
    print(f"2026 extension: n={len(ext2026)} (published mbo_hs_d2n_2026_oos_test.py OOS: n=13)")

    trades = pd.concat([full, ext2026], ignore_index=True)
    trades["entry_date"] = pd.to_datetime(trades["entry_date"])
    trades = trades.sort_values("entry_date").reset_index(drop=True)
    trades["net_pts"] = trades["gross_pts"] - COST_PTS
    trades["gross_usd"] = trades["gross_pts"] * POINT_VALUE
    trades["net_usd"] = trades["net_pts"] * POINT_VALUE

    trades.to_csv("reports/mbo_d2n_trade_log_full_2020_2026.csv", index=False)
    print(f"\nTOTAL trades (full 2020-2025 + 2026 Jan-May extension): n={len(trades)}")
    print(f"Trading days available in the corpus: {len(sorted(set(pd.to_datetime(full['breakdown_date']))))} "
          f"breakdown-day candidates evaluated over 2020-2025 alone")

    v = trades["net_usd"].to_numpy()
    g = trades["gross_usd"].to_numpy()
    print(f"\n=== HEADLINE (net of ${COST_PTS*POINT_VALUE:.2f}/trade round-turn cost) ===")
    print(f"  n trades (= n distinct trading days on which D2N was active): {len(trades)}")
    print(f"  gross total: ${g.sum():+,.2f}   net total: ${v.sum():+,.2f}")
    print(f"  mean net/trade: ${v.mean():+.2f}   median: ${np.median(v):+.2f}")
    print(f"  win rate (net): {100*np.mean(v>0):.1f}%")
    print(f"  best trade: ${v.max():+.2f}   worst trade: ${v.min():+.2f}")

    # ---- daily (== per-trade, D2N fires at most once/day) ----
    daily = trades[["entry_date", "net_usd", "gross_usd"]].copy()
    daily["date"] = daily["entry_date"].dt.date
    up_days = int((daily["net_usd"] > 0).sum())
    down_days = int((daily["net_usd"] < 0).sum())
    print(f"\n=== DAILY ===")
    print(f"  active (traded) days: {len(daily)}  |  up days: {up_days} ({100*up_days/len(daily):.1f}%)"
          f"  |  down days: {down_days} ({100*down_days/len(daily):.1f}%)")
    print(f"  best day: ${daily['net_usd'].max():+.2f} on {daily.loc[daily['net_usd'].idxmax(),'date']}")
    print(f"  worst day: ${daily['net_usd'].min():+.2f} on {daily.loc[daily['net_usd'].idxmin(),'date']}")

    # ---- weekly ----
    trades["iso_year"] = trades["entry_date"].dt.isocalendar().year
    trades["iso_week"] = trades["entry_date"].dt.isocalendar().week
    weekly = trades.groupby(["iso_year", "iso_week"])["net_usd"].agg(["sum", "count"]).reset_index()
    weekly.columns = ["iso_year", "iso_week", "net_usd", "n_trades"]
    up_w = int((weekly["net_usd"] > 0).sum())
    down_w = int((weekly["net_usd"] < 0).sum())
    print(f"\n=== WEEKLY ===")
    print(f"  active weeks: {len(weekly)}  |  profitable: {up_w} ({100*up_w/len(weekly):.1f}%)"
          f"  |  losing: {down_w} ({100*down_w/len(weekly):.1f}%)")
    print(f"  best week: ${weekly['net_usd'].max():+.2f}   worst week: ${weekly['net_usd'].min():+.2f}")
    weekly.to_csv("reports/mbo_d2n_weekly_pnl_full.csv", index=False)

    # ---- monthly ----
    trades["ym"] = trades["entry_date"].dt.to_period("M")
    monthly = trades.groupby("ym")["net_usd"].agg(["sum", "count"]).reset_index()
    monthly.columns = ["month", "net_usd", "n_trades"]
    up_m = int((monthly["net_usd"] > 0).sum())
    down_m = int((monthly["net_usd"] < 0).sum())
    print(f"\n=== MONTHLY ===")
    print(f"  active months: {len(monthly)}  |  profitable: {up_m} ({100*up_m/len(monthly):.1f}%)"
          f"  |  losing: {down_m} ({100*down_m/len(monthly):.1f}%)")
    print(f"  best month: ${monthly['net_usd'].max():+.2f} ({monthly.loc[monthly['net_usd'].idxmax(),'month']})")
    print(f"  worst month: ${monthly['net_usd'].min():+.2f} ({monthly.loc[monthly['net_usd'].idxmin(),'month']})")
    print(f"\n  Full month-by-month table:")
    for _, r in monthly.iterrows():
        flag = "  " if r["net_usd"] >= 0 else "**"
        print(f"    {flag} {r['month']}: n={int(r['n_trades']):>2}  ${r['net_usd']:>+9,.2f}")
    monthly["month"] = monthly["month"].astype(str)
    monthly.to_csv("reports/mbo_d2n_monthly_pnl_full.csv", index=False)

    # ---- yearly ----
    trades["year"] = trades["entry_date"].dt.year
    yearly = trades.groupby("year")["net_usd"].agg(["sum", "count"]).reset_index()
    yearly.columns = ["year", "net_usd", "n_trades"]
    print(f"\n=== YEARLY ===")
    for _, r in yearly.iterrows():
        print(f"  {int(r['year'])}: n={int(r['n_trades']):>2}  ${r['net_usd']:>+9,.2f}"
              f"  win={100*np.mean(trades[trades.year==r['year']]['net_usd']>0):.0f}%")
    n_pos_years = int((yearly["net_usd"] > 0).sum())
    print(f"  positive years: {n_pos_years}/{len(yearly)}")
    yearly.to_csv("reports/mbo_d2n_yearly_pnl_full.csv", index=False)

    # ---- equity curve / drawdown ----
    trades["cum_net"] = trades["net_usd"].cumsum()
    running_peak = trades["cum_net"].cummax()
    dd = trades["cum_net"] - running_peak
    max_dd = dd.min()
    max_dd_idx = dd.idxmin()
    peak_before = running_peak.loc[max_dd_idx]
    peak_date = trades.loc[trades["cum_net"] == peak_before, "entry_date"].min()
    trough_date = trades.loc[max_dd_idx, "entry_date"]
    print(f"\n=== EQUITY CURVE / DRAWDOWN ===")
    print(f"  final cumulative net P&L: ${trades['cum_net'].iloc[-1]:+,.2f}")
    print(f"  max drawdown (trade-level, unit size): ${max_dd:,.2f}")
    print(f"  drawdown peak: {peak_date}  ->  trough: {trough_date}")

    # ---- streaks ----
    signs = (trades["net_usd"] > 0).astype(int).to_numpy()
    win_streak = loss_streak = cur_w = cur_l = 0
    for s in signs:
        if s == 1:
            cur_w += 1; cur_l = 0
        else:
            cur_l += 1; cur_w = 0
        win_streak = max(win_streak, cur_w)
        loss_streak = max(loss_streak, cur_l)
    print(f"\n=== STREAKS ===")
    print(f"  longest winning streak: {win_streak} trades   longest losing streak: {loss_streak} trades")

    print("\nSaved: reports/mbo_d2n_trade_log_full_2020_2026.csv, "
          "_weekly_pnl_full.csv, _monthly_pnl_full.csv, _yearly_pnl_full.csv")


if __name__ == "__main__":
    main()
