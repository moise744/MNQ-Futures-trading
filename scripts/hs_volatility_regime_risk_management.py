"""H_S -- Volatility-Regime Risk Management (owner-directed, 2026-09-21):
"focus on risk management... earn more when winning, lose less when
losing." Builds on the one still-open, evidence-based lever flagged in
`PHASE6_HYPOTHESIS_S_VOLATILITY_REGIME.md` (a descriptive-only finding,
2020-2023: reversion effect concentrated in LOW-realized-vol regimes,
+154.60pt p=0.0000; reversed, non-significant, in HIGH-vol regimes,
-20.48pt) -- that diagnostic was never turned into a genuinely causal,
tested risk-management rule. This does that, on the extended 2020-2025
sample (2024-2025 postdate the original diagnostic entirely, a genuine
out-of-time check on the same finding).

Two real methodological upgrades over the original diagnostic:
  1. The original used a WHOLE-SAMPLE median as the HIGH/LOW threshold --
     look-ahead relative to any individual signal within the sample (the
     same class of issue already caught and fixed for MNQ_CAA1's own
     volume/overnight-range filters, RESEARCH_RULES.md v22.227-229). Fixed here
     via a TRAILING ROLLING quantile (120 trading days), using only
     information available strictly before each signal's own entry.
  2. Two risk-management variants tested head-to-head, not just one:
     (a) FILTER -- skip HIGH-vol-regime signals entirely (fewer, cleaner
         trades); (b) SIZE-DOWN -- trade every signal, but at half size
         when in a HIGH-vol regime (keeps some HIGH-vol upside, halves
         its risk contribution). Compared against the unfiltered
         BASELINE (already reported in
         reports/HS_DAILY_WEEKLY_MONTHLY_YEARLY_PNL_2020_2024.md).

H_S's own frozen signal and 2x ATR(14) stop are entirely unmodified --
this is Stage 2 risk-engineering work on an already-live strategy, not a
new hypothesis test, matching the precedent of every other H_S execution
refinement this project has tested (delayed-confirmation entry, early
exit, hybrid/penetration-scaled stops -- all in PHASE8_...md).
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
from scripts.phase8_hypothesis_s_atr_stop_comparison import wilder_atr, ATR_PERIOD, ATR_MULTIPLE, POINT_VALUE_USD
from scripts.phase8_hypothesis_s_full_correction_retest import MIN_GAP

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2025, 12, 31)
HOLD_BARS = 5
VOL_WINDOW = 20       # trading days, causal trailing realized vol (matches the original diagnostic)
VOL_ROLL_QUANTILE_WINDOW = 120  # trading days, trailing rolling window for the HIGH/LOW threshold itself
SIZE_DOWN_FACTOR = 0.5


def build_signals(profile: pd.DataFrame) -> pd.DataFrame:
    profile = profile.copy()
    profile["prior_val"] = profile["val"].shift(1)
    profile["breakout_down"] = profile["close"] < profile["prior_val"]
    highs, lows, closes = profile["high"].to_numpy(), profile["low"].to_numpy(), profile["close"].to_numpy()
    profile["atr"] = wilder_atr(highs, lows, closes, ATR_PERIOD)

    # Causal trailing realized volatility, identical definition to the original diagnostic:
    # 20-day rolling std of daily point changes, shifted by 1 (known strictly before the signal day).
    daily_changes = np.r_[np.nan, np.diff(closes)]
    realized_vol = pd.Series(daily_changes).rolling(VOL_WINDOW).std().to_numpy()
    causal_vol = np.r_[np.nan, realized_vol[:-1]]
    profile["causal_vol"] = causal_vol

    # Genuinely causal HIGH/LOW threshold: a trailing ROLLING median of causal_vol itself,
    # using only the window strictly preceding each row -- never a whole-sample statistic.
    vol_series = pd.Series(causal_vol)
    rolling_thresh = vol_series.rolling(VOL_ROLL_QUANTILE_WINDOW).median().shift(1)
    profile["vol_thresh"] = rolling_thresh.to_numpy()
    profile["is_high_vol"] = profile["causal_vol"] >= profile["vol_thresh"]

    raw = profile[profile["breakout_down"] == True].dropna(subset=["prior_val"]).reset_index(drop=True)
    idx_by_date = {d: i for i, d in enumerate(profile["date_only"])}
    raw["row_idx"] = raw["date_only"].map(idx_by_date)
    sel, last = [], -np.inf
    for _, row in raw.iterrows():
        if row["row_idx"] - last >= MIN_GAP:
            sel.append(row)
            last = row["row_idx"]
    eff = pd.DataFrame(sel).reset_index(drop=True).dropna(subset=["atr", "causal_vol", "vol_thresh"])
    eff["stop_atr"] = eff["close"] - ATR_MULTIPLE * eff["atr"]
    return eff, profile


def _self_test():
    """Boundary case: the rolling vol threshold must never see the current
    row's own causal_vol, and a series with a clean regime break (low vol
    for the first half, high vol for the second) must classify the SECOND
    half as high-vol only after the rolling window has filled and shifted.
    """
    vals = [1.0] * 130 + [10.0] * 130  # 260 obs: low-vol block, then high-vol block
    s = pd.Series(vals)
    thresh = s.rolling(30).median().shift(1)
    # At the very start of the high-vol block (row 130), the trailing 30-day window
    # (rows 100-129) is still entirely from the low-vol block -- threshold should be ~1.0,
    # so row 130 (value 10.0) must classify as HIGH relative to that stale threshold.
    assert abs(thresh.iloc[130] - 1.0) < 1e-9, f"threshold at regime break should reflect stale low-vol window, got {thresh.iloc[130]}"
    assert vals[130] >= thresh.iloc[130]
    # A late row well inside the high-vol block should have a threshold that has caught up to ~10.0.
    assert abs(thresh.iloc[200] - 10.0) < 1e-9, f"threshold late in high-vol block should have caught up, got {thresh.iloc[200]}"
    print("Self-test passed.")


def build_trades(eff: pd.DataFrame, profile: pd.DataFrame) -> pd.DataFrame:
    lows = profile["low"].to_numpy()
    closes = profile["close"].to_numpy()
    dates = profile["date_only"].to_numpy()
    n_days = len(profile)

    trades = []
    for _, bet in eff.iterrows():
        i0 = int(bet["row_idx"])
        stop_level = float(bet["stop_atr"])
        entry_close = float(bet["close"])
        entry_date = bet["date_only"]
        exit_val = None
        exit_offset = None
        for offset in range(1, HOLD_BARS + 1):
            i = i0 + offset
            if i >= n_days:
                break
            if lows[i] <= stop_level:
                exit_val = stop_level
                exit_offset = offset
                break
        if exit_val is None:
            i = i0 + HOLD_BARS
            if i >= n_days:
                continue
            exit_val = closes[i]
            exit_offset = HOLD_BARS
        exit_date = dates[i0 + exit_offset]
        trades.append({
            "entry_date": entry_date, "exit_date": exit_date, "entry_row": i0,
            "exit_row": i0 + exit_offset, "hold_days": exit_offset,
            "was_stopped": exit_offset < HOLD_BARS,
            "entry_close": entry_close, "exit_price": exit_val,
            "gross_pts": exit_val - entry_close,
            "gross_usd": (exit_val - entry_close) * POINT_VALUE_USD,
            "is_high_vol": bool(bet["is_high_vol"]),
            "causal_vol": float(bet["causal_vol"]),
        })
    return pd.DataFrame(trades)


def summarize(label: str, sub: pd.DataFrame):
    if len(sub) == 0:
        print(f"  {label}: n=0, no trades")
        return
    win_rate = (sub["gross_usd"] > 0).mean()
    mean_usd = sub["gross_usd"].mean()
    total_usd = sub["gross_usd"].sum()
    worst = sub["gross_usd"].min()
    best = sub["gross_usd"].max()
    # trade-level max drawdown on the realized-sequence equity curve (by exit date)
    seq = sub.sort_values("exit_date")["gross_usd"].cumsum()
    dd = (seq - seq.cummax()).min()
    print(f"  {label}: n={len(sub)}  win_rate={100*win_rate:.1f}%  mean=${mean_usd:+.2f}  "
          f"total=${total_usd:+,.2f}  best=${best:+,.2f}  worst=${worst:+,.2f}  max_dd=${dd:+,.2f}")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute continuous front-month, {SAMPLE_START} -> {SAMPLE_END} ...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    profile = build_corrected_ohlc_profile(minute)

    eff, profile = build_signals(profile)
    print(f"Effective H_S signals with valid causal vol + rolling threshold: {len(eff)}")

    tdf = build_trades(eff, profile)
    tdf["exit_date"] = pd.to_datetime(tdf["exit_date"])
    tdf["exit_year"] = tdf["exit_date"].dt.year
    tdf.to_csv("reports/hs_volatility_regime_trade_log_2020_2025.csv", index=False)
    print(f"Saved {len(tdf)} trades -> reports/hs_volatility_regime_trade_log_2020_2025.csv\n")

    n_high = tdf["is_high_vol"].sum()
    n_low = (~tdf["is_high_vol"]).sum()
    print(f"HIGH-vol-regime signals: {n_high} ({100*n_high/len(tdf):.1f}%)   "
          f"LOW-vol-regime signals: {n_low} ({100*n_low/len(tdf):.1f}%)\n")

    print("=" * 78)
    print("HEAD-TO-HEAD: BASELINE (unfiltered) vs FILTER (skip HIGH-vol) vs SIZE-DOWN (0.5x HIGH-vol)")
    print("=" * 78)
    summarize("BASELINE (all signals, full size)", tdf)

    filtered = tdf[~tdf["is_high_vol"]].copy()
    summarize("FILTER (LOW-vol only)", filtered)

    sized = tdf.copy()
    sized["gross_usd"] = np.where(sized["is_high_vol"], sized["gross_usd"] * SIZE_DOWN_FACTOR, sized["gross_usd"])
    summarize("SIZE-DOWN (0.5x on HIGH-vol)", sized)

    print(f"\n{'='*78}\nSIGNIFICANCE CHECK: LOW-vol vs HIGH-vol mean 5-day-equivalent trade return (points)\n{'='*78}")
    for label, grp in [("HIGH vol", tdf[tdf["is_high_vol"]]), ("LOW vol", tdf[~tdf["is_high_vol"]])]:
        if len(grp) < 5:
            print(f"  {label}: n={len(grp)}, too few")
            continue
        res = block_bootstrap_mean(grp["gross_pts"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {label}: n={len(grp)}  mean={res.point_estimate:+.2f}pt  p={res.p_value:.4f}")

    print(f"\n{'='*78}\nYEAR-BY-YEAR (BASELINE vs FILTER vs SIZE-DOWN, total $)\n{'='*78}")
    for yr in sorted(tdf["exit_year"].unique()):
        base_yr = tdf[tdf["exit_year"] == yr]
        filt_yr = filtered[filtered["exit_year"] == yr] if len(filtered) else filtered
        size_yr = sized[sized["exit_year"] == yr]
        b = base_yr["gross_usd"].sum()
        f = filt_yr["gross_usd"].sum() if len(filt_yr) else 0.0
        s = size_yr["gross_usd"].sum()
        print(f"  {yr}: BASELINE n={len(base_yr)} ${b:+,.2f}   FILTER n={len(filt_yr)} ${f:+,.2f}   "
              f"SIZE-DOWN n={len(size_yr)} ${s:+,.2f}")

    print(f"\n{'='*78}\nMONTHLY CONSISTENCY (BASELINE vs FILTER vs SIZE-DOWN)\n{'='*78}")
    for name, df in [("BASELINE", tdf), ("FILTER", filtered), ("SIZE-DOWN", sized)]:
        if len(df) == 0:
            print(f"  {name}: no trades")
            continue
        d = df.copy()
        d["ym"] = d["exit_date"].dt.to_period("M")
        monthly = d.groupby("ym")["gross_usd"].sum()
        pos = (monthly > 0).sum()
        neg = (monthly < 0).sum()
        print(f"  {name}: {len(monthly)} active months, {pos} positive ({100*pos/len(monthly):.1f}%), "
              f"{neg} losing ({100*neg/len(monthly):.1f}%), worst month=${monthly.min():+,.2f}")


if __name__ == "__main__":
    main()
