"""H_S -- Calibrated extreme-tail-skip + continuous-sizing hybrid: a full
human-readable trading-experience audit. Owner-directed ("the daily/weekly/
monthly P&L table is worthwhile... not another optimization, but a final
human-readable audit... what would the experience have looked like?").

Builds, for the already-adopted calibrated hybrid
(hs_calibrated_extreme_skip_hybrid.py, 2021-2025, n=114 trades):
  - a full per-trade log (entry/exit, hold days, stopped Y/N, size
    multiplier, causal_vol regime at entry, points, $)
  - a genuine MARK-TO-MARKET daily equity curve (a trade can hold up to 5
    days under the trailing-stop mechanism, so a literal "daily P&L" from
    exit-day bucketing alone would misrepresent the day-to-day experience;
    this marks every open day at that day's own close, the exit day at the
    actual exit price, and sums concurrently-open positions correctly --
    the exact convention already established for H_S's own base version,
    scripts/hs_daily_weekly_stats_for_website.py)
  - weekly P&L (grouped by exit week)
  - monthly P&L, winning/losing month counts
  - yearly P&L, contribution by year
  - max drawdown, WITH THE EXACT DATES of the largest drawdown episode
  - trade-level stats: n, average trade, worst/best trade, win rate
  - consecutive win/loss streaks (both trade-level and daily-MTM-level)

Not a hypothesis test, not logged against any variant budget -- reporting/
demonstration work over the already-validated, already-audited, CPCV-clean
calibrated hybrid design. H_S's own entry signal and the continuous
trailing stop are entirely unmodified.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from scripts.hs_regenerate_monthly_performance import build_corrected_ohlc_profile
from scripts.hs_volatility_regime_risk_management import SAMPLE_START, SAMPLE_END
from scripts.hs_combined_design_audit import build_signals
from scripts.hs_calibrated_extreme_skip_hybrid import CALIBRATION_END, EXTREME_PERCENTILE
from scripts.phase8_hypothesis_s_atr_stop_comparison import POINT_VALUE_USD

HOLD_BARS = 5
ARM_THRESHOLD = 1.0
TRAIL_DIST = 1.0


def build_trades_with_path(eff: pd.DataFrame, profile: pd.DataFrame, size_fn):
    """Like build_trades_trail_plus_sizing, but ALSO records entry_row/
    exit_row/size_mult so a genuine day-by-day MTM path can be reconstructed
    afterward, using the identical trailing-stop trigger logic."""
    highs = profile["high"].to_numpy()
    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()
    dates = profile["date_only"].to_numpy()
    n_days = len(profile)

    trades = []
    for _, bet in eff.iterrows():
        i0 = int(bet["row_idx"])
        entry_close = float(bet["close"])
        atr = float(bet["atr"])
        stop = float(bet["stop_atr"])
        peak_high = entry_close
        armed = False
        exit_val, exit_offset = None, None
        for offset in range(1, HOLD_BARS + 1):
            i = i0 + offset
            if i >= n_days:
                break
            if lows[i] <= stop:
                exit_val, exit_offset = stop, offset
                break
            peak_high = max(peak_high, highs[i])
            mfe = peak_high - entry_close
            if not armed and mfe >= ARM_THRESHOLD * atr:
                armed = True
            if armed:
                stop = max(stop, entry_close, peak_high - TRAIL_DIST * atr)
        if exit_val is None:
            i = i0 + HOLD_BARS
            if i >= n_days:
                continue
            exit_val, exit_offset = closes[i], HOLD_BARS
        exit_row = i0 + exit_offset
        exit_date = dates[exit_row]
        mult = size_fn(bet)
        trades.append({
            "entry_date": bet["date_only"], "exit_date": exit_date,
            "entry_row": i0, "exit_row": exit_row,
            "hold_days": exit_offset, "was_stopped": exit_offset < HOLD_BARS,
            "entry_close": entry_close, "exit_price": exit_val,
            "size_mult": mult, "causal_vol": float(bet["causal_vol"]),
            "gross_pts": (exit_val - entry_close) * mult,
            "gross_usd": (exit_val - entry_close) * POINT_VALUE_USD * mult,
        })
    tdf = pd.DataFrame(trades)
    if len(tdf):
        tdf["exit_date"] = pd.to_datetime(tdf["exit_date"])
        tdf["entry_date"] = pd.to_datetime(tdf["entry_date"])
    return tdf


def _self_test():
    """Boundary case: a 3-day trade (stopped out on day 3, after arming and
    trailing) with a 2x size multiplier -- the daily MTM deltas, summed and
    scaled, must telescope exactly to the trade's own reported gross_usd;
    an early stop-out must stop marking on the day it exits, never touching
    the unused bars beyond it."""
    profile = pd.DataFrame({
        "high": [100.0, 112.0, 122.0, 105.0, 999.0],
        "low":  [100.0, 108.0, 118.0,  90.0, 999.0],
        "close":[100.0, 110.0, 120.0,  95.0, 999.0],
        "date_only": pd.to_datetime(
            ["2020-01-01", "2020-01-02", "2020-01-03", "2020-01-04", "2020-01-05"]
        ).date,
    })
    # entry_close=100, atr=10, stop_atr=80: day1/day2 make new highs and ARM
    # the trail (mfe>=1.0*atr), ratcheting stop to 102 then 112; day3's own
    # low=90 breaches the 112 trail -> stop-out at offset=3, exit_price=112.
    # day4 is deliberately poisoned (999.0) and must never be touched.
    eff = pd.DataFrame({
        "row_idx": [0], "close": [100.0], "atr": [10.0], "stop_atr": [80.0],
        "date_only": [profile["date_only"].iloc[0]], "causal_vol": [200.0],
    })
    tdf = build_trades_with_path(eff, profile, size_fn=lambda b: 2.0)
    assert len(tdf) == 1
    t = tdf.iloc[0]
    assert bool(t["was_stopped"]) is True, "expected an early stop-out, not a time-based exit"
    assert int(t["exit_row"]) == 3, f"expected exit_row=3, got {t['exit_row']}"
    assert abs(float(t["exit_price"]) - 112.0) < 1e-9, f"expected exit_price=112.0 (trailed stop), got {t['exit_price']}"
    n_days = len(profile)
    closes = profile["close"].to_numpy()
    daily_delta = np.zeros(n_days)
    i0, i1 = int(t["entry_row"]), int(t["exit_row"])
    prev_mark = t["entry_close"]
    for i in range(i0 + 1, i1 + 1):
        mark = t["exit_price"] if i == i1 else closes[i]
        daily_delta[i] += (mark - prev_mark) * POINT_VALUE_USD * t["size_mult"]
        prev_mark = mark
    assert abs(daily_delta.sum() - t["gross_usd"]) < 1e-6, (
        f"summed daily MTM deltas ({daily_delta.sum()}) must equal the trade's own gross_usd ({t['gross_usd']})"
    )
    print("Self-test passed (daily MTM path sums exactly to the trade's own reported gross_usd).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)
    eff, profile = build_signals(profile)
    eff = eff.reset_index(drop=True)

    calib_mask = eff["date_only"] <= CALIBRATION_END
    calib_vol = eff.loc[calib_mask, "causal_vol"]
    threshold = calib_vol.quantile(EXTREME_PERCENTILE)
    mean_vol = eff["causal_vol"].mean()

    test_pop = eff[~calib_mask].copy()
    test_pop["is_extreme"] = test_pop["causal_vol"] >= threshold
    kept = test_pop[~test_pop["is_extreme"]].copy()

    tdf = build_trades_with_path(kept, profile, size_fn=lambda b: float(mean_vol / b["causal_vol"]))
    print(f"Calibrated hybrid trade population: n={len(tdf)}")
    tdf.to_csv("reports/hs_calibrated_hybrid_trade_log_2021_2025.csv", index=False)
    print("Saved -> reports/hs_calibrated_hybrid_trade_log_2021_2025.csv\n")

    print("=" * 80)
    print("OVERALL (2021-2025, calibrated hybrid)")
    print("=" * 80)
    print(f"n trades: {len(tdf)}  stopped: {tdf['was_stopped'].sum()} ({100*tdf['was_stopped'].mean():.1f}%)")
    print(f"win rate: {100*(tdf['gross_usd']>0).mean():.1f}%")
    print(f"mean $/trade: {tdf['gross_usd'].mean():+.2f}   median $/trade: {tdf['gross_usd'].median():+.2f}")
    print(f"total $: {tdf['gross_usd'].sum():+,.2f}")
    print(f"best trade: {tdf['gross_usd'].max():+,.2f}  worst trade: {tdf['gross_usd'].min():+,.2f}")
    print(f"mean hold days: {tdf['hold_days'].mean():.2f}")
    print(f"mean size multiplier: {tdf['size_mult'].mean():.3f}  (min={tdf['size_mult'].min():.3f}  max={tdf['size_mult'].max():.3f})")

    # --- Weekly ---
    tdf["iso_year"] = tdf["exit_date"].dt.isocalendar().year
    tdf["iso_week"] = tdf["exit_date"].dt.isocalendar().week
    weekly = tdf.groupby(["iso_year", "iso_week"])["gross_usd"].sum().reset_index()
    weekly["week_start"] = pd.to_datetime(
        weekly["iso_year"].astype(str) + "-W" + weekly["iso_week"].astype(str).str.zfill(2) + "-1",
        format="%G-W%V-%u")
    weekly = weekly.sort_values("week_start")
    weekly.to_csv("reports/hs_calibrated_hybrid_weekly_pnl_2021_2025.csv", index=False)
    print(f"\n{'='*80}\nWEEKLY ({len(weekly)} active weeks)\n{'='*80}")
    print(f"profitable: {(weekly['gross_usd']>0).sum()} ({100*(weekly['gross_usd']>0).mean():.1f}%)  "
          f"losing: {(weekly['gross_usd']<0).sum()} ({100*(weekly['gross_usd']<0).mean():.1f}%)")
    print(f"best week: {weekly['gross_usd'].max():+,.2f}  worst week: {weekly['gross_usd'].min():+,.2f}")

    # --- Monthly ---
    tdf["ym"] = tdf["exit_date"].dt.to_period("M")
    monthly = tdf.groupby("ym")["gross_usd"].sum().reset_index()
    monthly.to_csv("reports/hs_calibrated_hybrid_monthly_pnl_2021_2025.csv", index=False)
    n_pos = (monthly["gross_usd"] > 0).sum()
    n_neg = (monthly["gross_usd"] < 0).sum()
    print(f"\n{'='*80}\nMONTHLY ({len(monthly)} active months)\n{'='*80}")
    print(f"profitable: {n_pos} ({100*n_pos/len(monthly):.1f}%)  losing: {n_neg} ({100*n_neg/len(monthly):.1f}%)")
    print(f"best month: {monthly['gross_usd'].max():+,.2f}  worst month: {monthly['gross_usd'].min():+,.2f}")

    # --- Yearly / contribution by year ---
    tdf["exit_year"] = tdf["exit_date"].dt.year
    yearly = tdf.groupby("exit_year")["gross_usd"].agg(["sum", "count", "mean"])
    total = tdf["gross_usd"].sum()
    yearly["pct_of_total"] = 100 * yearly["sum"] / total
    print(f"\n{'='*80}\nYEARLY (contribution by year)\n{'='*80}")
    print(yearly.to_string())

    # --- Genuine mark-to-market daily equity curve ---
    closes = profile["close"].to_numpy()
    dates = profile["date_only"].to_numpy()
    n_days = len(profile)
    daily_delta = np.zeros(n_days)
    for _, t in tdf.iterrows():
        i0, i1 = int(t["entry_row"]), int(t["exit_row"])
        prev_mark = t["entry_close"]
        for i in range(i0 + 1, i1 + 1):
            mark = t["exit_price"] if i == i1 else closes[i]
            daily_delta[i] += (mark - prev_mark) * POINT_VALUE_USD * t["size_mult"]
            prev_mark = mark
    daily = pd.DataFrame({"date": dates, "mtm_pnl_usd": daily_delta})
    daily = daily[daily["mtm_pnl_usd"] != 0.0].reset_index(drop=True)
    daily["equity"] = daily["mtm_pnl_usd"].cumsum()
    daily["peak"] = daily["equity"].cummax()
    daily["drawdown"] = daily["equity"] - daily["peak"]
    daily.to_csv("reports/hs_calibrated_hybrid_daily_mtm_2021_2025.csv", index=False)
    print(f"\n{'='*80}\nDAILY MARK-TO-MARKET ({len(daily)} days with an open/closing position)\n{'='*80}")
    print(f"up days: {(daily['mtm_pnl_usd']>0).sum()} ({100*(daily['mtm_pnl_usd']>0).mean():.1f}%)  "
          f"down days: {(daily['mtm_pnl_usd']<0).sum()} ({100*(daily['mtm_pnl_usd']<0).mean():.1f}%)")
    print(f"best day: {daily['mtm_pnl_usd'].max():+,.2f} on {daily.loc[daily['mtm_pnl_usd'].idxmax(),'date']}")
    print(f"worst day: {daily['mtm_pnl_usd'].min():+,.2f} on {daily.loc[daily['mtm_pnl_usd'].idxmin(),'date']}")
    print(f"max MTM drawdown: {daily['drawdown'].min():+,.2f}")
    print(f"final equity: {daily['equity'].iloc[-1]:+,.2f}")

    # --- Exact dates of the largest drawdown episode ---
    dd_trough_idx = daily["drawdown"].idxmin()
    dd_trough_date = daily.loc[dd_trough_idx, "date"]
    dd_trough_equity = daily.loc[dd_trough_idx, "equity"]
    dd_peak_equity = daily.loc[dd_trough_idx, "peak"]
    # peak date = the last date where equity == peak, at or before the trough
    peak_rows = daily.loc[:dd_trough_idx]
    peak_date_idx = peak_rows[peak_rows["equity"] == dd_peak_equity].index[-1]
    dd_peak_date = daily.loc[peak_date_idx, "date"]
    # recovery date = first date after trough where equity >= that same peak again (if any)
    recovery_rows = daily.loc[dd_trough_idx:]
    recovered = recovery_rows[recovery_rows["equity"] >= dd_peak_equity]
    recovery_date = recovered.iloc[0]["date"] if len(recovered) else None
    print(f"\n{'='*80}\nLARGEST DRAWDOWN EPISODE (exact dates)\n{'='*80}")
    print(f"peak date:     {dd_peak_date}  (equity=${dd_peak_equity:+,.2f})")
    print(f"trough date:   {dd_trough_date}  (equity=${dd_trough_equity:+,.2f})")
    print(f"drawdown:      ${dd_trough_equity - dd_peak_equity:+,.2f}")
    print(f"recovery date: {recovery_date if recovery_date is not None else 'NOT YET RECOVERED within the sample'}")

    # --- Streaks: trade-level and daily-MTM-level ---
    def compute_streaks(series):
        signs = np.sign(series.to_numpy())
        max_win = max_loss = cur = 0
        cur_sign = 0
        for s in signs:
            if s == cur_sign and s != 0:
                cur += 1
            else:
                cur = 1
                cur_sign = s
            if s > 0:
                max_win = max(max_win, cur)
            elif s < 0:
                max_loss = max(max_loss, cur)
        return max_win, max_loss

    trade_win_streak, trade_loss_streak = compute_streaks(tdf.sort_values("exit_date")["gross_usd"])
    daily_win_streak, daily_loss_streak = compute_streaks(daily["mtm_pnl_usd"])
    print(f"\n{'='*80}\nSTREAKS\n{'='*80}")
    print(f"longest winning streak (trades): {trade_win_streak}   longest losing streak (trades): {trade_loss_streak}")
    print(f"longest winning streak (MTM days): {daily_win_streak}   longest losing streak (MTM days): {daily_loss_streak}")

    # --- Volatility-regime context (descriptive only -- these are the LOW-tercile-ish
    # trades that survived the extreme-tail skip, not a new classification) ---
    print(f"\n{'='*80}\nVOLATILITY REGIME AT ENTRY (causal_vol, points -- the surviving, non-extreme population)\n{'='*80}")
    print(tdf["causal_vol"].describe().to_string())
    print(f"\nFrozen extreme threshold (excluded above this): {threshold:.2f}  "
          f"(calibrated from {int(calib_mask.sum())} signals in 2020)")


if __name__ == "__main__":
    main()
