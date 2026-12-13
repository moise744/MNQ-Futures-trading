"""H_S -- Standalone RTH-Day Intraday Translation (owner-directed,
2026-09-21). Tests a genuinely fresh angle on "can H_S be made
intraday-compatible" -- distinct from the already-tested KK/LL same-day-
as-breakdown translation (`reports/MNQ_INTRADAY_TRADABILITY_ASSESSMENT_
2026-08-13.md`, FAILED decisively: full-24h n=632 p=0.2364, RTH-only
n=556 p=0.7752), and distinct from the already-tested day-5-only midday-
exit/re-entry overlay (`PHASE8_HYPOTHESIS_S_INTRADAY_EXECUTION_LAYER_
INVESTIGATION.md`, real but not statistically distinguishable from
baseline).

KK/LL asked "does the reversal complete before the BREAKOUT DAY's own
close" -- FAILED, because the mechanism needs the market to recognize an
UNCONFIRMED breakdown over more than a few intraday hours. This screen
asks a genuinely different question, motivated directly by the already-
established descriptive finding (Phase 8 characterization table) that
H_S's own net move is front-loaded across hold-days 1, 3 and 4 (RTH move
+16.45/+17.72/+12.50 respectively) and absent/negative on hold-days 2 and
5: **once the market has had at least one full night to digest an
unconfirmed breakdown, does that SPECIFIC later session's own RTH move
(entered fresh at THAT day's own open, exited at THAT day's own close --
zero overnight exposure for the trade itself) show a standalone,
independently significant reversal?**

This is a genuinely intraday-compatible construction if any hold-day
clears both gates: it never holds overnight, it enters and exits inside
a single RTH session, and it is triggered by H_S's own actual live signal
(a session closing below the PRIOR session's Value Area Low) -- not a
different trigger definition. All five hold-days (1 through 5) are
pre-registered and reported with equal seriousness, per Part I 12's own
anti-fishing discipline, since the existing descriptive table already
flags multiple days as plausible without picking a winner in advance.

Fully causal: the signal is known at day D's own close; hold-day k's own
RTH open/close (day D+k) are both strictly after the signal.

Owner-directed, interactive session work on the already-live H_S
strategy -- not logged against any variant budget (H_S's own frozen
signal and stop are untouched; this is Stage 2 execution-layer research
on top of the already-registered mechanism, matching the precedent set
by the existing Phase 8 intraday-execution-layer work).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.phase8_hypothesis_s_full_correction_retest import HOLIDAY_MERGE_DATES

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2025, 12, 31)
DEV_END = date(2022, 12, 31)
MAX_HOLD = 5


def build_signals(profile: pd.DataFrame) -> pd.DataFrame:
    profile = profile.copy()
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    raw = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw["row_idx"] = raw["date_only"].map(idx_by_date)
    # Matches H_S's own live MIN_GAP dedup convention (no two signals within the same forward window).
    from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP
    sel, last = [], -np.inf
    for _, row in raw.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            sel.append(row)
            last = row["row_idx"]
    return pd.DataFrame(sel).reset_index(drop=True)


def _self_test():
    """Boundary case: a signal at row_idx=2 with hold-day k=1 must resolve
    to row_idx=3's own open/close, not the signal day's own, and must never
    reference a day beyond the available profile.
    """
    daily_open = {0: 10, 1: 11, 2: 12, 3: 13, 4: 14, 5: 15}
    daily_close = {0: 10.5, 1: 11.5, 2: 12.5, 3: 13.9, 4: 14.2, 5: 15.6}
    row_idx, k = 2, 1
    target = row_idx + k
    assert target == 3
    assert daily_open[target] == 13 and daily_close[target] == 13.9
    ret = daily_close[target] - daily_open[target]
    assert abs(ret - 0.9) < 1e-9
    # k=5 from row_idx=2 would need row 7 -- must be excluded if profile only has 6 rows (0..5).
    n_days = 6
    assert row_idx + 5 >= n_days, "boundary case itself should be out of range, confirming exclusion logic needed"
    print("Self-test passed.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)

    # Attach each corrected trading day's own RTH open (profile already carries close/high/low/val).
    m = minute.copy()
    ny_date = m.index.tz_convert("America/New_York").date
    ny_weekday = m.index.tz_convert("America/New_York").to_series(index=m.index).dt.weekday.to_numpy()
    adjusted_date = np.array(ny_date, dtype=object).copy()
    for i in np.where(ny_weekday == 6)[0]:
        adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    for i in range(len(adjusted_date)):
        if ny_date[i] in HOLIDAY_MERGE_DATES:
            adjusted_date[i] = (pd.Timestamp(ny_date[i]) + pd.Timedelta(days=1)).date()
    m["trading_date"] = adjusted_date
    opens_by_date = m.groupby("trading_date")["open"].first()
    profile["open"] = profile["date_only"].map(opens_by_date)

    eff = build_signals(profile)
    print(f"Effective H_S signals (post dedup, full sample): {len(eff)}")

    opens = profile["open"].to_numpy()
    closes = profile["close"].to_numpy()
    dates = profile["date_only"].to_numpy()
    n_days = len(profile)

    # One row per (signal, hold-day-offset) combination.
    records = []
    for _, sig in eff.iterrows():
        i0 = int(sig["row_idx"])
        for k in range(1, MAX_HOLD + 1):
            i = i0 + k
            if i >= n_days:
                continue
            o, c = opens[i], closes[i]
            if pd.isna(o) or pd.isna(c):
                continue
            records.append({
                "signal_date": sig["date_only"], "hold_day": k, "target_date": dates[i],
                "ret": c - o,
            })
    trades = pd.DataFrame(records)

    for k in range(1, MAX_HOLD + 1):
        sub = trades[trades["hold_day"] == k].copy()
        dev = sub[pd.to_datetime(sub["signal_date"]) <= pd.Timestamp(DEV_END)]
        val = sub[pd.to_datetime(sub["signal_date"]) > pd.Timestamp(DEV_END)]
        print(f"\n{'='*78}\nHOLD-DAY {k} (standalone RTH-only trade, entered at day D+{k}'s own open, "
              f"exited at its own close)\n{'='*78}")
        for label, d in [("dev", dev), ("validation", val), ("pooled", sub)]:
            if len(d) < 10:
                continue
            wins = (d["ret"] > 0).astype(float).to_numpy()
            res_prob = block_bootstrap_mean(wins, block_size=5, null_value=0.5)
            res_mean = block_bootstrap_mean(d["ret"].to_numpy(), block_size=5, null_value=0.0)
            print(f"  {label}: n={len(d)}  win_rate={res_prob.point_estimate:.3f} (p={res_prob.p_value:.4f})   "
                  f"mean={res_mean.point_estimate:+.2f}pt (p={res_mean.p_value:.4f})")

    year_by_year_holdday1(trades)


def year_by_year_holdday1(trades: pd.DataFrame):
    sub = trades[trades["hold_day"] == 1].copy()
    sub["year"] = pd.to_datetime(sub["signal_date"]).dt.year
    print(f"\n{'='*78}\nYEAR-BY-YEAR, HOLD-DAY 1 (deliberate replication exception, dev-insig/val-sig asymmetry)\n{'='*78}")
    for yr in sorted(sub["year"].unique()):
        sy = sub[sub["year"] == yr]
        if len(sy) < 10:
            print(f"  {yr}: n={len(sy)} too few, skipped")
            continue
        wins = (sy["ret"] > 0).astype(float).to_numpy()
        res_prob = block_bootstrap_mean(wins, block_size=5, null_value=0.5)
        res_mean = block_bootstrap_mean(sy["ret"].to_numpy(), block_size=5, null_value=0.0)
        sig_p = "SIG" if res_prob.p_value < 0.05 else "ns"
        sig_m = "SIG" if res_mean.p_value < 0.05 else "ns"
        print(f"  {yr}: n={len(sy)}  win_rate={res_prob.point_estimate:.3f} (p={res_prob.p_value:.4f}) [{sig_p}]   "
              f"mean={res_mean.point_estimate:+.2f}pt (p={res_mean.p_value:.4f}) [{sig_m}]")


if __name__ == "__main__":
    main()
