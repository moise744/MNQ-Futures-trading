"""Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.48+) --
a deliberately selective, carefully-considered candidate (per the owner's
own explicit direction to slow down and be more selective, 2026-09-05):
does the RTH open's own deviation from the OVERNIGHT SESSION's own VWAP
(volume-weighted average price, prior RTH close through today's RTH open)
predict the day's own early direction?

This is genuinely distinct from three already-tested constructions:
(1) the overnight HIGH/LOW sweep-failure-reclaim screen (v21.6, MARGINAL)
    -- that uses the overnight session's own RANGE EXTREMES, not its
    volume-weighted average; a level near the overnight high/low and a
    level near the overnight VWAP can be very different prices.
(2) the RTH-session VWAP-deviation screen (v22.25, NULL) -- that measures
    deviation from the CURRENT day's own still-forming RTH VWAP, computed
    causally bar-by-bar through the trading day; this measures deviation
    from the COMPLETED PRIOR overnight session's own VWAP, known in full
    by the time RTH opens -- a single, cleanly available number at the
    moment of the open, not a rolling intraday feature.
(3) the overnight gap-fill screen (v22.26/v22.43, MARGINAL) -- that
    measures the RTH open's own displacement from the PRIOR RTH SESSION's
    own closing price; this measures displacement from the OVERNIGHT
    SESSION's own volume-weighted average, a different reference point
    entirely (the closing price is a single tick; VWAP is a volume-
    weighted summary of the ENTIRE overnight session's own trading).

Mechanism, named loser (Part II Sec II.6), both tested with equal
seriousness: the overnight VWAP represents where the broadest volume-
weighted consensus traded during the (comparatively thin, but not
volume-free) overnight session. A REVERSION account: the RTH open often
reflects a burst of opening-auction-like activity that can temporarily
overshoot the overnight session's own more measured consensus, with the
open reverting back toward that overnight VWAP as the RTH session's own
deeper liquidity reasserts a more considered price. A CONTINUATION
account: a genuine displacement from the overnight VWAP at the open
reflects new information arriving specifically around the RTH open
(scheduled data, other markets closing/opening), which the deeper RTH
session should continue to price in rather than erase.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no additional variant budget consumed (MNQ-OHLC
ledger, 1/60 used). Split-sample discipline (Part I Sec 10) applied from
the first run: dev 2020-2022, validation 2023-2025. Reuses the efficient,
binary-search-based overnight-window-slicing pattern from the already-
verified v21.6 screen (Part II Sec II.8), extended to compute VWAP rather
than high/low.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth

RTH_START, RTH_END = "09:30", "16:00"
FORWARD_HORIZONS_MIN = [5, 10, 15, 30, 60]
BLOCK_SIZE = 5  # daily-level series
ZSCORE_TRAILING_DAYS = 20
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def compute_overnight_vwap(full: pd.DataFrame) -> dict:
    """For each RTH trading date, the volume-weighted average price of the overnight session
    immediately preceding it (prior RTH close 16:00 ET through this RTH day's own open 09:30 ET).
    Reuses the efficient binary-search .loc slicing pattern from v21.6 verbatim."""
    idx_ny = full.index.tz_convert("America/New_York")
    full = full.copy()
    full.index = idx_ny
    full["date"] = full.index.date
    full["time"] = full.index.time
    full = full.sort_index()

    trading_dates = sorted(set(full.loc[(full["time"] >= pd.Timestamp(RTH_START).time()) & (full["time"] <= pd.Timestamp(RTH_END).time()), "date"]))
    overnight_vwap = {}
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, pd.Timestamp(RTH_END).time()).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, pd.Timestamp(RTH_START).time()).tz_localize("America/New_York")
        window = full.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        total_vol = window["volume"].sum()
        if len(window) == 0 or total_vol <= 0:
            continue
        typical_price = (window["high"] + window["low"] + window["close"]) / 3.0
        overnight_vwap[today] = (typical_price * window["volume"]).sum() / total_vol
    return overnight_vwap


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date

    print("Computing overnight-session VWAP per trading day (efficient binary-search slicing)...")
    overnight_vwap = compute_overnight_vwap(full)

    daily_open = rth.groupby("trade_date").agg(rth_open=("open", "first"), open_ts=("open", lambda s: s.index[0]))
    daily_open["overnight_vwap"] = daily_open.index.map(overnight_vwap)
    daily_open = daily_open.dropna(subset=["overnight_vwap"])
    daily_open["dev_points"] = daily_open["rth_open"] - daily_open["overnight_vwap"]

    # Causal z-score: trailing 20-TRADING-DAY rolling std of the daily deviation, shifted by 1 day.
    trailing_std = daily_open["dev_points"].rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).std().shift(1)
    daily_open["dev_z"] = daily_open["dev_points"] / trailing_std
    daily_open = daily_open.dropna(subset=["dev_z"])

    log_price = np.log(rth["close"])
    idx = rth.index
    idx_dates = idx.date

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        print(f"\n{'=' * 78}\n{label} block ({start}..{end})\n{'=' * 78}")
        block = daily_open[(daily_open.index >= pd.Timestamp(start).date()) & (daily_open.index <= pd.Timestamp(end).date())]
        extreme_lo = block["dev_z"].quantile(0.10)
        extreme_hi = block["dev_z"].quantile(0.90)
        events = block[(block["dev_z"] <= extreme_lo) | (block["dev_z"] >= extreme_hi)].copy()
        events["direction"] = np.where(events["dev_z"] >= extreme_hi, 1, -1)
        print(f"  n extreme overnight-VWAP-deviation days: {len(events):,} "
              f"({(events['direction']==1).sum():,} above, {(events['direction']==-1).sum():,} below)")

        for h in FORWARD_HORIZONS_MIN:
            fwd_rets = []
            for d, row in events.iterrows():
                target_ts = row["open_ts"] + pd.Timedelta(minutes=h)
                pos = idx.searchsorted(target_ts)
                if pos >= len(idx) or idx_dates[pos] != d:
                    continue
                fwd_ret = log_price.iloc[pos] - np.log(row["rth_open"])
                fwd_rets.append(fwd_ret * row["direction"])
            if len(fwd_rets) < 20:
                print(f"    horizon={h}m: too few observations, skipping")
                continue
            res = block_bootstrap_mean(fwd_rets, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
            sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
            lean = "CONTINUATION" if res.point_estimate > 0 else "REVERSION"
            print(f"    horizon={h}m: n={len(fwd_rets):,}, mean_signed_ret={res.point_estimate:+.6f}, "
                  f"p={res.p_value:.4f} [{sig}] ({lean}-leaning)")

    print(f"\n{'=' * 78}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 78)
    print("Tests the RTH open's own deviation from the COMPLETED overnight session's own VWAP -- distinct")
    print("from overnight high/low (v21.6), RTH-session VWAP (v22.25), and the close-to-open gap (v22.26).")
    print("Reversion and continuation pre-registered as equally plausible, informative outcomes.")


if __name__ == "__main__":
    main()
